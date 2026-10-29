"""FEM reconciliation v2:paired-support Bayesian block functionals,not source attribution.
Replaces this file's ordinary day-bootstrap comparison. Legacy output tables are retained,
not overwritten with a new schema. Active outputs:met/fem_reconcile_v2/.
"""
from pathlib import Path
import argparse,hashlib,json
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parent
SITES={'og':'ogeecheeton','hh':'hudson','wv':'woodville'}
BASES=['pm25','pm25loc']

def local_bytes(p):
 p=Path(p)
 if p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Input not staged:'+str(p))
 return p.read_bytes()
def digest(b):return hashlib.sha256(b).hexdigest()
def flag(s):return s.astype(str).str.strip().str.lower().map({'true':True,'false':False,'1':True,'0':False,'1.0':True,'0.0':False})

def fem_series(frames):
 a=pd.concat(frames,ignore_index=True)
 required={'site','poc','param','duration','datetime_gmt','value','qualifier'}
 if not required<=set(a):raise ValueError('AQS schema missing:'+str(required-set(a)))
 def numeric(s):return pd.to_numeric(s,errors='coerce')
 a=a[(numeric(a.site)==1002)&(numeric(a.poc)==3)&(numeric(a.param)==88101)&a.duration.astype(str).str.strip().eq('1 HOUR')].copy()
 a['time']=pd.to_datetime(a.datetime_gmt,utc=True,errors='raise',format='mixed');a['value']=numeric(a.value)
 if a.time.isna().any() or (a.time!=a.time.dt.floor('h')).any():raise ValueError('Invalid hourly AQS keys')
 conflict=a.groupby('time').value.nunique(dropna=False)
 if (conflict>1).any():raise ValueError('Conflicting duplicated POC3 measurements;no averaging or revision selection')
 qualifiers=a.qualifier.fillna('').astype(str).value_counts().to_dict();duplicates=int(a.time.duplicated().sum())
 a=a.drop_duplicates('time').set_index('time').sort_index()
 return a.value.rename('fem'),dict(selected_rows=len(a),duplicate_equal_hour_rows=duplicates,qualifiers=qualifiers,method_codes_present=False,monitor_selection='13-051-1002;88101;POC3;1 HOUR',regulatory_compliance_inference=False)

def window_mask(h,name):
 if name=='pre26':return h.win.astype(str).eq('pre26')
 year=2025 if name=='ctrl25' else 2026
 return (h.index>=pd.Timestamp(f'{year}-07-15',tz='UTC'))&(h.index<pd.Timestamp(f'{year}-09-01',tz='UTC'))

def paired_days(h,fem,site,min_hours):
 cols=[b+'_'+site for b in BASES]+[b+'_tybee' for b in BASES]
 required=set(cols+['smoke','win'])
 if not required<=set(h):raise ValueError('Hourly columns absent:'+str(required-set(h)))
 a=h.join(fem,how='left');ok=flag(a.smoke).eq(False)&np.isfinite(a[cols+['fem']].apply(pd.to_numeric,errors='coerce')).all(axis=1)
 a=a.loc[ok].copy();days={};support=[];observed=[]
 for win in ['ctrl25','post26','pre26']:
  z=a.loc[window_mask(a,win)].copy();z['day']=z.index.tz_convert('UTC').tz_localize(None).normalize()
  for b in BASES:
   z['s_'+b]=pd.to_numeric(z[b+'_'+site])-pd.to_numeric(z[b+'_tybee'])
   z['f_'+b]=pd.to_numeric(z.fem)-pd.to_numeric(z[b+'_tybee'])
  values=['s_pm25','f_pm25','s_pm25loc','f_pm25loc'];counts=z.groupby('day').size();daily=z.groupby('day')[values].mean();daily=daily.loc[counts>=min_hours]
  days[win]=daily;mask=z.day.isin(daily.index);times=z.index[mask]
  support.append(dict(window=win,common_hours=int(mask.sum()),days=len(daily),minimum_hours_per_day=min_hours,hour_support_sha256=digest(times.asi8.astype('<i8').tobytes())))
  if len(daily):observed.append(daily.assign(window=win,common_hours=counts.reindex(daily.index).values).reset_index())
 return days,support,pd.concat(observed,ignore_index=True) if observed else pd.DataFrame()

