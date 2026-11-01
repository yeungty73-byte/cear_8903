"""R05 nonlinear control: no persistence feature and no causal estimator."""
from pathlib import Path
import hashlib,itertools,json,os,subprocess,sys,tempfile
import numpy as np,pandas as pd
from scipy.linalg import solve
from scipy.spatial.distance import cdist
import hm80_refit_core as F
TAG='R05_NONLINEAR_CONTROL'
BASE=['bg','logwind','rh','temperature']
OLD=F.VARIANTS+['local_weather_k12','local_sensor_k12','local_centroid_k12']

def predict(train,test):
 pred={}
 for v in F.VARIANTS:
  A,B,y,ym,ys,names=F.transform(train,test,v);b=F.fit(A,y);pred[v]=ym+ys*(B@b)
  if v=='background':res=train.y.to_numpy()-(ym+ys*(A@b));X,Z,Y,mean,scale,labels=A,B,y,ym,ys,names
 ref=train[BASE+['X_sensor','XL_sensor']].to_numpy();med=np.median(ref,axis=0);iqr=np.quantile(ref,.75,axis=0)-np.quantile(ref,.25,axis=0)
 if (iqr<=0).any():raise ValueError('Zero training IQR')
 for g in ['weather','sensor','centroid']:
  cols=BASE if g=='weather' else BASE+['X_'+g,'XL_'+g];dim=len(cols);D=cdist((test[cols].to_numpy()-med[:dim])/iqr[:dim],(train[cols].to_numpy()-med[:dim])/iqr[:dim]);ids=np.argsort(D,axis=1,kind='stable')[:,:12];pred['local_'+g+'_k12']=pred['background']+.5*res[ids].mean(axis=1)
 ix=[labels.index(k) for k in ['background','logwind','rh','temperature']];pairs=list(itertools.combinations_with_replacement(ix,2))
 Q=np.column_stack([X[:,i]*X[:,j] for i,j in pairs]);R=np.column_stack([Z[:,i]*Z[:,j] for i,j in pairs]);mu=Q.mean(axis=0);sd=Q.std(axis=0);keep=sd>1e-12
 Q=(Q[:,keep]-mu[keep])/sd[keep];R=(R[:,keep]-mu[keep])/sd[keep];A=np.column_stack([X,Q]);B=np.column_stack([Z,R]);diag=[]
 for penalty in [.1,1.,10.]:
  P=np.diag(np.r_[np.repeat(1e-6,X.shape[1]),np.repeat(penalty,Q.shape[1])]);P[0,0]=0;G=A.T@A+P;b=solve(G,A.T@Y,assume_a='pos');name='quadratic_'+str(penalty);pred[name]=mean+scale*(B@b);diag.append(dict(model=name,design_columns=A.shape[1],quadratic_columns=Q.shape[1],condition_number=float(np.linalg.cond(G))))
 return pred,diag

def run_cell(path):
 d=pd.read_csv(path,parse_dates=['day']).set_index('day').sort_index();cols=['y','H','L']+BASE+['X_sensor','XL_sensor','X_centroid','XL_centroid']
 if d.index.has_duplicates or d.index.isna().any() or not np.isfinite(d[cols].to_numpy()).all():raise ValueError('Invalid daily observations')
 last=d.index.max().normalize()+pd.Timedelta(days=1);rows=[];diagnostics=[];folds=[]
 for f in range(3):
  end=last-pd.Timedelta(days=56*(2-f));start=end-pd.Timedelta(days=56);tr=d[d.index<start-pd.Timedelta(days=14)];te=d[(d.index>=start)&(d.index<end)]
  if len(tr)<90 or len(te)<10:folds.append(dict(fold=f,train_days=len(tr),test_days=len(te),status='TOO_THIN'));continue
  assert tr.index.max()<te.index.min()-pd.Timedelta(days=14)
  pred,diag=predict(tr,te);rows.append(pd.DataFrame({'day':te.index,'fold':f,'y':te.y.to_numpy(),**pred}));diagnostics.extend([dict(fold=f,**r) for r in diag]);folds.append(dict(fold=f,train_days=len(tr),test_days=len(te),status='EXECUTED'))
 if not rows:raise ValueError('No eligible folds')
 P=pd.concat(rows,ignore_index=True)
 if P.day.duplicated().any() or not np.isfinite(P.drop(columns=['day']).to_numpy()).all():raise ValueError('Invalid output')
 return P,pd.DataFrame(folds),pd.DataFrame(diagnostics)

