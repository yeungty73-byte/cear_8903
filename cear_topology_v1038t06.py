"""T06: paired landmark refinement; T03 is preserved, not rerun."""
from pathlib import Path
import argparse,json,hashlib
import numpy as np,pandas as pd
from scipy.spatial.distance import pdist,squareform
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching,minimum_spanning_tree
import cear_topology_v1038t03 as T
TAG='V1038T06'
FILES=['510107_wv_no2_F8_daily.csv','510107_wv_pm25_F8_daily.csv','510129_wv_no2_F8_daily.csv','510129_wv_pm25_F8_daily.csv']
COLS=['bg','logwind','rh','temperature','X_sensor','XL_sensor']

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def local(p):
 p=Path(p)
 if not p.is_file() or p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged: '+str(p))
 return p

def bottleneck(A,B):
 A=np.asarray(A,float).reshape(-1,2);B=np.asarray(B,float).reshape(-1,2)
 if not np.isfinite(A).all() or not np.isfinite(B).all() or (A[:,1]<A[:,0]).any() or (B[:,1]<B[:,0]).any():raise ValueError('Invalid finite diagrams')
 n,m=len(A),len(B)
 if not n and not m:return 0.
 C=np.full((n+m,n+m),np.inf)
 if n and m:C[:n,:m]=abs(A[:,None,:]-B[None,:,:]).max(2)
 for i in range(n):C[i,m+i]=(A[i,1]-A[i,0])/2
 for j in range(m):C[n+j,j]=(B[j,1]-B[j,0])/2
 C[n:,m:]=0.;values=np.unique(C[np.isfinite(C)])
 lo,hi=0,len(values)-1
 while lo<hi:
  mid=(lo+hi)//2;G=csr_matrix((C<=values[mid]).astype(np.int8))
  if (maximum_bipartite_matching(G,perm_type='column')>=0).all():hi=mid
  else:lo=mid+1
 return float(values[lo])

def tests():
 assert bottleneck([],[])==0 and bottleneck([[0,2]],[])==1
 assert bottleneck([[0,10]],[[1,11]])==1
 assert bottleneck([[0,2],[3,5]],[[3,5],[0,2]])==0
 D=squareform(pdist(np.array([[0,0],[1,0],[1,1],[0,1]])))
 h0,h1=T.persistence(D);assert np.allclose(h1,[[1,np.sqrt(2)]])
 assert bottleneck(h1,h1)==0
 for s in [0,2]:
  ids=T.landmarks(D,2,s);rho=D[:,ids].min(1).max();assert rho>=0
 return dict(diagonal_matching=True,empty_diagram=True,permutation=True,square=True)

