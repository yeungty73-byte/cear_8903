"""R03: forward development evaluation of geometry-guided residual correction.
Geometry-informed, not a persistence-feature model or causal effect estimator.
"""
from pathlib import Path
import argparse,hashlib,json,os,re,subprocess,sys
import numpy as np,pandas as pd
from scipy.spatial.distance import cdist
import hm80_refit_core as F
TAG='R03_PREDICT'
BASE=['bg','logwind','rh','temperature']
BLOBS={'hm80_refit_core.py':'2ab63b5229e7da757060f7911305a5254c60fbd7','hh_reading_graph.py':'3abbb86e5686f40af465ea46779cd5137f4479bd','hh_reading_radius.py':'d790e30c1a22968a7d16c5792cfdd4dc1df0ba00'}

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def local(p):
 p=Path(p)
 if not p.is_file() or p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged: '+str(p))
 return p

def predict(train,test):
 predictions={};details=[]
 for variant in F.VARIANTS:
  X,Z,y,ym,ys,names=F.transform(train,test,variant);beta=F.fit(X,y)
  predictions[variant]=ym+ys*(Z@beta)
  if variant=='background':residual=train.y.to_numpy()-(ym+ys*(X@beta))
 ref=train[BASE+['X_sensor','XL_sensor']].to_numpy();center=np.median(ref,axis=0);scale=np.quantile(ref,.75,axis=0)-np.quantile(ref,.25,axis=0)
 if (scale<=0).any():raise ValueError('Zero training IQR; no silent scaling fallback')
 for geometry in ['weather','sensor','centroid']:
  cols=BASE if geometry=='weather' else BASE+['X_'+geometry,'XL_'+geometry]
  dim=len(cols);A=(train[cols].to_numpy()-center[:dim])/scale[:dim];B=(test[cols].to_numpy()-center[:dim])/scale[:dim]
  distances=cdist(B,A);order=np.argsort(distances,axis=1,kind='stable')
  for k in [6,12,24]:
   if len(train)<k:raise ValueError('Too few training neighbors')
   predictions[f'local_{geometry}_k{k}']=predictions['background']+.5*residual[order[:,:k]].mean(axis=1)
  for i,date in enumerate(test.index):
   ids=order[i,:12];lags=(date-train.index[ids]).days
   details.append(dict(day=str(date.date()),geometry=geometry,nearest_distance=float(distances[i,ids[0]]),radius12=float(distances[i,ids[-1]]),median_neighbor_age_days=float(np.median(lags)),min_neighbor_age_days=int(lags.min())))
 return predictions,pd.DataFrame(details)

def folds(d):
 last=d.index.max().normalize()+pd.Timedelta(days=1)
 for f in range(3):
  end=last-pd.Timedelta(days=56*(2-f));start=end-pd.Timedelta(days=56)
  yield f,d[d.index<start-pd.Timedelta(days=14)],d[(d.index>=start)&(d.index<end)]

