"""Restore R08 execution, checkpointing and scoped publication; no TeX promotion."""
from pathlib import Path
import hashlib,itertools,json,os,subprocess,sys,tempfile,shutil,zipfile
import numpy as np,pandas as pd
from scipy.linalg import solve
from scipy.spatial.distance import cdist
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
OUT=Path('met/field_weight_R08_exec')
TAG='R08_execution'

def digest(b):return hashlib.sha256(b).hexdigest()
def staged(p):
 p=Path(p)
 if not p.is_file() or p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged: '+str(p))
 return p

def write(p,b):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);t=p.with_name(p.name+'.part');t.write_bytes(b);os.replace(t,p)
def js(p,obj):write(p,json.dumps(obj,indent=2).encode())
def csv(p,table):write(p,table.to_csv(index=False).encode())
def checked(p,h):
 b=staged(p).read_bytes();lf=b.replace(b'\r\n',b'\n')
 if h not in [digest(x) for x in [b,lf,lf.replace(b'\n',b'\r\n')]]:raise ValueError('Input changed: '+str(p))
 return digest(b)

def h0(f,E):
 f=np.asarray(f);n=len(f);parent=np.arange(n);on=np.zeros(n,bool);adj=[[] for _ in f];bars=[]
 for i,j in E:adj[i].append(j);adj[j].append(i)
 def find(i):
  while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
  return i
 for i in np.argsort(f,kind='stable'):
  on[i]=True
  for j in adj[i]:
   if not on[j]:continue
   a,b=find(i),find(j)
   if a==b:continue
   if (f[a],a)>(f[b],b):a,b=b,a
   if f[i]>f[b]:bars.append((f[b],f[i]))
   parent[b]=a
 for i in range(n):
  if find(i)==i:bars.append((f[i],np.inf))
 return np.array(bars).reshape(-1,2)

def bottleneck(A,B):
 a=np.sort(A[np.isinf(A[:,1]),0]);b=np.sort(B[np.isinf(B[:,1]),0])
 if len(a)!=len(b):return np.inf
 essential=float(np.max(abs(a-b),initial=0));A=A[np.isfinite(A[:,1])];B=B[np.isfinite(B[:,1])];m,n=len(A),len(B)
 if m+n==0:return essential
 C=np.full((m+n,m+n),np.inf)
 if m and n:C[:m,:n]=np.max(abs(A[:,None]-B[None,:]),axis=2)
 for i in range(m):C[i,n+i]=(A[i,1]-A[i,0])/2
 for j in range(n):C[m+j,j]=(B[j,1]-B[j,0])/2
 C[m:,n:]=0;v=np.unique(C[np.isfinite(C)]);lo,hi=0,len(v)-1
 while lo<hi:
  mid=(lo+hi)//2
  if (maximum_bipartite_matching(csr_matrix(C<=v[mid]))>=0).all():hi=mid
  else:lo=mid+1
 return max(essential,float(v[lo]))

def design(tr,te):
 def raw(t):
  day=t.index.dayofyear.to_numpy();dow=t.index.dayofweek.to_numpy();X=pd.DataFrame(dict(intercept=1.,background=t.bg,logwind=t.logwind,rh=t.rh,temperature=t.temperature,sinyear=np.sin(2*np.pi*day/365.25),cosyear=np.cos(2*np.pi*day/365.25)),index=t.index)
  for j in range(1,7):X['dow'+str(j)]=(dow==j).astype(float)
  return X
 A=raw(tr);B=raw(te);mu=A.mean();sd=A.std(ddof=0);keep=['intercept']+[k for k in A if k!='intercept' and sd[k]>1e-12];A=A[keep].copy();B=B[keep].copy()
 for k in keep:
  if k!='intercept':A[k]=(A[k]-mu[k])/sd[k];B[k]=(B[k]-mu[k])/sd[k]
 X=A.to_numpy();Z=B.to_numpy();ix=[keep.index(k) for k in ['background','logwind','rh','temperature']];pairs=list(itertools.combinations_with_replacement(ix,2));Q=np.column_stack([X[:,i]*X[:,j] for i,j in pairs]);R=np.column_stack([Z[:,i]*Z[:,j] for i,j in pairs]);m=Q.mean(0);s=Q.std(0);ok=s>1e-12;Q=(Q[:,ok]-m[ok])/s[ok];R=(R[:,ok]-m[ok])/s[ok];ym=float(tr.y.mean());ys=float(tr.y.std(ddof=0))
 if not ys>1e-12:raise ValueError('Constant training response')
 return {'background':(X,Z,np.r_[0.,np.repeat(1e-6,X.shape[1]-1)]),'quadratic_1.0':(np.c_[X,Q],np.c_[Z,R],np.r_[0.,np.repeat(1e-6,X.shape[1]-1),np.ones(Q.shape[1])])},(tr.y.to_numpy()-ym)/ys,ym,ys,X[:,1:]

