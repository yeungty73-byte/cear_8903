from pathlib import Path
import argparse,datetime,hashlib,importlib.util,itertools,json,subprocess,sys,tempfile
import numpy as np
import pandas as pd
PREFLIGHT='met/UNIFIED01_20261104T195426959389Z'

def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def put(p,s):
 p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists() and p.read_text(encoding='utf-8')!=s:raise RuntimeError('Refusing overwrite: '+str(p))
 p.write_text(s,encoding='utf-8')
def load(p):
 s=importlib.util.spec_from_file_location('preflight_contracts',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def add(reg,metadata,t,v):
 key=json.dumps(metadata,sort_keys=True,separators=(',',':'))
 r=reg.setdefault(key,dict(metadata=metadata,rows=0,observed_rows=0,times=set()))
 r['rows']+=len(v);x=pd.to_numeric(v,errors='coerce');ok=np.isfinite(x)&t.notna();r['observed_rows']+=int(ok.sum())
 r['times'].update(t[ok].dt.as_unit('ns').astype('int64').tolist())

def scan(root,contract,helpers,reg):
 p=root/contract['path']
 if contract['status']!='PROFILED_NOT_MODEL_READY':return dict(source=contract['id'],status='PREFLIGHT_NOT_PROFILED')
 if p.is_symlink() or not p.resolve().is_relative_to(root) or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Input is not staged locally')
 if sha(p)!=contract['sha256']:raise ValueError('Input changed since UNIFIED01: '+str(p))
 family=contract['id'];observed={c:0 for c in contract['numeric_observation_counts']}
 for chunk in pd.read_csv(p,chunksize=50000,dtype=str,low_memory=False):
  t=helpers.times(chunk[contract['time']],contract['clock'])+pd.Timedelta(hours=contract['shift'])
  if family=='aqs_sample_region':
   keys=['state','county','site','poc','param','duration','unit','method_code']
   if not all(c in chunk for c in keys):raise ValueError('AQS identity fields missing')
   grouped=chunk.fillna({c:'<missing>' for c in keys}).groupby(keys,sort=False,dropna=False)
   for key,g in grouped:
    metadata=dict(zip(keys,map(str,key)));metadata.update(source_family=family,quantity=metadata['param'],quality_status='NOT_ADJUDICATED',support_kind='NATIVE_DURATION_UNCONVERTED')
    add(reg,metadata,t.loc[g.index],g.value)
  elif family=='google_air_quality':
   for c in observed:
    unit=c+'_units'
    if unit not in chunk:raise ValueError('Google field lacks units: '+c)
    for key,g in chunk.fillna({'site':'<missing>',unit:'<missing>'}).groupby(['site',unit],sort=False,dropna=False):
     add(reg,dict(source_family=family,quantity=c,site=str(key[0]),unit=str(key[1]),role='DEPENDENT_PRODUCT_COMPARATOR',support_kind='PRODUCT_TIME_LABEL'),t.loc[g.index],g[c])
  elif family=='ais_hourly_2023':
   for cls,g in chunk.fillna({'cls':'<missing>'}).groupby('cls',sort=False):
    for c in observed:add(reg,dict(source_family=family,quantity=c,vessel_class=str(cls),unit='COUNT',role='ACTIVITY_NOT_EMISSION_MASS',support_kind='HOURLY_AGGREGATE_LABEL'),t.loc[g.index],g[c])
  else:
   for c in observed:
    if family=='canonical_panel':
     quantity,site=c.rsplit('_',1);support='DERIVED_SENSOR_OR_SELECTED_SATELLITE_HOUR'
    elif family=='ksav_hourly':quantity,site,support=c,'KSAV','SHIFTED_HOURLY_LABEL'
    else:raise ValueError('Unsupported source contract: '+family)
    add(reg,dict(source_family=family,quantity=quantity,site=site,unit='NOT_STORED_IN_THIS_FILE',quality_status='PRODUCER_SCREEN_NOT_INDEPENDENTLY_REVALIDATED',support_kind=support),t,chunk[c])
  for c in observed:observed[c]+=int((np.isfinite(pd.to_numeric(chunk[c],errors='coerce'))&t.notna()).sum())
 if observed!=contract['numeric_observation_counts']:raise ValueError('Observed-cell counts differ from UNIFIED01')
 if sha(p)!=contract['sha256']:raise ValueError('Input changed during scan')
 return dict(source=family,status='COUNTS_REPRODUCED',counts=observed)


def numeric_traffic_totals(d, cols, total, audit, label):
    if not cols:raise ValueError('No component columns')
    if not d.index.equals(total.index):raise ValueError('Component/total row alignment differs')
    try:
        X=np.empty((len(d),len(cols)),dtype=np.float64)
        for j,c in enumerate(cols):X[:,j]=pd.to_numeric(d[c],errors='coerce').to_numpy(dtype=np.float64,na_value=np.nan)
        y=pd.to_numeric(total,errors='coerce').to_numpy(dtype=np.float64,na_value=np.nan)
        valid=np.isfinite(X).all(axis=1)&np.isfinite(y)
        delta=X[valid].sum(axis=1,dtype=np.float64)-y[valid]
        audit[label+'_comparable_rows']=int(valid.sum())
        audit[label+'_mismatch_rows']=int((np.abs(delta)>1e-9).sum())
        audit[label+'_incomplete_or_nonfinite_rows']=int((~valid).sum())
        audit[label+'_negative_value_rows']=int(((X<0).any(axis=1)|(y<0)).sum())
        if len(d)==0:audit['status']='NO_ISO_DATED_ROWS'
    except Exception as e:
        raise RuntimeError('Numeric traffic audit failed: '+str(audit.get('path','<fixture>'))+'; '+label+'; dated_rows='+str(len(d))) from e

def numeric_boundary_selftest():
    cases=[]
    for dtype in [object,str,'string','string[pyarrow]']:
        try:d=pd.DataFrame({c:pd.Series(v,dtype=dtype) for c,v in {'a':['0','2',None,'bad','inf'],'b':['0','3','1','1','1'],'total':['0','6','2','3','inf']}.items()})
        except ImportError:
            cases.append(dict(dtype=str(dtype),status='SKIPPED_BACKEND_UNAVAILABLE'));continue
        a={};numeric_traffic_totals(d,['a','b'],pd.to_numeric(d.total,errors='coerce'),a,'test')
        assert a['test_comparable_rows']==2 and a['test_mismatch_rows']==1 and a['test_incomplete_or_nonfinite_rows']==3,a
        empty=d.iloc[:0];a={};numeric_traffic_totals(empty,['a','b'],pd.to_numeric(empty.total,errors='coerce'),a,'test')
        assert a['test_comparable_rows']==0 and a['test_mismatch_rows']==0 and a['status']=='NO_ISO_DATED_ROWS',a
        metadata=d.iloc[:1].assign(Statistic='Total Count');dates=pd.to_datetime(metadata.Statistic,format='%Y-%m-%d',errors='coerce');filtered=metadata.loc[dates.notna()]
        a={};numeric_traffic_totals(filtered,['a','b'],pd.to_numeric(filtered.total,errors='coerce'),a,'test');assert a['status']=='NO_ISO_DATED_ROWS'
        cases.append(dict(dtype=str(dtype),status='PASS_NONEMPTY_EMPTY_METADATA_ONLY'))
    try:
        d=pd.DataFrame({'a':[1,2]});numeric_traffic_totals(d,['a'],pd.Series([1,2],index=[1,0]),{},'test');raise AssertionError('Misalignment accepted')
    except ValueError:pass
    return dict(status='PASS',pandas=pd.__version__,numpy=np.__version__,cases=cases,misaligned_rows_rejected=True,scope='Numeric boundary tests; not a model fit')

def traffic_registry(root,I):
    header=I.header.fillna('').astype(str)
    select=I[(I.root=='repo') & header.str.contains('Site ID,Site Name,Direction,Statistic',regex=False)]
    buckets={};audits=[];seen={}
    for rel in sorted(set(select.relpath.astype(str))):
        rel=rel.replace(chr(92),'/')
        if rel.startswith(('ISYE6420_bayesian/','CS6999/')):continue
        p=root/rel
        if not p.is_file():audits.append(dict(path=rel,status='NOT_STAGED'));continue
        if p.is_symlink() or not p.resolve().is_relative_to(root) or getattr(p.stat(),'st_file_attributes',0)&0x441000:audits.append(dict(path=rel,status='NOT_LOCAL'));continue
        h=sha(p)
        if h in seen:audits.append(dict(path=rel,status='BYTE_IDENTICAL_ALIAS',alias_of=seen[h],sha256=h));continue
        f=pd.read_csv(p,dtype=str)
        required=['Site ID','Direction','Statistic','24hr Total']
        if not all(c in f for c in required):audits.append(dict(path=rel,status='SCHEMA_MISMATCH',sha256=h));continue
        day=pd.to_datetime(f.Statistic,format='%Y-%m-%d',errors='coerce');d=f.loc[day.notna()].copy();d['_day']=day[day.notna()].dt.strftime('%Y-%m-%d')
        audit=dict(path=rel,status='DAILY_COLUMNS_REGISTERED_NOT_QC_APPROVED',sha256=h,date_rows=len(d),non_date_rows=len(f)-len(d),non_date_statistic_examples=sorted(set(f.loc[day.isna(),'Statistic'].dropna().astype(str)))[:20])
        if d.empty:audit['status']='NO_ISO_DATED_ROWS'
        hourcols=[f'{i:02}:00' for i in range(24)];classes=[f'F{i}' for i in range(1,16)]
        total=pd.to_numeric(d['24hr Total'],errors='coerce')
        for label,cols in [('hourly_total',hourcols),('class_total',classes)]:
            if all(c in d for c in cols):
                numeric_traffic_totals(d,cols,total,audit,label)
        values=['24hr Total']+[c for c in classes if c in d]
        for (site,direction),g in d.groupby(['Site ID','Direction'],dropna=False,sort=False):
            for v in values:
                key=(str(site),str(direction),v);b=buckets.setdefault(key,dict(rows=0,numeric=0,days=set(),paths=set()))
                x=pd.to_numeric(g[v],errors='coerce');valid=np.isfinite(x);b['rows']+=len(g);b['numeric']+=int(valid.sum());b['days'].update(g.loc[valid,'_day']);b['paths'].add(rel)
        if sha(p)!=h:raise ValueError('Traffic input changed during scan')
        seen[h]=rel;audits.append(audit)
    rows=[];supports={}
    for key,b in buckets.items():
        sid=hashlib.sha256(json.dumps(['tada_daily',*key]).encode()).hexdigest()[:20];days=sorted(b['days']);supports[sid]=days
        rows.append(dict(series_id=sid,source_family='tada_daily',quantity=key[2],site=key[0],direction=key[1],unit='REPORTED_VEHICLES_PER_DAY',support_kind='LOCAL_CALENDAR_DAY',time_basis='NOT_CONVERTED_TO_UTC',rows=b['rows'],numeric_rows=b['numeric'],distinct_calendar_dates=len(days),repeated_numeric_date_rows=b['numeric']-len(days),first_calendar_date=days[0] if days else None,last_calendar_date=days[-1] if days else None,quality_status='COVERAGE_CLASSIFIER_AND_DIRECTION_AGGREGATION_UNADJUDICATED',role='CLASS_COMPONENTS_AND_TOTAL_NOT_INDEPENDENT',source_paths=json.dumps(sorted(b['paths']))))
    return rows,audits,supports

def selftest():
 reg={};t=pd.Series(pd.to_datetime(['2026-01-01T00:00:00Z','2026-01-01T00:00:00Z','2026-01-01T01:00:00Z'],utc=True))
 add(reg,dict(source_family='aqs',quantity='88101',unit='ug/m3',poc='1'),t,pd.Series([0.,1.,np.nan]))
 add(reg,dict(source_family='aqs',quantity='88101',unit='ug/m3',poc='3'),t.iloc[:1],pd.Series([2.]))
 assert len(reg)==2
 first=list(reg.values())[0];assert first['observed_rows']==2 and len(first['times'])==1
 m=np.zeros(2);C=np.eye(2);W=.2*np.eye(2);prior=C+W
 F=np.array([[1.,1.]]);R=np.array([[.3]]);gain=prior@F.T@np.linalg.inv(F@prior@F.T+R);post=prior-gain@F@prior
 null=np.array([1.,-1.]);assert np.isclose(null@post@null,null@prior@null)
 assert np.trace(prior)>np.trace(C)
 return dict(status='PASS',checks=['POC identities remain separate','duplicate timestamp labels exposed','zero retained and NaN not observed','unobserved flow contrast not identified by shared total','prediction uncertainty grows without an observation'],scope='Synthetic algebra and registry tests; not a CEAR fit')

def run(root,preflight,publish):
 root=Path(root).resolve();helpers=load(root/preflight/'runner_source.py')
 if publish:
  if Path(helpers.git(root,'rev-parse','--show-toplevel').strip()).resolve()!=root:raise ValueError('Expected repository root')
  if helpers.git(root,'branch','--show-current').strip()!='main':raise ValueError('Expected main')
  helpers.git(root,'diff','--cached','--quiet')
 contracts=json.loads((root/preflight/'core_contracts.json').read_text());tag='UNIFIED02_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ');out=root/'met'/tag;out.mkdir(parents=True,exist_ok=False)
 (out/'runner_source.py').write_bytes(Path(__file__).read_bytes())
 inv=root/'inventory/inventory_3roots.csv'
 if not inv.exists():inv=root/'inventory_3roots.csv'
 I=pd.read_csv(inv,low_memory=False)
 reg={};receipts=[]
 for contract in contracts:
  r=scan(root,contract,helpers,reg);receipts.append(r);print(r['source'],r['status'],flush=True)
 rows=[];sets={};families={};supports={}
 for key,r in sorted(reg.items()):
  meta=r['metadata'];sid=hashlib.sha256(key.encode()).hexdigest()[:20];ts=r['times'];family=meta['source_family'];families.setdefault(family,set()).update(ts);sets[sid]=ts
  rows.append(dict(series_id=sid,**meta,numeric_support_status=('NUMERIC_TIMESTAMP_SUPPORT' if ts else 'NO_NUMERIC_TIMESTAMP_SUPPORT'),rows=r['rows'],numeric_rows=r['observed_rows'],distinct_timestamp_labels=len(ts),repeated_numeric_timestamp_labels=r['observed_rows']-len(ts),first_timestamp=str(pd.Timestamp(min(ts),tz='UTC')) if ts else None,last_timestamp=str(pd.Timestamp(max(ts),tz='UTC')) if ts else None))
  supports[sid]=np.array(sorted(ts),dtype=np.int64)
  print(family,sid,meta.get('quantity'),meta.get('site',meta.get('vessel_class','')),len(ts),flush=True)
 put(out/'core_registry_checkpoint.csv',pd.DataFrame(rows).to_csv(index=False))
 np.savez_compressed(out/'core_timestamp_checkpoint.npz',**supports)
 daily_rows,traffic_audit,daily_support=traffic_registry(root,I)
 put(out/'traffic_input_audit.csv',pd.DataFrame(traffic_audit).to_csv(index=False))
 put(out/'traffic_calendar_support.json',json.dumps(daily_support))
 registry=pd.DataFrame(rows+daily_rows);put(out/'series_registry.csv',registry.to_csv(index=False));np.savez_compressed(out/'timestamp_support.npz',**supports)
 put(out/'numeric_series_registry.csv',registry[registry.numeric_rows>0].to_csv(index=False))
 put(out/'zero_numeric_support_registry.csv',registry[registry.numeric_rows==0].to_csv(index=False))
 overlap=[]
 for a,b in itertools.combinations(sorted(families),2):
  shared=families[a]&families[b]
  overlap.append(dict(source_a=a,source_b=b,a_timestamp_labels=len(families[a]),b_timestamp_labels=len(families[b]),shared_timestamp_labels=len(shared),meaning='Timestamp equality only; not spatial, interval, quality or independence equivalence'))
 put(out/'family_timestamp_overlap.csv',pd.DataFrame(overlap).to_csv(index=False))
 anchor_pairs=[]
 anchor_rows=registry[(registry.source_family=='aqs_sample_region') & registry.quantity.isin(['88101','88502','42401','44201'])]
 for r in anchor_rows.to_dict('records'):
  for family in ['ais_hourly_2023','canonical_panel','google_air_quality']:
   anchor_pairs.append(dict(series_id=r['series_id'],quantity=r['quantity'],site=r.get('site'),poc=r.get('poc'),duration=r.get('duration'),unit=r.get('unit'),method_code=r.get('method_code'),comparison_family=family,shared_timestamp_labels=len(sets[r['series_id']]&families.get(family,set()))))
 put(out/'anchor_timestamp_overlap.csv',pd.DataFrame(anchor_pairs).to_csv(index=False))
 inv=root/'inventory/inventory_3roots.csv'
 if not inv.exists():inv=root/'inventory_3roots.csv'
 I=pd.read_csv(inv,low_memory=False);rel=I.relpath.astype(str).str.replace(chr(92),'/',regex=False)
 candidates=I[(I.root=='repo')&rel.str.contains('ais',case=False,regex=False)&I.ext.isin(['.csv','.csv.gz','.jsonl'])].copy();candidates['status']='CANDIDATE_ONLY_NOT_PROOF_OF_OBSERVATIONS_OR_COVERAGE';put(out/'other_ais_candidates.csv',candidates.to_csv(index=False))
 source=root/'text_lit/repo/literature/2018 Bayesian Inference on Dynamic Linear Models of Day-to-Day origin-destination flows in transportation networks.txt';source_digest=sha(source) if source.is_file() else None;logs=[]
 for cmd in [[sys.executable,str(root/'met/T39C/hh_reading_graph_seedguard.py'),str(source),'--root',str(out),'--tag','UNIFIED02','--seed','observational model;assignment matrix;covariance','--maxdf','1','--top-edges','10000'],[sys.executable,str(root/'hh_reading_radius.py'),str(source),'--root',str(out),'--tag','UNIFIED02','--seed','observational model;assignment matrix;covariance','--cover','1']]:
  p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',errors='replace');logs.append(dict(command=cmd,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr))
  if p.returncode:break
 if source_digest is not None and sha(source)!=source_digest:raise ValueError('Reading source changed during execution')
 put(out/'reading_execution.json',json.dumps(logs,indent=2))
 reading_ok=len(logs)==2 and all(x['returncode']==0 for x in logs)
 put(out/'execution.json',json.dumps(dict(status='TYPED_OBSERVATION_SUPPORT_REGISTRY',sources=receipts,series=len(rows)+len(daily_rows),traffic_daily_series=len(daily_rows),model_fitted=False,all_datasets_integrated=False,canonical_data_changed=False,reading_completed=reading_ok,preflight_contract_sha256=sha(root/preflight/'core_contracts.json'),source_text_sha256=sha(source) if source.is_file() else None,limitations=['No observations were averaged across units or instruments','Repeated timestamps are flagged, not adjudicated as duplicate measurements','AQS duration retained literally; interval support not yet resolved','Other AIS vintages remain inventory candidates','TADA daily columns retain calendar support without hourly allocation; 511GA and spatial operators remain pending']),indent=2))
 put(out/'selftest.json',json.dumps(selftest(),indent=2))
 reading='# Unified state and observation models\nPrivate research history.\nPitombeira-Neto, A. R., Loureiro, C. F. G., & Carvalho, L. E. (2018). Bayesian inference on dynamic linear models of day-to-day origin-destination flows in transportation networks. Urban Science, 2, 117. DOI 10.3390/urbansci2040117. Graph/radius complete: '+str(reading_ok)+'.\nThe model separates latent OD flows, route choices and observed link volumes, propagating their uncertainty through an assignment operator. Its derivation assumes specific covariance and route-cost inputs; it does not make an unidentified route share identifiable merely by being dynamic or Bayesian. Gaussian approximations and printed inference equations require verification before reuse.\n'
 method='# Unified temporal support and instrument registry\nPrivate research history.\nUNIFIED01 found no simultaneous overlap between the selected 2023 AIS file and the 2024-2026 panel, and no direct overlap between the selected AQS file and the Google record. This is a statement about selected files, not the whole AIS corpus. UNIFIED02 preserves native source identities and computes timestamp intersections from actual finite observations, not date envelopes.\nAQS series are separated by state, county, site, POC, parameter, duration, unit and method. No arithmetic averages combine heterogeneous parameters or methods. Timestamp equality does not establish equal spatial/temporal observation support or calibration. Raw source data remain unchanged. TADA daily class and total columns retain station and direction identities and unconverted calendar dates; summary rows are excluded, byte-identical file aliases are not counted twice, and total discrepancies are reported without correction.\nA coupled model may connect historical and contemporary periods through shared states or parameters only under explicit, tested transfer assumptions. No forward fill, zero fill, year relabeling or all-source inner join is performed. No new posterior, canonical manuscript edit or PDF promotion.\n'
 rn=root/'literature'/('READING_NOTES_v1_add_'+tag+'.md');mn=root/'literature'/('METHOD_NOTES_v1_add_'+tag+'.md');put(rn,reading);put(mn,method)
 put(out/'family_summary.csv',registry.groupby('source_family',dropna=False).agg(series=('series_id','size'),numeric_series=('numeric_rows',lambda x:int((x>0).sum())),numeric_records=('numeric_rows','sum')).reset_index().to_csv(index=False))
 put(out/'dependency_contract.json',json.dumps(dict(traffic='Daily total and class counts are constrained, not independent likelihood terms',panel='Derived PM and satellite selections must not duplicate raw parents',google='Derived-product dependence unresolved',meteorology='Raw KSAV and copied panel weather are not independent measurements'),indent=2))
 files=[p for p in out.rglob('*') if p.is_file() and '__pycache__' not in p.parts]+[rn,mn];index=root/'inventory'/('inventory_delta_'+tag+'.csv');put(index,pd.DataFrame([dict(path=p.relative_to(root).as_posix(),bytes=p.stat().st_size,sha256=sha(p)) for p in files]).to_csv(index=False))
 print('OUTPUT='+out.relative_to(root).as_posix(),flush=True)
 if publish:
  for r in traffic_audit:
   if 'sha256' in r and sha(root/r['path'])!=r['sha256']:raise ValueError('Traffic input changed after scan')
  for c in contracts:
   if c['status']=='PROFILED_NOT_MODEL_READY' and sha(root/c['path'])!=c['sha256']:raise ValueError('Input changed after registry construction')
  helpers.git(root,'diff','--cached','--quiet');allowed=[out.relative_to(root).as_posix(),rn.relative_to(root).as_posix(),mn.relative_to(root).as_posix(),index.relative_to(root).as_posix()];helpers.git(root,'add','-f','--',*allowed)
  staged=helpers.git(root,'diff','--cached','--name-only','-z').split(chr(0))
  if any(p and not(p in allowed[1:] or p.startswith(allowed[0]+'/')) for p in staged):raise ValueError('Unrelated staged path')
  helpers.git(root,'commit','-m','Unified typed observation registry and actual cross-source timestamp support')
  head=helpers.git(root,'rev-parse','HEAD').strip();helpers.git(root,'push','origin',head+':refs/heads/main')
  if helpers.git(root,'ls-remote','origin','refs/heads/main').split()[0]!=head:raise ValueError('Remote advanced; inspect publication')
  print('VERIFIED_REMOTE_HEAD='+head,flush=True)

_prior_selftest=selftest
def selftest():
 r=_prior_selftest();r['numeric_boundary']=numeric_boundary_selftest();return r

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--preflight',default=PREFLIGHT);p.add_argument('--selftest',action='store_true');p.add_argument('--publish',action='store_true');a=p.parse_args()
 if a.selftest:print(json.dumps(selftest(),indent=2))
 else:run(a.root,a.preflight,a.publish)