def loss_summary(P,draws=2000):
 models=[c for c in P if c not in ['day','fold','y']];rows=[]
 for block in [14,28]:
  t=(pd.DatetimeIndex(P.day)-pd.Timestamp('1970-01-05')).days.to_numpy();keys=np.array([str(f)+':'+str(b) for f,b in zip(P.fold,t//block)])
  _,ids=np.unique(keys,return_inverse=True);nb=ids.max()+1;counts=np.bincount(ids);W=np.random.default_rng(903+block).exponential(size=(draws,nb));den=W@counts
  for model in models:
   if model=='background':continue
   e=P[model].to_numpy()-P.y.to_numpy()
   references=['background']
   if model.startswith(('local_sensor','local_centroid')):references+=['local_weather_'+model.split('_')[-1],model.split('_')[1]]
   elif model.startswith('local_weather'):references=['background']
   for reference in references:
    delta=(P[reference].to_numpy()-P.y.to_numpy())**2-e**2
    series=pd.Series(delta,index=pd.DatetimeIndex(P.day));lag=series.reindex(series.index-pd.Timedelta(days=1)).to_numpy();mask=np.isfinite(lag);corr=float(np.corrcoef(delta[mask],lag[mask])[0,1]) if mask.sum()>3 and np.std(delta[mask])>0 and np.std(lag[mask])>0 else np.nan
    draw=(W@np.bincount(ids,weights=delta))/den;lo,md,hi=np.quantile(draw,[.025,.5,.975])
    rows.append(dict(model=model,reference=reference,loss_difference_lag1day_corr=corr,test_days=len(P),block_days=block,observed_blocks=nb,RMSE=float(np.sqrt(np.mean(e**2))),MAE=float(np.mean(abs(e))),reference_minus_model_MSE=float(delta.mean()),conditional_BB_lo=float(lo),conditional_BB_median=float(md),conditional_BB_hi=float(hi),conditional_BB_Pr_improvement=float((draw>0).mean()),status='NO_VERDICT_TOO_FEW_BLOCKS' if nb<30 else 'CONDITIONAL_LOSS_FUNCTIONAL_NOT_CAUSAL'))
 return pd.DataFrame(rows)

def analyze(path,out,oracle=None):
 path=local(path);h=sha(path);d=pd.read_csv(path);d['day']=pd.to_datetime(d.day,errors='raise');d=d.set_index('day').sort_index()
 cols=['y','H','L']+BASE+['X_sensor','XL_sensor','X_centroid','XL_centroid']
 if d.index.isna().any() or d.index.has_duplicates or not np.isfinite(d[cols].to_numpy()).all():raise ValueError('Invalid daily inputs')
 pred=[];near=[];fs=[]
 for f,train,test in folds(d):
  if len(train)<90 or len(test)<10:fs.append(dict(fold=f,train_days=len(train),test_days=len(test),status='TOO_THIN'));continue
  if train.index.max()>=test.index.min()-pd.Timedelta(days=14):raise AssertionError('Embargo violated')
  p,details=predict(train,test);row=pd.DataFrame({'day':test.index,'fold':f,'y':test.y.to_numpy(),**p});pred.append(row);details['fold']=f;near.append(details)
  fs.append(dict(fold=f,train_days=len(train),test_days=len(test),train_end=str(train.index.max().date()),test_start=str(test.index.min().date()),test_end=str(test.index.max().date()),status='EXECUTED'))
 out=Path(out);out.mkdir(parents=True,exist_ok=True);stem=path.stem.replace('_daily','')
 pd.DataFrame(fs).to_csv(out/(stem+'_folds.csv'),index=False)
 if not pred:return dict(source=str(path),input_sha256=h,status='NO_ELIGIBLE_FOLDS')
 P=pd.concat(pred,ignore_index=True)
 if P.day.duplicated().any():raise AssertionError('Repeated test dates')
 oracle_check=None
 if oracle is not None:
  O=pd.read_csv(local(oracle));O['day']=pd.to_datetime(O.day);O=O.sort_values(['fold','day']).reset_index(drop=True);Q=P.sort_values(['fold','day']).reset_index(drop=True)
  if len(O)!=len(Q) or not O[['day','fold']].equals(Q[['day','fold']]):raise AssertionError('Legacy test days differ')
  err=float(abs(O[F.VARIANTS+['y']].to_numpy()-Q[F.VARIANTS+['y']].to_numpy()).max())
  if not np.allclose(O[F.VARIANTS+['y']],Q[F.VARIANTS+['y']],rtol=1e-7,atol=1e-8):raise AssertionError('Legacy predictions not reproduced')
  oracle_check=dict(path=str(oracle),sha256=sha(oracle),max_abs_difference=err)
 metrics=loss_summary(P);metrics['source']=path.name
 P.to_csv(out/(stem+'_predictions.csv'),index=False);N=pd.concat(near,ignore_index=True);N.to_csv(out/(stem+'_neighbors.csv'),index=False);metrics.to_csv(out/(stem+'_loss.csv'),index=False)
 foldrows=[]
 for f,g in P.groupby('fold'):
  for model in [c for c in P if c not in ['day','fold','y']]:foldrows.append(dict(fold=int(f),model=model,days=len(g),RMSE=float(np.sqrt(np.mean((g[model]-g.y)**2)))))
 pd.DataFrame(foldrows).to_csv(out/(stem+'_fold_scores.csv'),index=False)
 N.groupby(['fold','geometry']).agg(median_neighbor_age_days=('median_neighbor_age_days','median'),max_radius12=('radius12','max')).reset_index().to_csv(out/(stem+'_neighbor_summary.csv'),index=False)
 if sha(path)!=h:raise ValueError('Input changed')
 print(metrics[(metrics.block_days==28)&metrics.model.isin(['background','sensor','centroid','local_weather_k12','local_sensor_k12','local_centroid_k12'])&metrics.reference.eq('background')][['source','model','test_days','observed_blocks','RMSE','reference_minus_model_MSE','status']].to_string(index=False))
 return dict(source=str(path),input_sha256=h,status='DEVELOPMENT_PREDICTIONS_EXECUTED',test_days=len(P),oracle=oracle_check)

def tests():
 rng=np.random.default_rng(903);index=pd.date_range('2024-01-01',periods=180)
 d=pd.DataFrame({k:rng.normal(size=180) for k in ['y','H','L']+BASE+['X_sensor','XL_sensor','X_centroid','XL_centroid']},index=index)
 train=d.iloc[:120];test=d.iloc[140:];a,_=predict(train,test);changed=test.copy();changed.y=1e9;b,_=predict(train,changed)
 if not all(np.array_equal(a[k],b[k]) for k in a):raise AssertionError('Test outcome leakage')
 single,_=predict(train,test.iloc[:1]);assert all(np.allclose(a[k][0],single[k][0]) for k in a)
 P=pd.DataFrame({'day':test.index,'fold':0,'y':test.y,'background':0.,'identical':0.});M=loss_summary(P,100)
 assert M.reference_minus_model_MSE.eq(0).all() and M.conditional_BB_lo.eq(0).all()
 return dict(test_y_excluded=True,test_batch_scaling_independent=True,identical_loss_zero=True)

def main():
 p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');a=p.parse_args()
 if a.selftest:print(tests());return
 for name,expected in BLOBS.items():
  b=local(name).read_bytes().replace(b'\r\n',b'\n');actual=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
  if actual!=expected:raise ValueError('Dependency changed: '+name)
 out=Path('met/geometry_prediction_R03');out.mkdir(parents=True,exist_ok=True);(out/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}')
 info=json.loads(local('met/redo_R02/execution.json').read_text());expected={k.replace('\\','/').split('/')[-1]:v for k,v in info['inputs'].items()}
 if info.get('status')!='CANONICAL_READING_AND_NATIVE_ANALYTICS_EXECUTED':raise ValueError('R02 incomplete')
 inventory=[]
 for name,h in expected.items():
  path=local(Path('met/hm80_refits')/name)
  if sha(path)!=h:raise ValueError('R02 input changed')
  inventory.append(dict(path=str(path),sha256=h,bytes=path.stat().st_size))
 pd.DataFrame(inventory).to_csv(out/'input_inventory.csv',index=False)
 rec=reading(out);results=[]
 for item in inventory:
  path=Path(item['path']);results.append(analyze(path,out,path.with_name(path.name.replace('_daily.csv','_predictions.csv'))))
 append_notes(out)
 result=dict(status='GEOMETRY_GUIDED_DEVELOPMENT_COMPARISON_EXECUTED',cells=results,reading=rec,tests=tests(),causal=False,untouched_validation=False,model_selection=False,persistence_features=False,full_tensor_model=False,code_sha256=sha(__file__))
 (out/'execution.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
 pd.DataFrame([dict(path=str(p),sha256=sha(p),bytes=p.stat().st_size) for p in out.rglob('*') if p.is_file() and p.name!='artifact_inventory.csv']).to_csv(out/'artifact_inventory.csv',index=False)
 print(json.dumps(result,indent=2))

def reading(out):
 bookkey='topologicaldataanalysisforneuralnetworks';matches=[p for p in Path('literature').iterdir() if p.suffix.lower()=='.pdf' and bookkey in re.sub('[^a-z]','',p.name.lower())]
 if len(matches)!=1:raise ValueError('Resolve one Ballester book: '+repr([str(p) for p in matches]))
 pdf=local(matches[0]);before=sha(pdf)
 try:
  from pypdf import PdfReader
  pages=[p.extract_text() or '' for p in PdfReader(pdf).pages];engine='pypdf'
 except ImportError:
  import pymupdf
  with pymupdf.open(pdf) as doc:pages=[p.get_text('text') for p in doc]
  engine='pymupdf'
 subset=[17,18,36,37,38,39,92,93]
 if len(pages)<93:raise ValueError('Unexpected book pagination')
 r=out/'reading';r.mkdir(exist_ok=True);p=out/'private_text';p.mkdir(exist_ok=True)
 jobs=[('ballester2026_predictive_full',list(range(1,len(pages)+1)),40,.85),('ballester2026_prediction_checks',subset,30,1.)];commands=[]
 env=dict(os.environ,PYTHONHASHSEED='0')
 for tool in ['graph','radius']:
  cmd=[sys.executable,'hh_reading_'+tool+'.py','--selftest'];v=subprocess.run(cmd,capture_output=True,text=True,env=env)
  (r/(tool+'_selftest.log')).write_text(v.stdout+v.stderr,encoding='utf-8')
  if v.returncode:raise RuntimeError('Reading selftest failed')
 for slug,ids,klocal,maxdf in jobs:
  text=p/(slug+'.txt');text.write_text('\n'.join(f'=== p.{i} ===\n'+pages[i-1] for i in ids),encoding='utf-8')
  for tool in ['graph','radius']:
   cmd=[sys.executable,'hh_reading_'+tool+'.py',str(text),'--root',str(r),'--tag','R03','--seed','prediction;generalization;training;test']
   cmd+=['--klocal',str(klocal),'--twin','1.01','--maxdf',str(maxdf),'--top-edges','100000'] if tool=='graph' else ['--cover','1','--maxpar','12']
   v=subprocess.run(cmd,capture_output=True,text=True,env=env);log=r/(slug+'_'+tool+'.log');log.write_text(v.stdout+v.stderr,encoding='utf-8');commands.append(dict(argv=cmd,returncode=v.returncode,log=str(log)))
   if v.returncode:raise RuntimeError('Reading command failed')
  N=pd.read_csv(r/'graph'/(slug+'__R03_nodes_v4.csv'))
  if not {'prediction','generalization','training','test'}.issubset(set(N.phrase)):raise ValueError('Seed lost')
 if sha(pdf)!=before:raise ValueError('Book changed during extraction')
 rec=dict(pdf=str(pdf),pdf_sha256=before,extractor=engine,pages=len(pages),focused_pdf_pages=subset,canonical_scripts=BLOBS,commands=commands,whole_book_comprehension=False)
 (out/'reading_receipt.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');return rec

def append_notes(out):
 radius=out/'reading/graph/ballester2026_prediction_checks__R03_radius_v1.md'
 read='\n## R03_PREDICT — topology diagnostics to evaluated response models\n\nBallester,Casacuberta,and Escalera(2026),Topological Data Analysis for Neural Networks. Full-book and focused-section runs execute canonical hh_reading_graph.py then hh_reading_radius.py with unchanged blob hashes. The full pass selected some catalogue fragments;the focused pages17,18,36–39,92–93 separate prediction loss,training/test distinctions and limitations. Source extraction is not exhaustive comprehension. Selected passages follow with PDF-page locators.\n\n'+radius.read_text(encoding='utf-8')+'\nImplementation consequence: evaluate candidate means on matched forward dates,not infer usefulness from changed topology. This source does not prescribe the local residual smoother or its parameters;those are declared CEAR development choices. The same test windows were inspected in HM80 and subsequent EDA;they are not untouched validation.\n'
 method='\n## R03_PREDICT — fixed-family forward predictive extension\n\nKeep all six HM80 models and reproduce their archived predictions numerically before comparison. Add background-model training residual averages over6,12,24training neighbors in weather-only,sensor-weighted,and centroid-weighted predictor geometry. Correction multiplier0.5;12neighbors primary. No best-k selection. Scale using training sensor medians/IQRs,identically for centroid comparison;weather uses the first4columns. Response values never enter distances. Residuals are in-sample background-model residuals used to train the correction;test responses enter scores only.\n\nReproduce three56dayforward windows with14dayembargo. Test predictions condition on contemporaneous observed covariates,not operational forecasts. No online model update within each test fold. Overlapping training sets and existing development reuse preclude an untouched-validation claim. Report neighbor distances and time separation;no causal/physical interpretation of predictive improvement.\n\nPaired loss uncertainty: positive exponential weights shared across model losses on observed calendar blocks,normalized through block observation counts. Block lengths14/28days;fold boundaries split blocks explicitly. This is a conditional Bayesian-bootstrap loss functional under exchangeability of observed blocks,not a Gaussian response likelihood,not a model-parameter posterior and not a Bayes factor. Fewer than30blocks prohibits a verdict. More blocks would not by itself verify independence;adjacent-day loss correlation is reported. Fixed predictions and empirical support exclude unobserved-regime and training-fit uncertainty. All variants and failures retained. No tensor completion,full H1 or manuscript change.\n'
 plans=[]
 for kind,add in [('READING',read),('METHOD',method)]:
  p=local(Path('literature')/(kind+'_NOTES_v1.md'));old=p.read_bytes();b=add.encode()
  if TAG.encode() in old:
   if b.replace(b'\r\n',b'\n') not in old.replace(b'\r\n',b'\n'):raise ValueError('Note collision')
  else:plans.append((p,old,b))
 for p,old,b in plans:
  if p.read_bytes()!=old:raise ValueError('Concurrent notes edit')
 for p,old,b in plans:
  with p.open('ab') as f:f.write(b)

if __name__=='__main__':main()