def analyze(files,out,expected=None):
 out=Path(out);out.mkdir(parents=True,exist_ok=True)
 (out/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}')
 records=[];bars=[];matches=[];land=[];full=[];response=[];inputs={}
 for p in files:
  p=local(p);inputs[str(p)]=sha(p)
  if expected is not None and expected.get(p.name)!=inputs[str(p)]:raise ValueError('Input no longer matches T03: '+str(p))
  d=pd.read_csv(p);d['day']=pd.to_datetime(d.day,errors='raise');d=d.sort_values('day').reset_index(drop=True)
  if d.day.isna().any() or d.day.duplicated().any():raise ValueError('Invalid dates')
  X=d[COLS].to_numpy(float);Y=d[['bg','logwind','rh','temperature','X_centroid','XL_centroid']].to_numpy(float)
  if len(d)<96 or not np.isfinite(X).all() or not np.isfinite(Y).all():raise ValueError('Insufficient or invalid predictor support')
  scale=np.quantile(X,.75,axis=0)-np.quantile(X,.25,axis=0)
  if (scale<=0).any():raise ValueError('Constant predictor')
  mu=np.median(X,axis=0);ds=squareform(pdist((X-mu)/scale));dc=squareform(pdist((Y-mu)/scale));both=np.maximum(ds,dc);diagrams={}
  days=(d.day-pd.Timestamp('1970-01-01')).dt.days.to_numpy();ok=abs(days[:,None]-days[None,:])>=28;np.fill_diagonal(ok,False)
  if (ok.sum(1)<12).any() or not np.isfinite(d.y.to_numpy(float)).all():raise ValueError('Insufficient response-neighborhood support')
  ns=np.argsort(np.where(ok,ds,np.inf),axis=1,kind='stable')[:,:12];nc=np.argsort(np.where(ok,dc,np.inf),axis=1,kind='stable')[:,:12]
  ys=d.y.to_numpy(float);diff=np.median(ys[nc],axis=1)-np.median(ys[ns],axis=1)
  response.append(dict(source=p.name,rows=len(d),k=12,embargo_days=28,median_absolute_neighbor_response_change=float(np.median(abs(diff))),q90_absolute_neighbor_response_change=float(np.quantile(abs(diff),.9)),scope='descriptive overlapping neighborhoods;not independent prediction errors or causal effects'))
  for geom,D in [('sensor',ds),('centroid',dc)]:
   u=D[np.triu_indices(len(D),1)]
   if u.min()<=1e-8:raise ValueError('Full-MST zero/near-zero distances need explicit contraction')
   mst=minimum_spanning_tree(D).tocoo()
   if len(mst.data)!=len(d)-1:raise ValueError('MST edge count')
   for i,j,w in zip(mst.row,mst.col,mst.data):full.append(dict(source=p.name,geometry=geom,day_a=str(d.day.iloc[i].date()),day_b=str(d.day.iloc[j].date()),death=float(w)))
  for selection,metric in [('sensor_selected',ds),('paired_max',both)]:
   for m in [48,96]:
    ids=T.landmarks(metric,m,0)
    for i in ids:land.append(dict(source=p.name,selection=selection,m=m,row=int(i),day=str(d.day.iloc[i].date())))
    for geom,D in [('sensor',ds),('centroid',dc)]:
     h0,h1=T.persistence(D[np.ix_(ids,ids)]);rho=float(D[:,ids].min(1).max());diagrams[selection,m,geom]=h1
     meta=dict(source=p.name,selection=selection,landmarks=m,geometry=geom)
     life=np.array([e-b for b,e in h1])
     records.append(dict(**meta,days=len(d),cover_radius=rho,bottleneck_upper_bound=2*rho,guaranteed_nondiagonal_H1=int((life>4*rho).sum()),H1_intervals=len(h1),max_H1_lifetime=float(life.max()) if len(life) else 0.))
     for b,e in h1:bars.append(dict(**meta,birth=b,death=e,lifetime=e-b))
   for geom in ['sensor','centroid']:matches.append(dict(source=p.name,comparison='48_to_96',selection=selection,geometry=geom,bottleneck=bottleneck(diagrams[selection,48,geom],diagrams[selection,96,geom])))
  for m in [48,96]:
   for geom in ['sensor','centroid']:matches.append(dict(source=p.name,comparison='sensor_selected_to_paired_max',landmarks=m,geometry=geom,bottleneck=bottleneck(diagrams['sensor_selected',m,geom],diagrams['paired_max',m,geom])))
  if sha(p)!=inputs[str(p)]:raise ValueError('Input changed during computation')
 for name,rows in [('coverage',records),('H1_intervals',bars),('diagram_distances',matches),('landmarks',land),('full_H0',full),('response_summary',response)]:pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False)
 rec=dict(status='PAIRED_LANDMARK_REFINEMENT_EXECUTED',inputs=inputs,tests=tests(),scaling='T03 sensor IQR, state-only; no outcome in selection',model_fit=False,posterior=False,block_resampling=False,full_H1=False,scope='four predeclared Woodville F8 slices in local batch; native subset explicitly separate')
 (out/'execution.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(pd.DataFrame(records).to_string(index=False));print(pd.DataFrame(response).to_string(index=False));return rec


def finish():
 import subprocess,sys
 out=Path('met/topology_V1038T06');rec=json.loads(local(out/'execution.json').read_text())
 if rec.get('status')!='PAIRED_LANDMARK_REFINEMENT_EXECUTED':raise ValueError('T06 incomplete')
 for p,h in rec['inputs'].items():
  if sha(local(p))!=h:raise ValueError('Input changed after computation')
 notes=json.loads(local('literature/T06_notes.json').read_text(encoding='utf-8'));plans=[]
 for kind in ['READING','METHOD']:
  p=local(Path('literature')/(kind+'_NOTES_v1.md'));old=p.read_bytes();add=notes[kind].encode('utf-8')
  if TAG.encode() in old:
   if add.replace(b'\r\n',b'\n') not in old.replace(b'\r\n',b'\n'):raise ValueError('Note collision')
  else:plans.append((p,old,add))
 source=local('literature/T06_landmark_sources.txt')
 for tool in ['graph','radius']:
  cmd=[sys.executable,str(local('hh_reading_'+tool+'.py')),str(source),'--root',str(out),'--tag',TAG,'--seed','distance;independent;likelihood']
  cmd+=['--klocal','20','--twin','1.01','--maxdf','1','--top-edges','100000'] if tool=='graph' else ['--cover','1','--maxpar','12']
  with (out/('reading_'+tool+'.log')).open('w',encoding='utf-8') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 for p,old,add in plans:
  if p.read_bytes()!=old:raise ValueError('Concurrent note edit')
 for p,old,add in plans:
  with p.open('ab') as f:f.write(add)
 rec.update(reading_CLI=True,notes_appended=True,code_sha256=sha(__file__))
 (out/'execution.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
 pd.DataFrame([dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p)) for p in out.rglob('*') if p.is_file() and p.name!='artifact_inventory.csv']).to_csv(out/'artifact_inventory.csv',index=False)
 print(json.dumps(rec,indent=2))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');p.add_argument('--finish',action='store_true');a=p.parse_args()
 if a.selftest:print(tests())
 elif a.finish:finish()
 else:
  code=local('cear_topology_v1038t03.py').read_bytes().replace(b'\r\n',b'\n')
  if hashlib.sha256(code).hexdigest()!='78626a46d0247ca4aa9d0df921c715d75ed47d5ba330549c33007d458a0a34d2':raise ValueError('T03 core changed')
  previous=json.loads(local('met/topology_V1038T03/execution.json').read_text())
  if previous.get('status')!='FINITE_SAMPLE_EDA_EXECUTED':raise ValueError('T03 not complete')
  expected={k.replace('\\','/').split('/')[-1]:v for k,v in previous['inputs'].items()}
  analyze([Path('met/hm80_refits')/n for n in FILES],'met/topology_V1038T06',expected)
