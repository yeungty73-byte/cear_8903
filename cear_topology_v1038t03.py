"""CEAR T03: finite-sample topology and time-separated response neighborhoods.
No model fit, causal verdict, source overwrite, or network request.
"""
from pathlib import Path
import argparse,itertools,json,hashlib
import numpy as np,pandas as pd
from scipy.spatial.distance import pdist,squareform

TAG='V1038T03'
COLS=['bg','logwind','rh','temperature','X_sensor','XL_sensor']
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def staged(p):
 p=Path(p)
 if not p.is_file() or p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged: '+str(p))
 return p

def persistence(D):
 n=len(D)
 if not np.isfinite(D).all() or not np.allclose(D,D.T) or not np.allclose(np.diag(D),0) or (D<0).any():raise ValueError('Invalid distances')
 edges=sorted((float(D[i,j]),i,j) for i in range(n) for j in range(i+1,n))
 index={(i,j):k for k,(_,i,j) in enumerate(edges)};parent=list(range(n));h0=[];births=set()
 def find(a):
  while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
  return a
 for k,(w,i,j) in enumerate(edges):
  a,b=find(i),find(j)
  if a==b:births.add(k)
  else:parent[b]=a;h0.append(w)
 tri=sorted((max(D[i,j],D[i,k],D[j,k]),i,j,k) for i,j,k in itertools.combinations(range(n),3))
 pivots={};h1=[]
 for w,i,j,k in tri:
  col=(1<<index[i,j])^(1<<index[i,k])^(1<<index[j,k])
  while col:
   pivot=col.bit_length()-1
   if pivot not in pivots:
    pivots[pivot]=col
    if pivot not in births:raise AssertionError('Boundary pairing is not a cycle birth')
    b=edges[pivot][0]
    if w-b>1e-10:h1.append((b,float(w)))
    break
   col^=pivots[pivot]
 if set(pivots)!=births:raise AssertionError('Unpaired finite H1 at full simplex')
 return np.array(h0),h1

def landmarks(D,n,start):
 ids=[int(start)];near=D[start].copy()
 for _ in range(min(n,len(D))-1):
  near[ids]=-1;j=int(near.argmax());ids.append(j);near=np.minimum(near,D[j])
 return np.array(ids)

def test():
 from scipy.sparse.csgraph import minimum_spanning_tree
 square=np.array([[0,0],[1,0],[1,1],[0,1]],float);D=squareform(pdist(square));z,h=persistence(D)
 assert len(z)==3 and len(h)==1 and np.allclose(h[0],[1,np.sqrt(2)])
 assert not persistence(squareform(pdist(np.arange(5)[:,None])))[1]
 assert not persistence(np.ones((3,3))-np.eye(3))[1]
 assert np.allclose(sorted(z),sorted(minimum_spanning_tree(D).data))
 r=np.random.default_rng(8903).normal(size=(10,3));D=squareform(pdist(r));z,h=persistence(D)
 assert np.allclose(sorted(z),sorted(minimum_spanning_tree(D).data))
 zz,hh=persistence(D[::-1,::-1]);assert np.allclose(sorted(z),sorted(zz)) and np.allclose(sorted(h),sorted(hh))
 assert len(set(landmarks(D,7,0)))==7
 return {'square_loop':True,'line_no_loop':True,'triangle_filled':True,'H0_MST':True,'permutation':True}

