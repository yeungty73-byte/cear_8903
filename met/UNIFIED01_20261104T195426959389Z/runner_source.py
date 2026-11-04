from pathlib import Path
import argparse,csv,datetime,hashlib,json,re,subprocess,sys,tempfile
import numpy as np
import pandas as pd

SPECS=[
 dict(id='canonical_panel',path='hh_hourly_v2.csv',time='hour_utc',clock='utc',shift=0,required=['hour_utc'],values=['pm25_'+s for s in ['hudson','ogeecheeton','tybee','woodville']]+['no2_'+s for s in ['hudson','ogeecheeton','tybee','woodville']],role='Derived observation panel; sensor and satellite channels have different supports',lineage='PurpleAir plus selected TEMPO records; not independent of their raw parents'),
 dict(id='google_air_quality',path='met/gaq_hourly.csv',time='hour_utc',clock='utc',shift=0,required=['site','hour_utc'],values=['pm25','no2','so2','co','o3','pm10'],role='Derived comparison product; independence is unverified',lineage='Upstream product dependencies unresolved'),
 dict(id='ksav_hourly',path='met/ksav_hourly.csv',time='hour',clock='utc',shift=-1,required=['hour'],values=['ws_ms','drct','relh','tmpf'],role='Meteorological driver observations',lineage='Raw end-of-hour labels; declared -1-hour alignment from existing wind audit; do not shift panel meteorology again'),
 dict(id='ais_hourly_2023',path='met/ais_hourly_2023_v1.csv',time='hour',clock='explicit_offset_required',shift=0,required=['hour','cls'],values=['points','vessels','moving_points'],role='Vessel activity summaries, not emission mass',lineage='AIS message/count summaries; time basis must be explicit or verified separately'),
 dict(id='aqs_sample_region',path='met/aqs_sample_region_v2.csv',time='datetime_gmt',clock='utc',shift=0,required=['datetime_gmt','value','param','unit'],values=['value'],role='Reference observations; retain parameter, duration, POC, method and qualifier',lineage='Do not add derived daily versions as independent measurements')]

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def put(p,s):
 p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists() and p.read_text(encoding='utf-8')!=s:raise RuntimeError('Refusing overwrite: '+str(p))
 p.write_text(s,encoding='utf-8')
def times(values,kind):
 if kind=='calendar_date':return pd.to_datetime(values,format='%Y-%m-%d',errors='raise')
 s=values.astype('string')
 if kind=='explicit_offset_required':s=s.where(s.str.contains(r'(?:Z|[+-]\d\d:\d\d)$',case=False,regex=True,na=False))
 return pd.to_datetime(s,utc=True,format='mixed',errors='coerce')
def profile(root,spec):
 p=root/spec['path'];report=dict(spec)
 if not p.is_file():return dict(report,status='NOT_STAGED')
 if p.is_symlink() or not p.resolve().is_relative_to(root.resolve()) or getattr(p.stat(),'st_file_attributes',0)&0x441000:return dict(report,status='NOT_LOCAL_NO_DOWNLOAD')
 before=sha(p);header=pd.read_csv(p,nrows=0).columns.tolist();report['header']=header
 missing=sorted(set(spec['required'])-set(header))
 if missing:return dict(report,status='SCHEMA_MISMATCH',missing_columns=missing,sha256=before)
 counts={c:0 for c in spec['values'] if c in header};starts={};ends={};units={};rows=0;bad=0;first=None;last=None
 for chunk in pd.read_csv(p,chunksize=100000,dtype=str,low_memory=False):
  rows+=len(chunk);t=times(chunk[spec['time']],spec['clock'])+pd.Timedelta(hours=spec['shift']);bad+=int(t.isna().sum())
  if t.notna().any():
   lo,hi=t.min(),t.max();first=lo if first is None else min(first,lo);last=hi if last is None else max(last,hi)
  for c in counts:
   x=pd.to_numeric(chunk[c],errors='coerce');valid=np.isfinite(x)&t.notna();counts[c]+=int(valid.sum())
   if valid.any():
    lo,hi=t[valid].min(),t[valid].max();starts[c]=min(starts.get(c,lo),lo);ends[c]=max(ends.get(c,hi),hi)
  for c in chunk.columns:
   if c=='unit' or c.endswith('_units'):
    units.setdefault(c,set()).update(str(x) for x in chunk[c].dropna().unique())
 if sha(p)!=before:raise RuntimeError('Input changed during scan: '+str(p))
 return dict(report,status='PROFILED_NOT_MODEL_READY',sha256=before,rows=rows,time_invalid_or_unverified=bad,first_time=str(first),last_time=str(last),numeric_observation_counts=counts,channel_time_bounds={c:[str(starts[c]),str(ends[c])] for c in starts},reported_units={c:sorted(v) for c,v in units.items()},limitations=['No values changed','No pooled concentration means across parameters or units','Coverage bounds are not continuous coverage','No duplicate or quality-screen adjudication completed'])

