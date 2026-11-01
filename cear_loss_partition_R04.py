"""R04: preserve R03 predictions; audit the conditional loss partition."""
from pathlib import Path
import hashlib,json,os,subprocess,sys,tempfile
import numpy as np,pandas as pd
PAIRS=[('local_weather_k12','background'),('local_sensor_k12','background'),('local_centroid_k12','background'),('local_sensor_k12','local_weather_k12'),('local_centroid_k12','local_weather_k12'),('local_sensor_k12','sensor'),('local_centroid_k12','centroid')]
TAG='R04_PARTITION'
def sha(b):return hashlib.sha256(b).hexdigest()
def staged(p):
 p=Path(p)
 if not p.is_file() or p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged: '+str(p))
 return p

def audit(P,draws=6000):
 P=P.copy();P.day=pd.to_datetime(P.day,errors='raise');P=P.sort_values('day').reset_index(drop=True)
 names=sorted(set(x for pair in PAIRS for x in pair));needed=names+['y']
 if P.empty or P.day.isna().any() or P.day.duplicated().any() or P.fold.isna().any() or not np.isfinite(P[needed].to_numpy()).all():raise ValueError('Invalid predictions')
 D=np.column_stack([(P[r]-P.y)**2-(P[m]-P.y)**2 for m,r in PAIRS]);time=(P.day-pd.Timestamp('1970-01-05')).dt.days.to_numpy();rows=[];partitions=[]
 for L in [14,28]:
  for mode in ['calendar','fold_split']:
   keys=[str(x) if mode=='calendar' else str(f)+':'+str(x) for x,f in zip(time//L,P.fold)]
   unique,ids=np.unique(keys,return_inverse=True);nb=len(unique);n=np.bincount(ids);sums=np.column_stack([np.bincount(ids,weights=D[:,j]) for j in range(D.shape[1])]);W=np.random.default_rng(4900+L).exponential(size=(draws,nb));z=(W@sums)/(W@n)[:,None]
   for k,key in enumerate(unique):
    subset=P.loc[ids==k,'day'];partitions.append(dict(block_days=L,partition=mode,key=key,n=int(n[k]),first=str(subset.min().date()),last=str(subset.max().date())))
   for j,(model,reference) in enumerate(PAIRS):
    lo,md,hi=np.quantile(z[:,j],[.025,.5,.975]);rows.append(dict(model=model,reference=reference,partition=mode,block_days=L,blocks=nb,days=len(P),RMSE=float(np.sqrt(np.mean((P[model]-P.y)**2))),observed_reference_minus_model_MSE=float(D[:,j].mean()),conditional_BB_lo=float(lo),conditional_BB_median=float(md),conditional_BB_hi=float(hi),conditional_BB_Pr_positive=float((z[:,j]>0).mean()),status='NO_VERDICT_TOO_FEW_BLOCKS' if nb<30 else 'NO_VERDICT_DEPENDENCE_AND_DEVELOPMENT_REUSE'))
 return pd.DataFrame(rows),pd.DataFrame(partitions)

def selftest():
 P=pd.DataFrame({'day':pd.date_range('2025-01-01',periods=84),'fold':np.repeat([0,1,2],28),'y':np.sin(np.arange(84))})
 for j,n in enumerate(sorted(set(x for pair in PAIRS for x in pair))):P[n]=np.cos(np.arange(84))+j*.1
 A,_=audit(P,200);Q=P.copy();Q.fold=0;B,_=audit(Q,200)
 pd.testing.assert_frame_equal(A[A.partition.eq('calendar')].reset_index(drop=True),B[B.partition.eq('calendar')].reset_index(drop=True))
 for n in [c for c in P if c not in ['day','fold','y']]:P[n]=P.y
 C,_=audit(P,200);assert C.observed_reference_minus_model_MSE.eq(0).all() and C.conditional_BB_hi.eq(0).all()
 for (_,g) in A.groupby(['model','reference','block_days']):assert g.observed_reference_minus_model_MSE.nunique()==1
 return dict(calendar_invariant_to_fold_labels=True,identical_predictions_zero=True,point_loss_partition_invariant=True)

def reading(out):
 inv=pd.read_csv(staged('met/redo_R02/source_inventory.csv'));match=inv[inv.path.str.contains('2020 Bayesian framework for persistent homology',regex=False)]
 if len(match)!=1:raise ValueError('Resolve one Maroulas PDF from inventory')
 p=staged(match.iloc[0].path.replace('\\','/'));raw=p.read_bytes()
 if sha(raw)!=match.iloc[0].sha256:raise ValueError('PDF changed')
 try:
  from pypdf import PdfReader
  pages=[p.extract_text() or '' for p in PdfReader(p).pages];engine='pypdf'
 except ImportError:
  import pymupdf
  with pymupdf.open(p) as d:pages=[p.get_text('text') for p in d]
 r=out/'reading';r.mkdir(exist_ok=True);env=dict(os.environ,PYTHONHASHSEED='0');commands=[]
 for name,expected in [('hh_reading_graph.py','3abbb86e5686f40af465ea46779cd5137f4479bd'),('hh_reading_radius.py','d790e30c1a22968a7d16c5792cfdd4dc1df0ba00')]:
  b=staged(name).read_bytes().replace(b'\r\n',b'\n');blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
  if blob!=expected:raise ValueError('Canonical script changed')
  cmd=[sys.executable,name,'--selftest'];v=subprocess.run(cmd,capture_output=True,text=True,env=env);(r/(name+'.selftest.log')).write_text(v.stdout+v.stderr,encoding='utf-8')
  if v.returncode:raise ValueError('Reading selftest failed')
 with tempfile.TemporaryDirectory() as tmp:
  t=Path(tmp)/'maroulas2020_R04.txt';t.write_text('\n'.join(f'=== p.{i+1} ===\n'+x for i,x in enumerate(pages)),encoding='utf-8');text_hash=sha(t.read_bytes())
  for kind in ['graph','radius']:
   cmd=[sys.executable,'hh_reading_'+kind+'.py',str(t),'--root',str(r),'--tag','R04','--seed','posterior;intensity;likelihood;Poisson']
   cmd+=['--klocal','40','--twin','1.01','--maxdf','0.85','--top-edges','100000'] if kind=='graph' else ['--cover','1','--maxpar','12']
   v=subprocess.run(cmd,capture_output=True,text=True,env=env);(r/(kind+'.log')).write_text(v.stdout+v.stderr,encoding='utf-8');commands.append(cmd)
   if v.returncode:raise ValueError('Reading execution failed')
 (r/'expanded_pages_9_11.md').write_text('\n\n'.join(f'## PDF p.{i}\n\n'+pages[i-1] for i in [9,10,11]),encoding='utf-8')
 rec=dict(pdf=str(p),pdf_sha256=sha(raw),text_sha256=text_hash,commands=commands,expanded_pages=[9,10,11]);(out/'reading_receipt.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
 return rec

def main():
 if '--selftest' in sys.argv:print(selftest());return
 root=Path('met/geometry_prediction_R03');inv=pd.read_csv(staged(root/'artifact_inventory.csv'));entries=inv[inv.path.str.endswith('_predictions.csv')]
 if len(entries)!=24 or entries.path.nunique()!=24:raise ValueError('Expected 24 unique inventoried R03 prediction tables')
 out=Path('met/loss_partition_R04');out.mkdir(parents=True,exist_ok=True);(out/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}')
 inputs=[];tables=[]
 for r in entries.itertuples():
  p=staged(r.path.replace('\\','/'));b=p.read_bytes();lf=b.replace(b'\r\n',b'\n')
  matches=[(label,sha(raw)) for label,raw in [('raw',b),('LF',lf),('CRLF',lf.replace(b'\n',b'\r\n'))] if sha(raw)==r.sha256]
  if not matches:raise ValueError('R03 input changed beyond line endings: '+str(p))
  inputs.append(dict(path=str(p),sha256=sha(b),manifest_match=matches[0][0]));tables.append((p,pd.read_csv(p)))
 pd.DataFrame(inputs).to_csv(out/'input_inventory.csv',index=False);read=reading(out);allmetrics=[];allparts=[]
 for p,P in tables:
  M,B=audit(P);M['source']=p.name;B['source']=p.name;allmetrics.append(M);allparts.append(B)
 M=pd.concat(allmetrics,ignore_index=True);B=pd.concat(allparts,ignore_index=True);M.to_csv(out/'conditional_loss_comparison.csv',index=False);B.to_csv(out/'observed_blocks.csv',index=False)
 overlap=[]
 for i,(p,A) in enumerate(tables):
  for q,C in tables[i+1:]:
   left=p.stem.split('_');right=q.stem.split('_')
   if left[1:3]!=right[1:3]:continue
   J=A[['day','y']].merge(C[['day','y']],on='day',suffixes=('_a','_b'),validate='one_to_one');n=len(J)
   overlap.append(dict(first=p.name,second=q.name,common_days=n,first_days=len(A),second_days=len(C),response_equal_fraction=float(np.isclose(J.y_a,J.y_b,rtol=1e-10,atol=1e-10).mean()) if n else None))
 pd.DataFrame(overlap).to_csv(out/'response_support_overlap.csv',index=False)
 note=staged('literature/R04_partition_notes.md').read_text(encoding='utf-8');additions={'METHOD':note,'READING':note+'\n\n'+(out/'reading/graph/maroulas2020_R04__R04_radius_v1.md').read_text(encoding='utf-8')};plans=[]
 for kind,content in additions.items():
  p=staged('literature/'+kind+'_NOTES_v1.md');old=p.read_bytes();addition=('\n\n'+content).encode()
  if TAG.encode() in old:
   if addition.replace(b'\r\n',b'\n') not in old.replace(b'\r\n',b'\n'):raise ValueError('R04 note collision')
  else:plans.append((p,old,addition))
 for item in inputs:
  if sha(staged(item['path']).read_bytes())!=item['sha256']:raise ValueError('Input changed during audit')
 for p,old,addition in plans:
  if p.read_bytes()!=old:raise ValueError('Concurrent note edit')
 for p,old,addition in plans:
  with p.open('ab') as f:f.write(addition)
 result=dict(status='R04_LOSS_PARTITION_EXECUTED',cells=24,tests=selftest(),reading=read,posterior_scope='conditional empirical block-loss functional only',new_fits=False,causal=False,untouched_validation=False,code_sha256=sha(Path(__file__).read_bytes()))
 (out/'execution.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
 pd.DataFrame([dict(path=str(p),sha256=sha(p.read_bytes()),bytes=p.stat().st_size) for p in out.rglob('*') if p.is_file() and p.name not in ['artifact_inventory.csv','run.log']]).to_csv(out/'artifact_inventory.csv',index=False)
 print(M[M.block_days.eq(28)&M.model.eq('local_weather_k12')].to_string(index=False));print(json.dumps(result,indent=2))
if __name__=='__main__':main()