def run(a):
 out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
 (out/'execution.json').write_text(json.dumps({'status':'STARTED_NOT_COMPLETED'}))
 tests=test();rows=[];bars=[];nearrows=[];land=[];hashes={}
 files=sorted(Path(a.input_dir).glob('*_daily.csv'))
 if not files:raise ValueError('No daily inputs at explicit input directory')
 for p in files:
  staged(p);hashes[str(p)]=digest(p);d=pd.read_csv(p);d['day']=pd.to_datetime(d.day,errors='raise');d=d.sort_values('day').reset_index(drop=True)
  if d.day.isna().any() or d.day.duplicated().any():raise ValueError('Invalid daily keys: '+str(p))
  required=COLS+['X_centroid','XL_centroid','y']
  if not np.isfinite(d[required].to_numpy(float)).all():raise ValueError('Nonfinite daily values: '+str(p))
  if len(d)<20:raise ValueError('Too few rows: '+str(p))
  X=d[COLS].to_numpy(float);C=d[['bg','logwind','rh','temperature','X_centroid','XL_centroid']].to_numpy(float)
  days=(d.day-pd.Timestamp('1970-01-01')).dt.days.to_numpy();y=d.y.to_numpy(float)
  for scaling in ['IQR','SD']:
   mu=np.median(X,axis=0);scale=np.quantile(X,.75,axis=0)-np.quantile(X,.25,axis=0) if scaling=='IQR' else X.std(axis=0)
   if (scale<=0).any():raise ValueError('Constant predictor: '+str(p))
   Z=(X-mu)/scale;Q=(C-mu)/scale
   for temporal in [False,True]:
    A=np.column_stack([Z,(days-days.min())/365.25]) if temporal else Z
    B=np.column_stack([Q,(days-days.min())/365.25]) if temporal else Q
    ds=squareform(pdist(A));dc=squareform(pdist(B));ids=landmarks(ds,a.landmarks,0)
    for geom,D in [('sensor',ds),('centroid',dc)]:
     h0,h1=persistence(D[np.ix_(ids,ids)]);rho=float(D[:,ids].min(axis=1).max())
     meta=dict(source=p.name,scaling=scaling,time_metric=temporal,geometry=geom)
     rows.append(dict(**meta,days=len(d),landmarks=len(ids),cover_radius=rho,H1_intervals=len(h1),max_H1_lifetime=max((e-b for b,e in h1),default=0.),max_H0_death=float(max(h0))))
     for dim,items in [(0,[(0.,v) for v in h0]),(1,h1)]:
      for b,e in items:bars.append(dict(**meta,dimension=dim,birth=b,death=e,lifetime=e-b))
     for i in ids:land.append(dict(**meta,day=str(d.day.iloc[i].date()),row=int(i)))
    for k in [6,12,24]:
     for embargo in [0,14,28]:
      dist=abs(days[:,None]-days[None,:]);ok=dist>=embargo;np.fill_diagonal(ok,False)
      if (ok.sum(1)<k).any():continue
      ns=np.argsort(np.where(ok,ds,np.inf),axis=1,kind='stable')[:,:k]
      nc=np.argsort(np.where(ok,dc,np.inf),axis=1,kind='stable')[:,:k]
      for i in range(len(d)):
       jac=len(set(ns[i])&set(nc[i]))/len(set(ns[i])|set(nc[i]))
       nearrows.append(dict(source=p.name,scaling=scaling,time_metric=temporal,k=k,embargo_days=embargo,day=str(d.day.iloc[i].date()),jaccard=jac,y=float(y[i]),sensor_neighbor_median=float(np.median(y[ns[i]])),centroid_neighbor_median=float(np.median(y[nc[i]])),median_temporal_separation=float(np.median(dist[i,ns[i]]))))
  if digest(p)!=hashes[str(p)]:raise ValueError('Input changed during run')
 pd.DataFrame(rows).to_csv(out/'topology_summary.csv',index=False)
 pd.DataFrame(bars).to_csv(out/'persistence.csv',index=False)
 pd.DataFrame(land).to_csv(out/'landmarks.csv',index=False)
 pd.DataFrame(nearrows).to_csv(out/'response_neighborhoods.csv',index=False)
 summary=pd.DataFrame(nearrows).groupby(['source','scaling','time_metric','k','embargo_days']).agg(median_jaccard=('jaccard','median'),min_jaccard=('jaccard','min'),changed_rows=('jaccard',lambda v:int((v<1).sum())),rows=('day','size')).reset_index()
 summary.to_csv(out/'neighborhood_summary.csv',index=False)
 receipt=dict(status='FINITE_SAMPLE_EDA_EXECUTED',inputs=hashes,code_sha256=digest(__file__),tests=tests,landmarks=a.landmarks,posterior=False,causal=False,block_resampling=False,Mapper=False,full_spatial_tensor=False,scope='separate receptor-route daily slices; fixed common sensor scaling; all development observations used')
 (out/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(pd.DataFrame(rows).to_string(index=False))

EXCERPT='=== p.1 ===\nThe definition of the metric on the data is usually given as an input or guided by the application. It is, however, important to notice that the choice of the metric may be critical to revealing interesting topological and geometric features of the data.\n\n=== p.2 ===\nWhen f is a real-valued function, a standard choice is to take U to be a set of regularly spaced intervals of equal length, r > 0, covering the set f(X). The real r is sometimes called the resolution of the cover, and the percentage g of overlap between two consecutive intervals is called the gain of the cover.\n\n=== p.3 ===\nIt is important to notice that the output of Mapper is very sensitive to the choice of U, and small changes in the resolution and gain parameters may result in very large changes in the output, making the method very unstable.\n'
READING_NOTE='\n## V1038T03 — metric and cover sensitivity\n\nChazal, F., & Michel, B. (2021). An introduction to topological data analysis: Fundamental and practical aspects for data scientists. Frontiers in Artificial Intelligence, 4, 667963. https://doi.org/10.3389/frai.2021.667963\n\nReviewed the public pipeline, metric, Rips, Mapper and homology sections. The153word excerpt uses section-block markers,not PDF pages. Native PageRank core recomputation gave49nodes and8positive-PMI edges;not a full CLI or expert-ranking claim. Local finish runs both repository reading CLIs with twin merging explicitly disabled to avoid the known seed-loss branch. Implemented consequences: scaling and elapsed-time sensitivity,matched geometry alternatives,and reported landmark approximation radii.\n'
METHOD_NOTE='\n## V1038T03 — finite-sample tensor slices\n\nSeparate receptor-route-pollutant-class daily tables;no response in distances. Common sensor-based IQR or SD scaling;alternative metric adds elapsed days/365.25. Rips H0/H1 on48farthest-point landmarks,earliest-date start;centroid uses identical row landmarks. F2 boundary reduction tested on square,line,triangle,permutation and MST identities. Coverage radius measures full-sample distance to landmarks. Neighbors6/12/24;calendar exclusions0/14/28days,not proven independence horizons. Whole-development-sample EDA,not untouched validation.\n\nNative three-table run: at IQR,state-only,12neighbors and28day exclusion,geometry changes membership on215/346,218/346,288/345days. All24landmark filtrations have positive-lifetime H1 intervals,but each longest interval is shorter than its approximation radius;no robust population loop established. Native scope:Hudson Hill510107only. Local scope:all24verified HM80 daily tables,separately. No joint geographic tensor,block resampling,Mapper,intrinsic-dimension estimate,posterior,causal verdict,refit or manuscript compile is claimed. Inputs and prior outputs preserved.\n'

def finish(a):
 import subprocess,sys
 out=Path(a.out);receipt=json.loads((out/'execution.json').read_text())
 if receipt.get('status')!='FINITE_SAMPLE_EDA_EXECUTED':raise ValueError('Empirical run is incomplete')
 for p,h in receipt['inputs'].items():
  if digest(staged(p))!=h:raise ValueError('Input changed: '+p)
 staged('hh_reading_graph.py');staged('hh_reading_radius.py')
 patches=[]
 for kind,addition in [('READING',READING_NOTE),('METHOD',METHOD_NOTE)]:
  p=staged(Path('literature')/(kind+'_NOTES_v1.md'));old=p.read_bytes()
  if TAG.encode() in old:
   if addition.encode() not in old:raise ValueError('Note marker collision')
  else:patches.append((p,old,addition))
 text=out/'topology_T03_excerpt.txt';text.write_text(EXCERPT,encoding='utf-8')
 for tool in ['graph','radius']:
  cmd=[sys.executable,'hh_reading_'+tool+'.py',str(text),'--root',str(out),'--tag',TAG,'--seed','metric;resolution;Mapper']
  cmd+=['--klocal','20','--maxdf','1','--twin','1.01','--top-edges','100000'] if tool=='graph' else ['--cover','1','--maxpar','12']
  with (out/('reading_'+tool+'.log')).open('w',encoding='utf-8') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 for p,old,addition in patches:
  if p.read_bytes()!=old:raise ValueError('Concurrent note change')
 for p,old,addition in patches:
  with p.open('ab') as f:f.write(addition.encode())
 receipt.update(reading_CLI=True,master_notes_appended=True)
 (out/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 inventory=[]
 for p in sorted(out.rglob('*')):
  if p.is_file() and p.name!='artifact_inventory.csv':inventory.append(dict(path=str(p),bytes=p.stat().st_size,sha256=digest(p)))
 pd.DataFrame(inventory).to_csv(out/'artifact_inventory.csv',index=False)
 print(json.dumps(receipt,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input-dir',default='met/hm80_refits');p.add_argument('--out',default='met/topology_V1038T03');p.add_argument('--landmarks',type=int,default=48);p.add_argument('--selftest',action='store_true');p.add_argument('--finish',action='store_true');a=p.parse_args()
 if not 4<=a.landmarks<=64:raise ValueError('Landmarks must be 4..64')
 print(test()) if a.selftest else (finish(a) if a.finish else run(a))