def fit(X,y,p,w):
 w=w*len(w)/w.sum();return solve(X.T@(w[:,None]*X)+np.diag(p),X.T@(w*y),assume_a='pos')

def compute(d,draws=200):
 d=d.sort_index()
 if d.index.has_duplicates or d.index.isna().any() or not np.isfinite(d[['y','bg','logwind','rh','temperature']].to_numpy()).all():raise ValueError('Invalid daily data')
 end=d.index.max().normalize()+pd.Timedelta(days=1);start=end-pd.Timedelta(days=56);tr=d[d.index<start-pd.Timedelta(days=14)];te=d[(d.index>=start)&(d.index<end)]
 if len(tr)<90 or len(te)<10:raise ValueError('Insufficient last-fold data')
 models,y,ym,ys,Xg=design(tr,te);D=cdist(Xg,Xg);np.fill_diagonal(D,np.inf);order=np.argsort(D,axis=1,kind='stable');E=sorted({tuple(sorted((i,int(j)))) for i in range(len(tr)) for j in order[i,:12]});rows=[];summary=[];pred=pd.DataFrame(dict(day=te.index,y=te.y.to_numpy()))
 for m,(X,Z,p) in models.items():pred[m]=ym+ys*(Z@fit(X,y,p,np.ones(len(tr))))
 for L in [14,28]:
  _,ids=np.unique((tr.index-pd.Timestamp('1970-01-05')).days.to_numpy()//L,return_inverse=True);nb=ids.max()+1;W=np.random.default_rng(808+L).exponential(size=(draws,nb))
  for name,(X,Z,p) in models.items():
   baseline=X@fit(X,y,p,np.ones(len(tr)));A=h0(baseline,E);life=A[np.isfinite(A[:,1]),1]-A[np.isfinite(A[:,1]),0];u=[];db=[]
   for b,w in enumerate(W):
    f=X@fit(X,y,p,w[ids]);s=float(max(abs(f-baseline)));v=bottleneck(A,h0(f,E))
    if not np.isfinite(s+v) or v>s+1e-8:raise ValueError('Field stability failed')
    u.append(s);db.append(v);rows.append(dict(model=name,block_days=L,draw=b,supnorm_SD=s,bottleneck_SD=v))
   q=float(np.quantile(u,.95));summary.append(dict(model=name,block_days=L,blocks=int(nb),training_days=len(tr),test_days=len(te),draws=draws,baseline_max_finite_lifetime_SD=float(np.max(life,initial=0)),supnorm_q95_SD=q,bottleneck_q95_SD=float(np.quantile(db,.95)),long_bars_above_2q=int((life>2*q).sum()),status='CONDITIONAL_WEIGHT_SENSITIVITY_NOT_POPULATION_CONFIDENCE'))
 return pd.DataFrame(rows),pd.DataFrame(summary),pred

def reading(out):
 import importlib.metadata
 I=pd.read_csv(staged('met/response_H0_R06/source_inventory.csv'));p=staged(I.iloc[0].path.replace('\\','/'))
 if len(I)!=1 or digest(p.read_bytes())!='7c6982c4bced73fbadb15d47545643be01a10cb855d66b7d4891203be69368cd':raise ValueError('Reading source mismatch')
 try:
  from pypdf import PdfReader
  pages=[x.extract_text() or '' for x in PdfReader(p).pages];engine='pypdf'
 except ImportError:
  import pymupdf
  with pymupdf.open(p) as doc:pages=[x.get_text('text') for x in doc]
  engine='PyMuPDF'
 root=out/'reading';root.mkdir(exist_ok=True);commands=[];env=dict(os.environ,PYTHONHASHSEED='0')
 for name,h in [('hh_reading_graph.py','3abbb86e5686f40af465ea46779cd5137f4479bd'),('hh_reading_radius.py','d790e30c1a22968a7d16c5792cfdd4dc1df0ba00')]:
  b=staged(name).read_bytes().replace(b'\r\n',b'\n')
  if hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()!=h:raise ValueError('Reading program changed')
  v=subprocess.run([sys.executable,'-B',name,'--selftest'],capture_output=True,text=True,env=env);write(root/(name+'.selftest.log'),(v.stdout+v.stderr).encode())
  if v.returncode:raise ValueError('Reading selftest failed')
 with tempfile.TemporaryDirectory() as tmp:
  t=Path(tmp)/'chazal2021_R08_execution.txt';t.write_text('\n'.join(f'=== p.{i+1} ===\n'+x for i,x in enumerate(pages)),encoding='utf-8');h=digest(t.read_bytes())
  for kind in ['graph','radius']:
   cmd=[sys.executable,'-B','hh_reading_'+kind+'.py',str(t),'--root',str(root),'--tag','R08execution','--seed','bootstrap;confidence;regression;stability'];cmd+=['--klocal','40','--twin','1.01','--maxdf','.85','--top-edges','100000'] if kind=='graph' else ['--cover','1','--maxpar','12'];v=subprocess.run(cmd,capture_output=True,text=True,env=env);write(root/(kind+'.log'),(v.stdout+v.stderr).encode());commands.append(cmd)
   if v.returncode:raise ValueError('Reading failed')
 write(root/'expanded.md','\n\n'.join(f'## PDF p.{i}\n\n'+pages[i-1] for i in [19,20,21,22,25]).encode())
 js(out/'reading_receipt.json',dict(pdf=str(p),pdf_sha256=digest(p.read_bytes()),text_sha256=h,extractor=engine,version=importlib.metadata.version(engine),commands=commands))

def worker():
 OUT.mkdir(parents=True,exist_ok=True);notes=[Path('literature')/(k+'_NOTES_v1.md') for k in ['METHOD','READING']];before={str(p):staged(p).read_bytes() for p in notes};I=pd.read_csv(staged('met/nonlinear_control_R05/input_inventory.csv'));A=pd.read_csv(staged('met/nonlinear_control_R05/artifact_inventory.csv'));oraclehash=dict(zip(A.path.str.replace('\\','/',regex=False),A.sha256));inventory=[]
 if len(I)!=24 or I.path.nunique()!=24:raise ValueError('Expected 24 cases')
 for r in I.itertuples():
  p=Path(r.path.replace('\\','/'));q=Path('met/nonlinear_control_R05')/(p.stem.replace('_daily','')+'_predictions.csv');inventory.append(dict(path=str(p),input_sha256=checked(p,r.sha256),oracle=str(q),oracle_sha256=checked(q,oraclehash[q.as_posix()])))
 csv(OUT/'input_inventory.csv',pd.DataFrame(inventory));js(OUT/'execution.json',dict(status='RUNNING',cases=24));reading(OUT);allrows=[];codehash=digest(Path(__file__).read_bytes())
 for i,r in enumerate(inventory,1):
  stem=Path(r['path']).stem;cache=OUT/(stem+'_case.json');finger=dict(**r,code_sha256=codehash,draws=200)
  if cache.exists():
   old=json.loads(cache.read_text());files=old.get('files',{})
   reuse=old.get('fingerprint')==finger and bool(files) and all(Path(p).exists() and digest(Path(p).read_bytes())==h for p,h in files.items())
  else:reuse=False
  if not reuse:
   d=pd.read_csv(r['path'],parse_dates=['day']).set_index('day');draws,S,P=compute(d);O=pd.read_csv(r['oracle'],parse_dates=['day']);O=O[O.fold.eq(2)].sort_values('day').reset_index(drop=True)
   if not O.day.equals(P.day) or not np.allclose(O[['y','background','quadratic_1.0']],P[['y','background','quadratic_1.0']],rtol=1e-7,atol=1e-8):raise ValueError('R05 point prediction identity failed')
   S['source']=Path(r['path']).name;draws['source']=Path(r['path']).name;outputs={}
   for suffix,table in [('draws',draws),('summary',S),('predictions',P)]:p=OUT/(stem+'_'+suffix+'.csv');csv(p,table);outputs[str(p)]=digest(p.read_bytes())
   js(cache,dict(fingerprint=finger,files=outputs))
  S=pd.read_csv(OUT/(stem+'_summary.csv'));allrows.append(S);csv(OUT/'summary.csv',pd.concat(allrows,ignore_index=True));js(OUT/'progress.json',dict(completed=i,total=24));print(f'R08 case {i}/24 '+stem+(' reused' if reuse else ' executed'),flush=True)
 for r in inventory:
  if digest(staged(r['path']).read_bytes())!=r['input_sha256'] or digest(staged(r['oracle']).read_bytes())!=r['oracle_sha256']:raise ValueError('Inputs changed during run')
 addition=('\n\n## R08_EXECUTION_LANE\n\nExecuted the published R08 fixed-graph block-weight sensitivity specification across all 24 R05 cases, last fold only, 200 shared block-weight draws per 14/28-day setting. Summary: met/field_weight_R08_exec/summary.csv. Conditional perturbation summaries are not population confidence or a parametric response posterior. R07 warnings and visual review remain open; no TeX or PDF promoted.\n').encode();updates=[]
 for p in notes:
  old=before[str(p)]
  if p.read_bytes()!=old:raise ValueError('Concurrent master-note edit')
  if b'## R08_EXECUTION_LANE' in old and addition not in old.replace(b'\r\n',b'\n'):raise ValueError('Execution note collision')
  if b'## R08_EXECUTION_LANE' not in old:write(p,old+addition)
  updates.append(dict(path=str(p),sha256=digest(p.read_bytes())))
 js(OUT/'note_updates.json',updates);js(OUT/'execution.json',dict(status='R08_EXECUTED',cases=24,draws=200,population_confidence=False,promoted=False,code_sha256=codehash));csv(OUT/'artifact_inventory.csv',pd.DataFrame([dict(path=str(p),sha256=digest(p.read_bytes())) for p in OUT.rglob('*') if p.is_file() and not p.name.endswith('.part') and p.name!='artifact_inventory.csv']))

def git(*args,check=True):
 r=subprocess.run(['git',*args],capture_output=True,text=True)
 if check and r.returncode:raise RuntimeError(r.stdout+r.stderr)
 return r

def guard():
 from urllib.parse import urlsplit
 if git('branch','--show-current').stdout.strip()!='main':raise ValueError('Use main')
 for name in ['rebase-merge','rebase-apply','MERGE_HEAD','CHERRY_PICK_HEAD']:
  if Path(git('rev-parse','--git-path',name).stdout.strip()).exists():raise ValueError('Existing Git operation; nothing aborted')
 for flags in [[],['--push']]:
  urls=git('remote','get-url',*flags,'--all','origin').stdout.splitlines()
  if not urls:raise ValueError('Missing origin')
  for u in urls:
   p=urlsplit('ssh://git@github.com/'+u[15:] if u.startswith('git@github.com:') else u)
   if p.scheme not in ['ssh','https'] or p.hostname!='github.com' or p.path.rstrip('/').removesuffix('.git')!='/yeungty73-byte/cear_8903' or p.query or p.fragment:raise ValueError('Wrong origin')
 git('diff','HEAD','--quiet','--','literature/METHOD_NOTES_v1.md','literature/READING_NOTES_v1.md')

def publish_files(files,message):
 if git('branch','--show-current').stdout.strip()!='main' or git('diff','--name-only','--diff-filter=U').stdout.strip():raise ValueError('Git state changed; no commit made')
 for state in ['rebase-merge','rebase-apply','MERGE_HEAD','CHERRY_PICK_HEAD']:
  if Path(git('rev-parse','--git-path',state).stdout.strip()).exists():raise ValueError('Existing Git operation; no commit made')
 git('add','-f','--',*files)
 if git('diff','--cached','--quiet','--',*files,check=False).returncode:git('commit','--only','-m',message,'--',*files)

def run():
 guard();git('pull','--rebase','--autostash','origin','main');guard()
 b=staged('hh_autopush.py').read_bytes().replace(b'\r\n',b'\n')
 if hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()!='980a12874dc98f4246026dc686be95d86cd45f08':raise ValueError('Checkpoint wrapper changed')
 import hh_autopush as A
 def checkpoint(tag,live,snap,paths,note,cwd=None):
  try:
   shutil.copyfile(live,snap);files=[snap,snap+'.hb']+[str(p) for p in OUT.rglob('*') if p.is_file() and not p.name.endswith('.part')];files=[p for p in files if Path(p).exists()];publish_files(files,'[R08 checkpoint] '+note);r=git('push','origin','HEAD:main',check=False);return 'pushed' if r.returncode==0 else 'Checkpoint committed locally; push deferred until job closes'
  except Exception as e:return 'Checkpoint error: '+str(e)
 def no_abort(cwd=None):
  for name in ['rebase-merge','rebase-apply']:
   if Path(git('rev-parse','--git-path',name).stdout.strip()).exists():raise ValueError('Existing rebase; not aborted')
 A.push=checkpoint;A.end_rebase=no_abort
 status=A.run([sys.executable,'-B',__file__,'--worker'],TAG,5,[])
 if status!=0:raise ValueError('Worker failed; preserved checkpoints and live log')
 for r in json.loads((OUT/'note_updates.json').read_text()):
  if digest(staged(r['path']).read_bytes())!=r['sha256']:raise ValueError('Notes changed after worker')
 publish_files(['literature/METHOD_NOTES_v1.md','literature/READING_NOTES_v1.md'],'R08 completed execution notes')
 git('pull','--rebase','--autostash','origin','main')
 if git('diff','--name-only','--diff-filter=U').stdout.strip():raise ValueError('Unresolved working-tree conflicts; review preserved files')
 git('push','origin','HEAD:main')
 head=git('rev-parse','HEAD').stdout.strip();remote=git('ls-remote','origin','refs/heads/main').stdout.split()[0]
 if head!=remote:raise ValueError('Remote head verification failed')
 print('R08_COMPLETE\nVERIFIED_REMOTE_HEAD='+head)


def selftest():
 E=[(0,1),(1,2)];A=h0(np.array([0.,2.,0.]),E)
 assert bottleneck(A,A)==0 and bottleneck(A,h0(np.array([3.,5.,3.]),E))==3
 rng=np.random.default_rng(88);X=np.c_[np.ones(50),rng.normal(size=(50,3))];y=rng.normal(size=50);p=np.r_[0.,np.ones(3)]
 assert np.allclose(fit(X,y,p,np.ones(50)),fit(X,y,p,np.repeat(5.,50)))
 return dict(bottleneck_identity=True,translation=True,weight_scale_invariance=True)

def main():
 if '--selftest' in sys.argv:print(selftest())
 elif '--worker' in sys.argv:worker()
 elif '--run' in sys.argv:run()
 else:raise SystemExit('Use --run from the repository root')
if __name__=='__main__':main()
