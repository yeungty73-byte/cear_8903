"""HM63: descriptive HOLC contrasts and transport-design diagnostics. No new effect fit."""
from pathlib import Path
import argparse,hashlib,json
import numpy as np
import pandas as pd
BASE=Path('met/hm63_design')
VALID=Path('met/lane2022_validation/run_20261018_130732_124183')
ORIGIN='b46475c601671230544b13eed14d4991148ddc1a'
def sha(b):return hashlib.sha256(b).hexdigest()
def pinned_csv(p,blob):
 b=p.read_text(encoding='utf-8').encode()
 if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!=blob:raise ValueError('Input changed: '+str(p))
 return pd.read_csv(p)
def grade_contrasts(d):
 q=d[(d.race=='total')&d.grade.isin(list('ABCD'))&(d.Year==2010)].copy()
 if q.duplicated(['Pollutant','grade']).any() or len(q)!=8:raise ValueError('Expected8 total-population grade rows')
 if set(q.City)!={'Savannah, GA'}:raise ValueError('Wrong city')
 rows=[]
 for pol,g in q.groupby('Pollutant'):
  if set(g.grade)!=set('ABCD'):raise ValueError('Missing grade')
  dv=float(g.loc[g.grade=='D','pwm'].iloc[0])
  for label,gg in [('A',['A']),('A+B',['A','B']),('A+B+C',['A','B','C']),('C',['C'])]:
   c=g[g.grade.isin(gg)];v=float(np.average(c.pwm,weights=c.allocated_population))
   rows.append(dict(pollutant=pol,contrast='D minus '+label,D=dv,comparison=v,difference=dv-v,percent=100*(dv/v-1),year=2010,status='DESCRIPTIVE_MODELED_EXPOSURE_NO_CAUSAL_OR_2026_VERDICT'))
 return pd.DataFrame(rows)
def geometry(g):
 required={'hour_utc','y','He','H0','Hlead','tau'}
 if not required.issubset(g):raise ValueError('Missing columns: '+str(required-set(g)))
 t=pd.to_datetime(g.hour_utc,utc=True,errors='raise')
 if t.isna().any() or t.duplicated().any():raise ValueError('Missing or duplicate UTC keys')
 a=g[['y','He','H0','Hlead','tau']].apply(pd.to_numeric,errors='raise')
 if np.isinf(a.to_numpy()).any():raise ValueError('Infinite values')
 arrived=np.isfinite(a.tau)&(a.tau>=0);common=arrived&np.isfinite(a[['y','He','H0','Hlead']]).all(axis=1)
 info=dict(export_rows=len(g),arrived_rows=int(arrived.sum()),joint_rows=int(common.sum()),arrived_fraction=float(arrived.mean()),status='DESIGN_DIAGNOSTIC_NOT_EFFECT_INFERENCE')
 if common.sum()<3:return dict(**info,diagnostic='INSUFFICIENT_COMMON_ROWS'),pd.DataFrame()
 x=a.loc[common].copy();lt=pd.DatetimeIndex(t[common]).tz_convert('America/New_York')
 months=np.asarray(lt.strftime('%Y-%m'));clock=np.asarray(lt.dayofweek*24+lt.hour)
 Z=pd.get_dummies(pd.DataFrame({'month':months,'weekly_hour':clock.astype(str)}),dtype=float).to_numpy();Z=np.column_stack([np.ones(len(x)),Z])
 V=x[['y','He','H0','Hlead']].to_numpy();sc=V.std(axis=0);std=(V-V.mean(axis=0))/np.where(sc>0,sc,1)
 beta,_,rank,_=np.linalg.lstsq(Z,std,rcond=None);E=std-Z@beta
 denom=float(np.square(E[:,1]).sum())
 z=np.column_stack([E[:,2],E[:,3]]);coef=np.linalg.lstsq(z,E[:,1],rcond=None)[0];unique=E[:,1]-z@coef
 def corr(a,b):return float(np.corrcoef(a,b)[0,1]) if np.std(a)>1e-10 and np.std(b)>1e-10 else None
 info.update(months=len(set(months)),days=int(lt.normalize().nunique()),calendar_rank=int(rank),calendar_columns=Z.shape[1],calendar_residual_dof=len(x)-int(rank),median_tau_hours=float(x.tau.median()),tau90_hours=float(x.tau.quantile(.9)),arrival_traffic_SD=float(sc[1]),clock_residual_traffic_variance_fraction=float(np.mean(E[:,1]**2)) if sc[1]>0 else None,unique_past_fraction_after_current_and_lead=float(np.sum(unique**2)/denom) if denom>1e-10 else None,raw_past_future_correlation=corr(std[:,1],std[:,3]),clock_adjusted_past_future_correlation=corr(E[:,1],E[:,3]),outcome_clock_residual_SD=float(np.std(E[:,0])*sc[0]))
 support=pd.DataFrame({'month':months,'date':lt.strftime('%Y-%m-%d')}).groupby('month').agg(hours=('date','size'),days=('date','nunique')).reset_index()
 return info,support
