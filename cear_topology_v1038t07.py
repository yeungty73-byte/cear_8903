"""T07: response-level H0 on fixed predictor kNN graphs. Descriptive only."""
from pathlib import Path
import argparse,json,hashlib
import numpy as np,pandas as pd
from scipy.spatial.distance import pdist,squareform
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
TAG='V1038T07'
COLS=['bg','logwind','rh','temperature','X_sensor','XL_sensor']

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def staged(p):
 p=Path(p)
 if not p.is_file() or p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged: '+str(p))
 return p

def graph(D,days,k,gap):
 allowed=abs(days[:,None]-days[None,:])>=gap;np.fill_diagonal(allowed,False)
 if (allowed.sum(1)<k).any():raise ValueError('Too few temporally eligible neighbors')
 ix=np.argsort(np.where(allowed,D,np.inf),axis=1,kind='stable')[:,:k]
 A=np.zeros(D.shape,bool);A[np.arange(len(D))[:,None],ix]=True
 return A|A.T

def lower_star(A,z):
 z=np.asarray(z,float);n=len(z)
 if A.shape!=(n,n) or not np.array_equal(A,A.T) or np.diag(A).any() or not np.isfinite(z).all():raise ValueError('Invalid graph or response')
 parent=np.arange(n);active=np.zeros(n,bool);rows=[]
 def find(i):
  while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
  return i
 for i in np.lexsort((np.arange(n),z)):
  active[i]=True
  for j in np.flatnonzero(A[i]&active):
   a,b=find(int(i)),find(int(j))
   if a==b:continue
   if (z[a],a)>(z[b],b):a,b=b,a
   rows.append(dict(birth=float(z[b]),death=float(z[i]),birth_row=int(b),merge_row=int(i),essential=False))
   parent[b]=a
 roots=sorted({find(i) for i in range(n)})
 for r in roots:rows.append(dict(birth=float(z[r]),death=np.inf,birth_row=int(r),merge_row=-1,essential=True))
 if len(rows)!=n:raise AssertionError('H0 must have one interval per vertex, including zero intervals')
 return rows

def component_summary(A,mask):
 ix=np.flatnonzero(mask)
 if not len(ix):return 0,0
 n,labels=connected_components(csr_matrix(A[np.ix_(ix,ix)]),directed=False)
 return int(n),int(np.bincount(labels).max())

def tests():
 A=np.array([[0,1,0],[1,0,1],[0,1,0]],bool);z=np.array([0.,2.,0.]);b=lower_star(A,z)
 assert sorted((r['birth'],r['death']) for r in b if not r['essential'])==[(0.,2.),(2.,2.)]
 assert sum(r['essential'] for r in b)==1
 for t in [-1,0,1,2,3]:
  count=sum(r['birth']<=t<r['death'] for r in b)
  assert count==component_summary(A,z<=t)[0]
 assert sum(r['essential'] for r in lower_star(np.zeros((3,3),bool),z))==3
 assert sum(r['death']>r['birth'] and not r['essential'] for r in lower_star(A,np.zeros(3)))==0
 perm=np.array([2,0,1]);c=lower_star(A[np.ix_(perm,perm)],z[perm])
 assert sorted((r['birth'],r['death']) for r in b)==sorted((r['birth'],r['death']) for r in c)
 rng=np.random.default_rng(8903)
 for _ in range(5):
  U=np.triu(rng.random((20,20))<.15,1);G=U|U.T;v=rng.integers(-2,3,20).astype(float);bars=lower_star(G,v)
  for t in np.unique(v):assert sum(r['birth']<=t<r['death'] for r in bars)==component_summary(G,v<=t)[0]
 return dict(path_merge=True,essential_components=True,ties=True,permutation=True,betti_against_components=True,random_graphs=True)

