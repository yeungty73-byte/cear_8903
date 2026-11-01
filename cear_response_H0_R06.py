"""R06 finite training-graph response H0, not population or causal topology."""
from pathlib import Path
import itertools,hashlib,json,sys
import numpy as np,pandas as pd
from scipy.linalg import solve
from scipy.spatial.distance import cdist
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
TAG='R06_RESPONSE_H0'
BASE=['bg','logwind','rh','temperature']

def fields(train,test):
 def raw(d):
  day=d.index.dayofyear.to_numpy();dow=d.index.dayofweek.to_numpy();X=pd.DataFrame(dict(intercept=1.,background=d.bg,logwind=d.logwind,rh=d.rh,temperature=d.temperature,sinyear=np.sin(2*np.pi*day/365.25),cosyear=np.cos(2*np.pi*day/365.25)),index=d.index)
  for j in range(1,7):X['dow'+str(j)]=(dow==j).astype(float)
  return X
 A=raw(train);B=raw(test);mu=A.mean();sd=A.std(ddof=0);keep=['intercept']+[k for k in A if k!='intercept' and sd[k]>1e-12];A=A[keep].copy();B=B[keep].copy()
 for k in keep:
  if k!='intercept':A[k]=(A[k]-mu[k])/sd[k];B[k]=(B[k]-mu[k])/sd[k]
 X=A.to_numpy();Z=B.to_numpy();ym=float(train.y.mean());ys=float(train.y.std(ddof=0))
 if not ys>1e-12:raise ValueError('Constant training outcome')
 y=(train.y.to_numpy()-ym)/ys;P=np.eye(X.shape[1])*1e-6;P[0,0]=0;b=solve(X.T@X+P,X.T@y,assume_a='pos');tr={'background':X@b};te={'background':ym+ys*(Z@b)}
 ix=[keep.index(k) for k in ['background','logwind','rh','temperature']];pairs=list(itertools.combinations_with_replacement(ix,2));Q=np.column_stack([X[:,i]*X[:,j] for i,j in pairs]);R=np.column_stack([Z[:,i]*Z[:,j] for i,j in pairs]);m=Q.mean(0);s=Q.std(0);ok=s>1e-12;Q=(Q[:,ok]-m[ok])/s[ok];R=(R[:,ok]-m[ok])/s[ok];U=np.c_[X,Q];V=np.c_[Z,R];P=np.diag(np.r_[np.repeat(1e-6,X.shape[1]),np.ones(Q.shape[1])]);P[0,0]=0;b=solve(U.T@U+P,U.T@y,assume_a='pos');tr['quadratic_1.0']=U@b;te['quadratic_1.0']=ym+ys*(V@b)
 return {'full_design':X[:,1:],'weather4':X[:,ix]},tr,te,ym,ys

def h0(values,edges):
 f=np.asarray(values,float);n=len(f)
 if not np.isfinite(f).all():raise ValueError('Nonfinite field')
 adj=[[] for _ in range(n)]
 for i,j in edges:adj[i].append(j);adj[j].append(i)
 parent=np.arange(n);active=np.zeros(n,bool);birth=f.copy();rows=[]
 def find(x):
  while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
  return x
 for v in np.argsort(f,kind='stable'):
  active[v]=True
  for u in adj[v]:
   if not active[u]:continue
   a,b=find(v),find(u)
   if a==b:continue
   if (birth[a],a)>(birth[b],b):a,b=b,a
   rows.append((birth[b],f[v]));parent[b]=a
 for v in range(n):
  if find(v)==v:rows.append((birth[v],np.inf))
 return np.asarray(rows,float).reshape(-1,2)