def losses(P):
 rows=[];days=(pd.DatetimeIndex(P.day)-pd.Timestamp('1970-01-05')).days.to_numpy()
 for L in [14,28]:
  _,ids=np.unique(days//L,return_inverse=True);nb=ids.max()+1;W=np.random.default_rng(5000+L).exponential(size=(6000,nb));den=W@np.bincount(ids)
  for m in ['quadratic_0.1','quadratic_1.0','quadratic_10.0']:
   for r in ['background','local_weather_k12','local_sensor_k12','local_centroid_k12']:
    e=(P[m]-P.y).to_numpy();delta=(P[r]-P.y).to_numpy()**2-e**2;z=(W@np.bincount(ids,weights=delta))/den;lo,md,hi=np.quantile(z,[.025,.5,.975]);rows.append(dict(model=m,reference=r,block_days=L,blocks=nb,days=len(P),RMSE=float(np.sqrt(np.mean(e**2))),MAE=float(np.mean(abs(e))),reference_minus_model_MSE=float(delta.mean()),conditional_lo=float(lo),conditional_median=float(md),conditional_hi=float(hi),conditional_Pr_positive=float((z>0).mean()),status='NO_VERDICT_TOO_FEW_BLOCKS' if nb<30 else 'NO_VERDICT_DEVELOPMENT_REUSE'))
 return pd.DataFrame(rows)

def selftest():
 rng=np.random.default_rng(505);d=pd.DataFrame({k:rng.normal(size=180) for k in ['y','H','L']+BASE+['X_sensor','XL_sensor','X_centroid','XL_centroid']},index=pd.date_range('2023-01-01',periods=180));tr=d.iloc[:120];te=d.iloc[140:];a,_=predict(tr,te);q=te.copy();q.y=999.;b,_=predict(tr,q);c,_=predict(tr,te.iloc[:1])
 assert all(np.array_equal(a[k],b[k]) for k in a);assert all(np.allclose(a[k][0],c[k][0]) for k in a)
 return dict(test_outcome_excluded=True,test_batch_invariance=True)

def sha(b):return hashlib.sha256(b).hexdigest()
def staged(p):
 p=Path(p)
 if not p.is_file() or p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged: '+str(p))
 return p

def reading(out):
 R=json.loads(staged('met/geometry_prediction_R03/reading_receipt.json').read_text());p=staged(R['pdf'].replace('\\','/'));b=p.read_bytes()
 if sha(b)!=R['pdf_sha256']:raise ValueError('Book changed')
 try:
  from pypdf import PdfReader
  pages=[x.extract_text() or '' for x in PdfReader(p).pages]
 except ImportError:
  import pymupdf
  with pymupdf.open(p) as doc:pages=[x.get_text('text') for x in doc]
 root=out/'reading';root.mkdir(exist_ok=True);env=dict(os.environ,PYTHONHASHSEED='0');commands=[]
 for name in ['hh_reading_graph.py','hh_reading_radius.py']:
  v=subprocess.run([sys.executable,name,'--selftest'],capture_output=True,text=True,env=env);(root/(name+'.selftest.log')).write_text(v.stdout+v.stderr,encoding='utf-8')
  if v.returncode:raise ValueError('Reading selftest failed')
 with tempfile.TemporaryDirectory() as tmp:
  t=Path(tmp)/'ballester2026_R05.txt';t.write_text('\n'.join(f'=== p.{i+1} ===\n'+x for i,x in enumerate(pages)),encoding='utf-8');h=sha(t.read_bytes())
  for kind in ['graph','radius']:
   cmd=[sys.executable,'hh_reading_'+kind+'.py',str(t),'--root',str(root),'--tag','R05','--seed','regression;regularization;generalization;empirical risk']
   cmd+=['--klocal','40','--twin','1.01','--maxdf','.85','--top-edges','100000'] if kind=='graph' else ['--cover','1','--maxpar','12']
   v=subprocess.run(cmd,capture_output=True,text=True,env=env);(root/(kind+'.log')).write_text(v.stdout+v.stderr,encoding='utf-8');commands.append(cmd)
   if v.returncode:raise ValueError('Reading command failed')
 expanded=[17,18,36,37,38,39,44,45]
 (root/'expanded_pages.md').write_text('\n\n'.join(f'## PDF p.{i}\n\n'+pages[i-1] for i in expanded),encoding='utf-8')
 rec=dict(pdf=str(p),pdf_sha256=sha(b),text_sha256=h,commands=commands,expanded_pages=expanded);(out/'reading_receipt.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');return rec

def main():
 if '--selftest' in sys.argv:print(selftest());return
 for name,expected in [('hm80_refit_core.py','2ab63b5229e7da757060f7911305a5254c60fbd7'),('hh_reading_graph.py','3abbb86e5686f40af465ea46779cd5137f4479bd'),('hh_reading_radius.py','d790e30c1a22968a7d16c5792cfdd4dc1df0ba00')]:
  b=staged(name).read_bytes().replace(b'\r\n',b'\n')
  if hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()!=expected:raise ValueError('Dependency changed: '+name)
 out=Path('met/nonlinear_control_R05');out.mkdir(parents=True,exist_ok=True);(out/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}')
 R=json.loads(staged('met/redo_R02/execution.json').read_text());items=R['inputs']
 if len(items)!=24:raise ValueError('Expected 24 R02 inputs')
 inventory=[]
 for name,h in items.items():
  p=staged(name.replace('\\','/'));b=p.read_bytes();lf=b.replace(b'\r\n',b'\n')
  if h not in [sha(b),sha(lf),sha(lf.replace(b'\n',b'\r\n'))]:raise ValueError('Daily input changed')
  inventory.append(dict(path=str(p),sha256=sha(b)))
 pd.DataFrame(inventory).to_csv(out/'input_inventory.csv',index=False);read=reading(out);results=[];scores=[]
 for item in inventory:
  p=Path(item['path']);P,T,D=run_cell(p);stem=p.stem.replace('_daily','');oldpath=staged(Path('met/geometry_prediction_R03')/(stem+'_predictions.csv'));O=pd.read_csv(oldpath,parse_dates=['day'])
  if not O[['day','fold']].equals(P[['day','fold']]) or not np.allclose(O[OLD+['y']],P[OLD+['y']],rtol=1e-7,atol=1e-8):raise ValueError('R03 comparison identity failed: '+stem)
  P.to_csv(out/(stem+'_predictions.csv'),index=False);T.to_csv(out/(stem+'_folds.csv'),index=False);D.to_csv(out/(stem+'_diagnostics.csv'),index=False);M=losses(P);M['source']=p.name;results.append(M)
  for m in OLD+['quadratic_0.1','quadratic_1.0','quadratic_10.0']:scores.append(dict(source=p.name,model=m,days=len(P),RMSE=float(np.sqrt(np.mean((P[m]-P.y)**2)))))
  item['R03_prediction_sha256']=sha(oldpath.read_bytes());item['R03_max_abs_difference']=float(abs(O[OLD].to_numpy()-P[OLD].to_numpy()).max())
 pd.concat(results,ignore_index=True).to_csv(out/'conditional_loss.csv',index=False);pd.DataFrame(scores).to_csv(out/'RMSE.csv',index=False)
 note=staged('literature/R05_nonlinear_notes.md').read_text(encoding='utf-8');plans=[]
 for k in ['METHOD','READING']:
  p=staged('literature/'+k+'_NOTES_v1.md');old=p.read_bytes();add=('\n\n'+note+('\n\n'+(out/'reading/graph/ballester2026_R05__R05_radius_v1.md').read_text(encoding='utf-8') if k=='READING' else '')).encode()
  if TAG.encode() in old:
   if add.replace(b'\r\n',b'\n') not in old.replace(b'\r\n',b'\n'):raise ValueError('Notes collision')
  else:plans.append((p,old,add))
 for item in inventory:
  if sha(staged(item['path']).read_bytes())!=item['sha256']:raise ValueError('Input changed during execution')
 for p,old,add in plans:
  if p.read_bytes()!=old:raise ValueError('Concurrent notes edit')
 for p,old,add in plans:
  with p.open('ab') as f:f.write(add)
 rec=dict(status='R05_NONLINEAR_CONTROL_EXECUTED',cells=len(inventory),inputs=inventory,tests=selftest(),reading=read,untouched_validation=False,causal=False,persistence_features=False,parameter_posterior=False,loss_scope='conditional empirical calendar-block loss functional',code_sha256=sha(Path(__file__).read_bytes()))
 (out/'execution.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');pd.DataFrame([dict(path=str(p),sha256=sha(p.read_bytes()),bytes=p.stat().st_size) for p in out.rglob('*') if p.is_file() and p.name not in ['run.log','artifact_inventory.csv']]).to_csv(out/'artifact_inventory.csv',index=False)
 print(pd.DataFrame(scores).to_string(index=False));print(json.dumps(rec,indent=2))
if __name__=='__main__':main()