def run(files,out,expected=None):
 out=Path(out);out.mkdir(parents=True,exist_ok=True)
 (out/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}')
 all_bars=[];summaries=[];graphrows=[];paired=[];members=[];hashes={}
 for p in files:
  p=staged(p);hashes[str(p)]=sha(p)
  if expected is not None and expected.get(p.name)!=hashes[str(p)]:raise ValueError('Input differs from T03: '+str(p))
  d=pd.read_csv(p);d['day']=pd.to_datetime(d.day,errors='raise');d=d.sort_values('day').reset_index(drop=True)
  if d.day.isna().any() or d.day.duplicated().any():raise ValueError('Invalid date keys')
  X=d[COLS].to_numpy(float);C=d[['bg','logwind','rh','temperature','X_centroid','XL_centroid']].to_numpy(float);y=d.y.to_numpy(float)
  if not np.isfinite(X).all() or not np.isfinite(C).all() or not np.isfinite(y).all():raise ValueError('Nonfinite values')
  center=np.median(X,0);scale=np.quantile(X,.75,axis=0)-np.quantile(X,.25,axis=0)
  if (scale<=0).any():raise ValueError('Constant predictor')
  D={'weather_only':squareform(pdist((X[:,:4]-center[:4])/scale[:4])),'sensor':squareform(pdist((X-center)/scale)),'centroid':squareform(pdist((C-center)/scale))}
  days=(d.day-pd.Timestamp('1970-01-01')).dt.days.to_numpy()
  for k in [6,12,24]:
   for gap in [0,28]:
    values={}
    for geometry in ['weather_only','sensor','centroid']:
     A=graph(D[geometry],days,k,gap);meta=dict(source=p.name,representation=geometry,k=k,embargo_days=gap)
     nc,largest=component_summary(A,np.ones(len(d),bool));graphrows.append(dict(**meta,vertices=len(d),edges=int(A.sum()//2),components=nc,largest_component=largest))
     for direction,sign in [('low',1.),('high',-1.)]:
      z=sign*y;bars=lower_star(A,z)
      graphrows[-1][direction+'_zero_intervals']=sum(r['death']==r['birth'] for r in bars)
      for r in bars:
       if r['death']==r['birth']:continue
       all_bars.append(dict(**meta,direction=direction,**r,birth_day=str(d.day.iloc[r['birth_row']].date()),merge_day='' if r['essential'] else str(d.day.iloc[r['merge_row']].date())))
      for q in [.1,.25,.5,.75,.9,.95]:
       threshold=float(np.quantile(y,q));mask=y<=threshold if direction=='low' else y>=threshold
       comp,big=component_summary(A,mask);level=sign*threshold
       if direction=='high' and q==.9 and k==12 and gap==28:
        ii=np.flatnonzero(mask);_,labels=connected_components(csr_matrix(A[np.ix_(ii,ii)]),directed=False)
        for row,label in zip(ii,labels):
         members.append(dict(**meta,day=str(d.day.iloc[row].date()),component=int(label),y=float(y[row]),bg=float(d.bg.iloc[row]),logwind=float(d.logwind.iloc[row]),rh=float(d.rh.iloc[row]),temperature=float(d.temperature.iloc[row])))
       bar_count=sum(r['birth']<=level<r['death'] for r in bars)
       if comp!=bar_count:raise AssertionError('Filtration/component disagreement')
       summaries.append(dict(**meta,direction=direction,quantile=q,response_threshold=threshold,included_vertices=int(mask.sum()),components=comp,largest_component=big,largest_fraction=big/int(mask.sum())))
       values[geometry,direction,q]=(comp,big)
    for direction in ['low','high']:
     for q in [.1,.25,.5,.75,.9,.95]:
      a,b=values['sensor',direction,q],values['centroid',direction,q]
      paired.append(dict(source=p.name,k=k,embargo_days=gap,direction=direction,quantile=q,weather_components=values['weather_only',direction,q][0],sensor_components=a[0],centroid_components=b[0],centroid_minus_sensor_components=b[0]-a[0],weather_largest=values['weather_only',direction,q][1],sensor_largest=a[1],centroid_largest=b[1]))
  if sha(p)!=hashes[str(p)]:raise ValueError('Input changed')
 for name,rows in [('response_H0_intervals',all_bars),('levelset_summary',summaries),('graph_summary',graphrows),('paired_levelsets',paired),('high_response_members',members)]:pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False)
 receipt=dict(status='RESPONSE_LEVELSET_EDA_EXECUTED',inputs=hashes,tests=tests(),code_sha256=sha(__file__),landmarks=False,posterior=False,causal=False,validation=False,scope='response thresholds on predictor-defined undirected union-kNN graphs;not spatial transport adjacency or Rips H1')
 (out/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 s=pd.DataFrame(paired);print(s[(s.direction=='high')&(s['quantile']==.9)&(s.k==12)&(s.embargo_days==28)].to_string(index=False))
 return receipt


def finish(a):
 import subprocess,sys
 out=Path(a.out);rec=json.loads(staged(out/'execution.json').read_text())
 if rec.get('status')!='RESPONSE_LEVELSET_EDA_EXECUTED':raise ValueError('T07 not completed')
 for p,h in rec['inputs'].items():
  if sha(staged(p))!=h:raise ValueError('Input changed after run')
 notes=json.loads(staged('literature/T07_notes.json').read_text(encoding='utf-8'));plans=[]
 for kind in ['READING','METHOD']:
  p=staged(Path('literature')/(kind+'_NOTES_v1.md'));old=p.read_bytes();add=notes[kind].encode()
  if TAG.encode() in old:
   if add.replace(b'\r\n',b'\n') not in old.replace(b'\r\n',b'\n'):raise ValueError('Note collision')
  else:plans.append((p,old,add))
 for tool in ['graph','radius']:
  cmd=[sys.executable,str(staged('hh_reading_'+tool+'.py')),'literature/T07_sources.txt','--root',str(out),'--tag',TAG,'--seed','graph;vertices;edges;filtration']
  cmd+=['--klocal','20','--twin','1.01','--maxdf','1','--top-edges','100000'] if tool=='graph' else ['--cover','1','--maxpar','12']
  with (out/('reading_'+tool+'.log')).open('w',encoding='utf-8') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 for p,old,add in plans:
  if p.read_bytes()!=old:raise ValueError('Concurrent notes edit')
 for p,old,add in plans:
  with p.open('ab') as f:f.write(add)
 rec.update(reading_CLI=True,notes_appended=True)
 (out/'execution.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
 pd.DataFrame([dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p)) for p in out.rglob('*') if p.is_file() and p.name!='artifact_inventory.csv']).to_csv(out/'artifact_inventory.csv',index=False)
 print(json.dumps(rec,indent=2))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');p.add_argument('--finish',action='store_true');p.add_argument('--input-dir',default='met/hm80_refits');p.add_argument('--out',default='met/topology_V1038T07');a=p.parse_args()
 if a.selftest:print(tests())
 elif a.finish:finish(a)
 else:
  previous=json.loads(staged('met/topology_V1038T03/execution.json').read_text())
  if previous.get('status')!='FINITE_SAMPLE_EDA_EXECUTED':raise ValueError('T03 not completed')
  expected={k.replace('\\','/').split('/')[-1]:v for k,v in previous['inputs'].items()}
  run([Path(a.input_dir)/n for n in sorted(expected)],a.out,expected)