def bottleneck(A,B):
 ea=np.sort(A[np.isinf(A[:,1]),0]);eb=np.sort(B[np.isinf(B[:,1]),0])
 if len(ea)!=len(eb):return np.inf
 essential=float(np.max(abs(ea-eb),initial=0));A=A[np.isfinite(A[:,1])&(A[:,1]>A[:,0])];B=B[np.isfinite(B[:,1])&(B[:,1]>B[:,0])];m,n=len(A),len(B)
 if m+n==0:return essential
 C=np.full((m+n,m+n),np.inf)
 if m and n:C[:m,:n]=np.max(abs(A[:,None,:]-B[None,:,:]),axis=2)
 for i in range(m):C[i,n+i]=(A[i,1]-A[i,0])/2
 for j in range(n):C[m+j,j]=(B[j,1]-B[j,0])/2
 C[m:,n:]=0;vals=np.unique(C[np.isfinite(C)]);lo,hi=0,len(vals)-1
 while lo<hi:
  mid=(lo+hi)//2;match=maximum_bipartite_matching(csr_matrix(C<=vals[mid]),perm_type='column')
  if (match>=0).all():hi=mid
  else:lo=mid+1
 return max(essential,float(vals[lo]))

def selftest():
 E=[(0,1),(1,2)];A=h0([0,2,0],E);assert sorted(A.tolist())==[[0.,2.],[0.,float('inf')],[2.,2.]]
 assert bottleneck(A,A)==0 and bottleneck(np.empty((0,2)),np.array([[0.,2.]]))==1
 C=h0([3,3,3],E);assert len(C[np.isinf(C[:,1])])==1 and (C[np.isfinite(C[:,1]),1]-C[np.isfinite(C[:,1]),0]==0).all()
 B=h0([5,7,5],E);assert bottleneck(A,B)==5
 rng=np.random.default_rng(606)
 for _ in range(20):
  f=rng.normal(size=10);g=f+rng.normal(size=10)*.1;E=[(i,i+1) for i in range(9)];assert bottleneck(h0(f,E),h0(g,E))<=max(abs(f-g))+1e-10
  p=rng.permutation(10);inv=np.argsort(p);assert bottleneck(h0(f,E),h0(f[p],[(inv[i],inv[j]) for i,j in E]))<1e-10
 return dict(path_barcode=True,diagonal_matching=True,constant=True,translation=True,permutation=True,stability=True)

def analyze(path,out,oracle=None):
 d=pd.read_csv(path,parse_dates=['day']).set_index('day').sort_index()
 if d.index.has_duplicates or d.index.isna().any() or not np.isfinite(d[['y']+BASE].to_numpy()).all():raise ValueError('Invalid input')
 out=Path(out);out.mkdir(parents=True,exist_ok=True);stem=Path(path).stem.replace('_daily','');last=d.index.max().normalize()+pd.Timedelta(days=1);stats=[];bars=[];edges_out=[];nodes=[];pred=[]
 for fold in range(3):
  end=last-pd.Timedelta(days=56*(2-fold));start=end-pd.Timedelta(days=56);tr=d[d.index<start-pd.Timedelta(days=14)];te=d[(d.index>=start)&(d.index<end)]
  if len(tr)<90 or len(te)<10:continue
  graphs,f,pt,ym,ys=fields(tr,te);pred.append(pd.DataFrame(dict(day=te.index,fold=fold,y=te.y.to_numpy(),**pt)))
  nodes.extend([dict(fold=fold,node=i,day=str(day.date()),background=f['background'][i],quadratic=f['quadratic_1.0'][i],training_y_mean=ym,training_y_sd=ys) for i,day in enumerate(tr.index)])
  for metric,X in graphs.items():
   dist=cdist(X,X);np.fill_diagonal(dist,np.inf);order=np.argsort(dist,axis=1,kind='stable')
   for k in [6,12,24]:
    E=sorted({tuple(sorted((i,int(j)))) for i in range(len(tr)) for j in order[i,:k]});edges_out.extend([dict(fold=fold,metric=metric,k=k,i=i,j=j) for i,j in E])
    for direction,sgn in [('sublevel',1),('superlevel',-1)]:
     A=h0(sgn*f['background'],E);B=h0(sgn*f['quadratic_1.0'],E);db=bottleneck(A,B);bound=float(max(abs(f['background']-f['quadratic_1.0'])))
     if db>bound+1e-8:raise AssertionError('Finite graph stability violation')
     for model,V in [('background',A),('quadratic_1.0',B)]:
      finite=V[np.isfinite(V[:,1])];lifetimes=finite[:,1]-finite[:,0];stats.append(dict(source=stem,fold=fold,metric=metric,k=k,direction=direction,model=model,n=len(tr),edges=len(E),essential=int(np.isinf(V[:,1]).sum()),positive_bars=int((lifetimes>1e-10).sum()),max_finite_persistence=float(np.max(lifetimes,initial=0)),H0_bottleneck=db,vertex_supnorm_bound=bound,status='DETERMINISTIC_FITTED_GRAPH_ONLY'))
      for birth,death in V:
       if death>birth:bars.append(dict(fold=fold,metric=metric,k=k,direction=direction,model=model,birth=birth,death=death))
 if not pred:raise ValueError('No eligible folds')
 P=pd.concat(pred,ignore_index=True)
 if oracle is not None:
  O=pd.read_csv(oracle,parse_dates=['day']);assert O[['day','fold']].equals(P[['day','fold']]);assert np.allclose(O[['y','background','quadratic_1.0']],P[['y','background','quadratic_1.0']],rtol=1e-7,atol=1e-8)
 for suffix,table in [('summary',stats),('bars',bars),('edges',edges_out),('nodes',nodes)]:pd.DataFrame(table).to_csv(out/(stem+'_'+suffix+'.csv'),index=False)
 P.to_csv(out/(stem+'_identity_predictions.csv'),index=False)
 return pd.DataFrame(stats)