def selftest():
 x=pd.Series(['2026-01-15','2026-07-15']);a=times(x,'calendar_date');assert list(a.dt.strftime('%Y-%m-%d'))==list(x)
 y=times(pd.Series(['2026-01-15 00:00:00','2026-01-15T00:00:00Z']),'explicit_offset_required');assert y.isna().tolist()==[True,False]
 D=np.array([[0,1,2,1],[1,0,1,2],[2,1,0,1],[1,2,1,0]],float);bad=np.exp(-.1*D**2);A=(D==1).astype(float);L=np.diag(A.sum(1))-A;w,V=np.linalg.eigh(L);good=(V*np.exp(-.1*w))@V.T
 assert np.linalg.eigvalsh(bad).min()<0 and np.linalg.eigvalsh(good).min()>0
 root=Path(tempfile.mkdtemp());(root/'met').mkdir();pd.DataFrame(dict(site=['x','x'],hour_utc=['2026-01-01T00:00:00Z','2026-01-01T01:00:00Z'],pm25=['0',None],pm25_units=['UG/M3','UG/M3'])).to_csv(root/'met/gaq_hourly.csv',index=False)
 before=(root/'met/gaq_hourly.csv').read_bytes();r=profile(root,SPECS[1]);assert r['rows']==2 and r['numeric_observation_counts']['pm25']==1 and (root/'met/gaq_hourly.csv').read_bytes()==before
 return dict(status='PASS',checks=['calendar date preserved','ambiguous AIS time not silently assigned UTC','zeros retained and missing values excluded from observed counts','input bytes unchanged','invalid graph-distance kernel rejected by fixture','valid graph heat kernel fixture'],empirical_model_fit=False)

def git(root,*args):
 p=subprocess.run(['git','-C',str(root),*args],capture_output=True,text=True,encoding='utf-8',errors='replace')
 if p.returncode:raise RuntimeError(p.stdout+p.stderr)
 return p.stdout