def bb_means(d,length,draws,rng):
 if len(d)<2:return None,0
 labels=(d.index-pd.Timestamp('1970-01-05')).days.to_numpy()//length
 unique,ids=np.unique(labels,return_inverse=True);k=len(unique)
 if k<2:return None,k
 counts=np.bincount(ids);sums=np.column_stack([np.bincount(ids,weights=d[col].to_numpy()) for col in d.columns]);weights=rng.exponential(size=(draws,k))
 values=(weights@sums)/(weights@counts)[:,None]
 return values,k

def describe(v):
 if v is None:return dict(median=np.nan,lo95=np.nan,hi95=np.nan,Pr_lt0=np.nan,Pr_eq0=np.nan)
 lo,med,hi=np.quantile(v,[.025,.5,.975]);return dict(median=float(med),lo95=float(lo),hi95=float(hi),Pr_lt0=float((v<0).mean()),Pr_eq0=float((v==0).mean()))

def analyse(h,fem,draws=6000,seed=8905):
 summaries=[];support=[];draw_store={};daily_tables=[]
 for j,(code,site) in enumerate(SITES.items()):
  for minimum in [1,18]:
   days,s,obs=paired_days(h,fem,site,minimum)
   support.extend(dict(receptor=code,**x) for x in s)
   if len(obs):daily_tables.append(obs.assign(receptor=code,min_hours=minimum))
   print('Pair',code,'minimum hours',minimum,'days',{k:len(v) for k,v in days.items()},flush=True)
   for length in [4,7]:
    rng=np.random.default_rng(seed+100*j+10*minimum+length);mu={};nb={}
    for win,d in days.items():mu[win],nb[win]=bb_means(d,length,draws,rng)
    for baseline in ['ctrl25','pre26']:
     changed=None if mu['post26'] is None or mu[baseline] is None else mu['post26']-mu[baseline]
     for bi,basis in enumerate(BASES):
      sv=None if changed is None else changed[:,2*bi];fv=None if changed is None else changed[:,2*bi+1];dv=None if changed is None else sv-fv
      common=dict(receptor=code,basis=basis,comparison='post26_minus_'+baseline,min_hours=minimum,block_days=length,baseline_days=len(days[baseline]),post_days=len(days['post26']),baseline_blocks=nb[baseline],post_blocks=nb['post26'],status='INSUFFICIENT_SUPPORT' if changed is None else 'CONDITIONAL_BB_POSTERIOR_UNCALIBRATED')
      row=dict(**common)
      for prefix,values in [('sensor',sv),('fem',fv),('difference',dv)]:row.update({prefix+'_'+k:v for k,v in describe(values).items()})
      summaries.append(row)
      if changed is not None:
       key=f'{code}_{basis}_{baseline}_min{minimum}_block{length}';draw_store[key]=np.column_stack([sv,fv,dv])
       if not np.allclose(draw_store[key][:,2],draw_store[key][:,0]-draw_store[key][:,1],atol=1e-12):raise ValueError('Paired identity failed')
 return pd.DataFrame(summaries),pd.DataFrame(support),draw_store,pd.concat(daily_tables,ignore_index=True) if daily_tables else pd.DataFrame()