def sha(b):return hashlib.sha256(b).hexdigest()
def staged(p):
 p=Path(p)
 if not p.is_file() or p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged: '+str(p))
 return p

def reading(out):
 import re,subprocess,os,tempfile
 candidates=[p for p in Path('literature').iterdir() if p.suffix.lower()=='.pdf' and 'introductiontotopologicaldataanalysis' in re.sub('[^a-z]','',p.stem.lower())]
 pd.DataFrame([dict(path=str(p),bytes=p.stat().st_size) for p in candidates]).to_csv(out/'source_inventory.csv',index=False)
 if len(candidates)!=1:raise ValueError('Resolve one Chazal-Michel introduction PDF from source_inventory.csv')
 p=staged(candidates[0]);raw=p.read_bytes()
 if sha(raw)!='7c6982c4bced73fbadb15d47545643be01a10cb855d66b7d4891203be69368cd':raise ValueError('Reading PDF differs from native source')
 try:
  from pypdf import PdfReader
  pages=[x.extract_text() or '' for x in PdfReader(p).pages]
 except ImportError:
  import pymupdf
  with pymupdf.open(p) as d:pages=[x.get_text('text') for x in d]
 root=out/'reading';root.mkdir(exist_ok=True);env=dict(os.environ,PYTHONHASHSEED='0');commands=[]
 for name,expected in [('hh_reading_graph.py','3abbb86e5686f40af465ea46779cd5137f4479bd'),('hh_reading_radius.py','d790e30c1a22968a7d16c5792cfdd4dc1df0ba00')]:
  b=staged(name).read_bytes().replace(b'\r\n',b'\n')
  if hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()!=expected:raise ValueError('Canonical script changed')
  v=subprocess.run([sys.executable,name,'--selftest'],capture_output=True,text=True,env=env);(root/(name+'.selftest.log')).write_text(v.stdout+v.stderr,encoding='utf-8')
  if v.returncode:raise ValueError('Reading selftest failed')
 with tempfile.TemporaryDirectory() as tmp:
  t=Path(tmp)/'chazal2021_response_R06.txt';t.write_text('\n'.join(f'=== p.{i+1} ===\n'+x for i,x in enumerate(pages)),encoding='utf-8');h=sha(t.read_bytes())
  for kind in ['graph','radius']:
   cmd=[sys.executable,'hh_reading_'+kind+'.py',str(t),'--root',str(root),'--tag','R06','--seed','sublevel;regression;stability;function']
   cmd+=['--klocal','40','--twin','1.01','--maxdf','.85','--top-edges','100000'] if kind=='graph' else ['--cover','1','--maxpar','12']
   v=subprocess.run(cmd,capture_output=True,text=True,env=env);(root/(kind+'.log')).write_text(v.stdout+v.stderr,encoding='utf-8');commands.append(cmd)
   if v.returncode:raise ValueError('Reading run failed')
 expanded=[13,14,15,19,20,21];(root/'expanded_pages.md').write_text('\n\n'.join(f'## PDF p.{i}\n\n'+pages[i-1] for i in expanded),encoding='utf-8')
 rec=dict(pdf=str(p),pdf_sha256=sha(raw),text_sha256=h,commands=commands,expanded_pages=expanded);(out/'reading_receipt.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');return rec