def run(root,publish):
 root=Path(root).resolve()
 if publish:
  if Path(git(root,'rev-parse','--show-toplevel').strip()).resolve()!=root:raise RuntimeError('Run from repository root')
  if git(root,'branch','--show-current').strip()!='main':raise RuntimeError('Expected main')
  git(root,'diff','--cached','--quiet')
 inv=root/'inventory/inventory_3roots.csv'
 if not inv.is_file():inv=root/'inventory_3roots.csv'
 I=pd.read_csv(inv,low_memory=False);tag='UNIFIED01_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ');out=root/'met'/tag;out.mkdir(parents=True,exist_ok=False)
 (out/'runner_source.py').write_bytes(Path(__file__).read_bytes())
 relative=I.relpath.astype(str).str.replace(chr(92),'/',regex=False)
 candidates=I[(I.root=='repo')&relative.str.contains(r'ais|gaq|aqs|ksav|tempo|tropomi|tada|drakewell|511|terrain|elevation|holc|census|routes',case=False,regex=True)&~relative.str.startswith(('ISYE6420_bayesian/','CS6999/','.git/'))].copy()
 candidates['integration_status']='INVENTORY_CANDIDATE_ONLY_NOT_AN_APPROVED_INDEPENDENT_OBSERVATION'
 put(out/'source_candidates.csv',candidates.to_csv(index=False))
 reports=[]
 for spec in SPECS:
  r=profile(root,spec);reports.append(r);print(r['id'],r['status'],r.get('rows'),r.get('first_time'),r.get('last_time'),flush=True)
 put(out/'core_contracts.json',json.dumps(reports,indent=2));put(out/'selftest.json',json.dumps(selftest(),indent=2));put(out/'versions.json',json.dumps(dict(python=sys.version,pandas=pd.__version__,numpy=np.__version__),indent=2))
 source=root/'text_lit/repo/literature/2022 Fully nonseparable Gneiting covariance functions for multivariate space–time data.txt'
 source_hash=sha(source) if source.is_file() else None
 put(out/'reading_source.json',json.dumps(dict(path=str(source.relative_to(root)),sha256=source_hash),indent=2))
 logs=[]
 for cmd in [[sys.executable,str(root/'met/T39C/hh_reading_graph_seedguard.py'),str(source),'--root',str(out),'--tag','UNIFIED01','--seed','covariance;temporal;variables','--maxdf','1','--top-edges','10000'],[sys.executable,str(root/'hh_reading_radius.py'),str(source),'--root',str(out),'--tag','UNIFIED01','--seed','covariance;temporal;variables','--cover','1']]:
  p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',errors='replace');logs.append(dict(command=cmd,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr))
  if p.returncode:break
 if source_hash is not None and sha(source)!=source_hash:raise RuntimeError('Reading source changed during execution')
 put(out/'reading_execution.json',json.dumps(logs,indent=2));reading_ok=len(logs)==2 and all(x['returncode']==0 for x in logs)
 reading='# Unified source-contract reading\nPrivate research history.\nAllard, Clarotto and Emery (2022), Fully nonseparable Gneiting covariance functions for multivariate space-time data, DOI 10.1016/j.spasta.2022.100706. Source graph and radius complete: '+str(reading_ok)+'.\nMatrix-valued covariance validity concerns the full space-time-variable covariance, not independently fitted marginals. A topology-derived distance must not be substituted into a Euclidean kernel without a validity argument. The four-cycle counterexample and heat-kernel comparator are synthetic checks, not a fitted CEAR model.\n'
 method='# Unified observation contracts\nPrivate research history.\nOne source-contract scan uses explicit roles, lineage and clock semantics. The five profiled core files are not all project data; inventory candidates record other families without pretending their schemas or observations were validated. Derived products are not automatically independent likelihood terms.\nThe legacy reference-extension date_local conversion changes a calendar date; that behavior was reproduced on a fixture, but current-panel impact remains unestablished. KSAV raw end-of-hour alignment is recorded explicitly, and panel meteorology must not receive that shift again. Naive AIS timestamps remain unverified without generator or metadata confirmation.\nThis step profiles existing staged inputs only. No legacy join rerun, calibration change, tensor refit, source attribution, canonical TeX edit or PDF promotion. Required next output is a source-resolved observation model and common protected validation, not separate datasource TDA claims.\n'
 rn=root/'literature'/('READING_NOTES_v1_add_'+tag+'.md');mn=root/'literature'/('METHOD_NOTES_v1_add_'+tag+'.md');put(rn,reading);put(mn,method)
 put(out/'execution.json',json.dumps(dict(status='SOURCE_CONTRACT_PREFLIGHT',model_fitted=False,canonical_data_changed=False,canonical_tex_changed=False,all_sources_integrated=False,core_files_profiled=sum(r['status']=='PROFILED_NOT_MODEL_READY' for r in reports),reading_completed=reading_ok,inventory_sha256=sha(inv)),indent=2))
 files=[p for p in out.rglob('*') if p.is_file() and '__pycache__' not in p.parts]+[rn,mn]
 idx=root/'inventory'/('inventory_delta_'+tag+'.csv');put(idx,pd.DataFrame([dict(path=p.relative_to(root).as_posix(),bytes=p.stat().st_size,sha256=sha(p)) for p in files]).to_csv(index=False))
 print('OUTPUT='+out.relative_to(root).as_posix(),flush=True)
 if publish:
  for report in reports:
   if 'sha256' in report and sha(root/report['path'])!=report['sha256']:raise RuntimeError('Input changed after profiling')
  git(root,'diff','--cached','--quiet');allowed=[out.relative_to(root).as_posix(),rn.relative_to(root).as_posix(),mn.relative_to(root).as_posix(),idx.relative_to(root).as_posix()]
  git(root,'add','-f','--',*allowed)
  staged=git(root,'diff','--cached','--name-only','-z').split(chr(0))
  if any(p and not(p in allowed[1:] or p.startswith(allowed[0]+'/')) for p in staged):raise RuntimeError('Unrelated staged path')
  git(root,'commit','-m','Unified source contracts, clock semantics and joint-kernel validity prerequisites')
  head=git(root,'rev-parse','HEAD').strip();git(root,'push','origin',head+':refs/heads/main')
  if git(root,'ls-remote','origin','refs/heads/main').split()[0]!=head:raise RuntimeError('Remote advanced; inspect publication state')
  print('VERIFIED_REMOTE_HEAD='+head,flush=True)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--selftest',action='store_true');p.add_argument('--publish',action='store_true');a=p.parse_args()
 if a.selftest:print(json.dumps(selftest(),indent=2))
 else:run(a.root,a.publish)