READING='\n## HM63 redlining and delayed-transport review\n\nRead Lane et al.(2022),DOI10.1021/acs.estlett.1c01012,methods and results;Batterman,Ganguly,and Harbin(2015),DOI10.3390/ijerph120403646,emissions,steady-state dispersion and limitations;Batterman,Cook,and Justin(2015),DOI10.1016/j.atmosenv.2015.02.047,traffic temporal factors. Native graph of selected excerpts was weak:Lane6 nodes and0 edges;Batterman5 nodes and5 edges,with dispersion lost in clique filtering. Explicit methods reading,not nominal phrase coverage,determined the protocol. Do not reacquire existing Lane data. Zhou,Yang,and Reich(2025),arXiv2501.16958:abstract and metadata only;full methods pending.\n'
METHOD='\n## HM63 descriptive grade contrasts and lag-design audit\n\nCourse-origin input read-only:ISYE6420_bayesian README,NOTES and isye002.py at commit'+ORIGIN+'. Adopt distinction between calibrated computation,actual learning and physical identification;no course output is represented as a new CEAR fit.\n\nUse the validated2010 Savannah population-weighted grade table. D-minus-A,A+B,A+B+C and C are separate contrasts;the combined comparators use allocated population,not an unweighted average of grade means. No intervals can be reconstructed from eight collapsed rows. Current receptor comparisons are not relabeled as HOLC effects. Ungraded territory and industrialE are not A/B controls. Existing polygon assignments are areal or centroid assignments,not a verified point join for every monitor.\n\nInspect the nine existing transport hourly exports without rewriting them. Preserve UTC keys and use the same finite y,He,H0,Hlead rows for lag-design correlations. Calendar residualization includes year-month and weekday-by-hour. Residualizing past traffic against current and future traffic measures design redundancy;future traffic is not a causal adjustment variable and these diagnostics are not effect estimates. No Bayes factor or causal verdict is generated.\n\nNext model protocol,not executed:inject known pulses over actual missingness and wind geometry;test false positives under common-clock and background-only scenarios;estimate a smooth normalized lag kernel with signed amplitude and uncertainty in dispersion;evaluate forward held-out contiguous blocks with a gap at least as long as the lag horizon. Do not use a fixed3-hour lag merely because Tybee is distant:tau=d/u varies with wind and alignment. Retain Gaussian ramp and Student-t sensitivity as distinct prior results;DLM here meant dynamic linear model,not automatically a distributed-lag emissions model.\n'
def run():
 manifest=json.loads((VALID/'manifest.json').read_text(encoding='utf-8'))
 if manifest.get('status')!='PASS' or manifest.get('passed_rows')!=60 or manifest.get('exposure_year')!=2010:raise ValueError('Validation receipt mismatch')
 d=pinned_csv(VALID/'VERIFIED_savannah_2010_pwm.csv','7f826b40e020757e7a036db5639e25e58b3782dd');C=grade_contrasts(d)
 files=[Path(f'met/hh_transport_hourly_{r}_{s}_v1.csv') for r in ['og','hh','wv'] for s in ['510649','510107','510129']]
 if not all(p.is_file() for p in files):raise FileNotFoundError('Missing indexed transport exports: '+str([str(p) for p in files if not p.is_file()]))
 if any(getattr(p.stat(),'st_file_attributes',0)&0x441000 for p in files):raise ValueError('Online-only input;no hydration authorized')
 rows=[];support=[];inputs={}
 for p in files:
  raw=p.read_bytes();inputs[str(p)]=sha(raw);a,s=geometry(pd.read_csv(p));a['input']=str(p);rows.append(a)
  if len(s):s['input']=str(p);support.extend(s.to_dict('records'))
 BASE.mkdir(parents=True,exist_ok=True);C.to_csv(BASE/'grade_contrasts.csv',index=False);pd.DataFrame(rows).to_csv(BASE/'lag_design.csv',index=False);pd.DataFrame(support).to_csv(BASE/'lag_joint_support.csv',index=False)
 plans=[]
 for kind,n in [('READING',READING),('METHOD',METHOD)]:
  p=Path('literature')/(kind+'_NOTES_v1.md');old=p.read_text(encoding='utf-8')
  if '## HM63 ' in old:
   if n.strip() not in old:raise ValueError('Note collision')
  else:plans.append((p,n))
 for p,n in plans:
  with p.open('a',encoding='utf-8') as f:f.write(n)
 receipt=dict(inputs=inputs,course_origin_commit=ORIGIN,input_or_course_files_modified=False,new_effect_posterior=False,manuscript_changed=False,code_sha256=sha(Path(__file__).read_bytes()))
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8');print(C.to_string(index=False));print(pd.DataFrame(rows).to_string(index=False))
def selftest():
 rng=np.random.default_rng(63);t=pd.date_range('2025-01-01',periods=24*60,freq='h',tz='UTC');x=rng.normal(size=len(t));g=pd.DataFrame(dict(hour_utc=t.astype(str),y=x,He=x,H0=rng.normal(size=len(t)),Hlead=x,tau=.5))
 a,s=geometry(g);assert a['unique_past_fraction_after_current_and_lead']<1e-20 and a['clock_adjusted_past_future_correlation']>.999
 g.loc[:20,'Hlead']=np.nan;a,s=geometry(g);assert a['joint_rows']==len(g)-21 and s.hours.sum()==a['joint_rows']
 try:geometry(pd.concat([g,g.iloc[[0]]]));raise AssertionError('Duplicate accepted')
 except ValueError:pass
 print('PASS common support,exact lead redundancy,missingness accounting,duplicate rejection. Synthetic only.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');a=p.parse_args();selftest() if a.selftest else run()