def main():
 if '--selftest' in sys.argv:print(selftest());return
 out=Path('met/response_H0_R06');out.mkdir(parents=True,exist_ok=True);(out/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}')
 I=pd.read_csv(staged('met/nonlinear_control_R05/input_inventory.csv'));A=pd.read_csv(staged('met/nonlinear_control_R05/artifact_inventory.csv'));hashes=dict(zip(A.path.str.replace('\\','/',regex=False),A.sha256));inputs=[]
 if len(I)!=24 or I.path.nunique()!=24:raise ValueError('Expected 24 R05 input entries')
 for row in I.itertuples():
  p=staged(row.path.replace('\\','/'));q=staged(Path('met/nonlinear_control_R05')/(p.stem.replace('_daily','')+'_predictions.csv'))
  for file,expected in [(p,row.sha256),(q,hashes[str(q).replace('\\','/')])]:
   b=file.read_bytes();lf=b.replace(b'\r\n',b'\n')
   if expected not in [sha(b),sha(lf),sha(lf.replace(b'\n',b'\r\n'))]:raise ValueError('Changed input: '+str(file))
   inputs.append(dict(path=str(file),sha256=sha(b)))
 pd.DataFrame(inputs).to_csv(out/'input_inventory.csv',index=False);read=reading(out);summaries=[]
 for i in range(0,len(inputs),2):summaries.append(analyze(inputs[i]['path'],out,inputs[i+1]['path']))
 summary=pd.concat(summaries,ignore_index=True);summary.to_csv(out/'summary.csv',index=False)
 note=staged('literature/R06_response_H0_notes.md').read_text(encoding='utf-8');plans=[]
 for kind in ['METHOD','READING']:
  p=staged('literature/'+kind+'_NOTES_v1.md');old=p.read_bytes();add=('\n\n'+note+('\n\n'+(out/'reading/graph/chazal2021_response_R06__R06_radius_v1.md').read_text(encoding='utf-8') if kind=='READING' else '')).encode()
  if TAG.encode() in old:
   if add.replace(b'\r\n',b'\n') not in old.replace(b'\r\n',b'\n'):raise ValueError('Notes collision')
  else:plans.append((p,old,add))
 for r in inputs:
  if sha(staged(r['path']).read_bytes())!=r['sha256']:raise ValueError('Input changed during run')
 for p,old,add in plans:
  if p.read_bytes()!=old:raise ValueError('Concurrent note modification')
 for p,old,add in plans:
  with p.open('ab') as f:f.write(add)
 rec=dict(status='R06_FITTED_GRAPH_H0_EXECUTED',cases=24,diagrams=len(summary),tests=selftest(),reading=read,posterior=False,causal=False,parameter_uncertainty=False,H1=False,new_predictor=False,code_sha256=sha(Path(__file__).read_bytes()))
 (out/'execution.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');pd.DataFrame([dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p.read_bytes())) for p in out.rglob('*') if p.is_file() and p.name not in ['artifact_inventory.csv','run.log']]).to_csv(out/'artifact_inventory.csv',index=False)
 print(summary.query("metric=='full_design' and k==12 and direction=='sublevel'").to_string(index=False));print(json.dumps(rec,indent=2))
if __name__=='__main__':main()