def run(hourly=None,aqs=None,dest=None,draws=6000):
 hourly=Path(hourly or ROOT/'hh_hourly_v2.csv');dest=Path(dest or ROOT/'met/fem_reconcile_v2');dest.mkdir(parents=True,exist_ok=True)
 (dest/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}',encoding='utf-8')
 paths=[Path(p) for p in (aqs or [ROOT/'met/aqs_hourly/h_88101_2025.csv',ROOT/'met/aqs_hourly/h_88101_2026.csv'])]
 raw=local_bytes(hourly);h=pd.read_csv(__import__('io').BytesIO(raw));t=pd.to_datetime(h.hour_utc,utc=True,errors='raise',format='mixed')
 if t.isna().any() or t.duplicated().any():raise ValueError('Invalid receptor hourly keys')
 h.index=pd.DatetimeIndex(t);h=h.sort_index();provenance=[dict(path=str(hourly),sha256=digest(raw))];frames=[]
 for p in paths:
  b=local_bytes(p);frames.append(pd.read_csv(__import__('io').BytesIO(b),dtype={'site':str,'poc':str,'param':str}));provenance.append(dict(path=str(p),sha256=digest(b)))
 fem,selection=fem_series(frames);R,S,D,Y=analyse(h,fem,draws)
 R.to_csv(dest/'paired_bayes_v2.csv',index=False);S.to_csv(dest/'support_v2.csv',index=False);Y.to_csv(dest/'paired_daily_v2.csv',index=False);np.savez_compressed(dest/'paired_draws_v2.npz',**D)
 if not D:raise ValueError('No estimable paired cells;support saved;no replacement figure authorized')
 for item in provenance:
  if digest(local_bytes(item['path']))!=item['sha256']:raise ValueError('Input changed during run')
 receipt=dict(status='PAIRED_BAYESIAN_FUNCTIONALS_COMPUTED',seed=8905,block_origin_UTC='1970-01-05',day_definition='UTC;equal weight per retained daily mean',primary_windows='2025-07-15T00Z to2025-09-01T00Z;2026-07-15T00Z to2026-09-01T00Z;endpoints exclusive',draws=draws,summary_rows=len(R),estimable_rows=int(R.status.ne('INSUFFICIENT_SUPPORT').sum()),block_days=[4,7],min_common_hours=[1,18],posterior='Dirichlet(1,...,1) on observed calendar blocks;Rubin Bayesian-bootstrap limiting prior',functional='Ratio of weighted block sums of paired daily means to weighted day counts;equal-day target',assumptions='Exchangeable blocks within each window;observed support only;4/7day sensitivity is not a calibration proof',scope='Non-colocated sensor/reference contrasts;not calibration,equivalence,source attribution,or a connector effect',formal_verdict_released=False,predictive_calibration_validated=False,source_metadata=selection,inputs=provenance,visual_QA=False,legacy_v1_tables_overwritten=False)
 (dest/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8');print(R.to_string(index=False));print(json.dumps(receipt,indent=2));return receipt
def selftest():
 time=pd.date_range('2025-07-15',periods=24*16,freq='h',tz='UTC').append(pd.date_range('2026-07-15',periods=24*16,freq='h',tz='UTC'))
 fem=pd.Series(8.+np.sin(np.arange(len(time))),index=time,name='fem');h=pd.DataFrame(index=time);h['smoke']=False;h['win']='other';post=time.year==2026
 for basis in BASES:
  h[basis+'_tybee']=4.
  for site in SITES.values():h[basis+'_'+site]=fem.values+2.*post
 days,_,_=paired_days(h,fem,'ogeecheeton',1);rng=np.random.default_rng(12);a,_=bb_means(days['ctrl25'],4,1000,rng);b,_=bb_means(days['post26'],4,1000,rng)
 if not np.allclose((b-a)[:,0]-(b-a)[:,1],2.):raise AssertionError('Paired-draw difference')
 h[['pm25_tybee','pm25loc_tybee']]+=100.;days,_,_=paired_days(h,fem,'ogeecheeton',1);rng=np.random.default_rng(12);a,_=bb_means(days['ctrl25'],4,1000,rng);b,_=bb_means(days['post26'],4,1000,rng)
 if not np.allclose((b-a)[:,0]-(b-a)[:,1],2.):raise AssertionError('Background cancellation')
 h.loc[h.index[:24],'pm25loc_ogeecheeton']=np.nan;days,_,_=paired_days(h,fem,'ogeecheeton',1)
 if len(days['ctrl25'])!=15:raise AssertionError('Common support')
 aq=pd.DataFrame(dict(site=[1002,1002],poc=[1,3],param=[88101,88101],duration=['24 HOUR','1 HOUR'],datetime_gmt=['2025-07-15T00']*2,value=[999.,8.],qualifier=['','']))
 f,_=fem_series([aq])
 if len(f)!=1 or f.iloc[0]!=8:raise AssertionError('POC selection')
 try:fem_series([aq,pd.DataFrame([{**aq.iloc[1].to_dict(),'value':9.}])])
 except ValueError:pass
 else:raise AssertionError('Duplicate conflict accepted')
 return dict(status='PASSED',tests=['paired_draw_identity','background_cancellation','common_support','POC3_selection','conflicting_duplicates'],scope='synthetic software tests;not empirical calibration')

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('hourly_pos',nargs='?');p.add_argument('--hourly');p.add_argument('--aqs',nargs='+');p.add_argument('--out');p.add_argument('--draws',type=int,default=6000);a=p.parse_args()
 if a.draws<1000:raise ValueError('At least1000draws')
 if a.hourly and a.hourly_pos:raise ValueError('Use one hourly-input argument')
 run(a.hourly or a.hourly_pos,a.aqs,a.out,a.draws)
