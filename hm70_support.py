"""HM70: distinguish the original slope masks from the HM69 intersection. No fit."""
from pathlib import Path
import argparse,hashlib,io,json
import numpy as np
import pandas as pd
OUT=Path('met/hm70_support')
def sha(b):return hashlib.sha256(b).hexdigest()
def inspect(g):
 t=pd.to_datetime(g.hour_utc,utc=True,errors='raise')
 if t.isna().any() or t.duplicated().any():raise ValueError('Invalid UTC keys')
 x=g[['y','He','H0','Hlead','tau']].apply(pd.to_numeric,errors='raise')
 if np.isinf(x.to_numpy()).any() or (x.tau.dropna()<0).any():raise ValueError('Invalid values')
 f=np.isfinite(x);arr=f.tau
 A=arr&f.y&f.He;F=arr&f.y&f.H0;L=arr&f.y&f.Hlead;J=A&F;N=J&L
 eq=pd.Series(np.isclose(x.He,x.H0,rtol=1e-10,atol=1e-10),index=x.index)
 result=dict(arrival_mask_rows=int(A.sum()),fixed_mask_rows=int(F.sum()),lead_mask_rows=int(L.sum()),arrival_only_vs_fixed=int((A&~F).sum()),fixed_only_vs_arrival=int((F&~A).sum()),arrival_only_vs_lead=int((A&~L).sum()),lead_only_vs_arrival=int((L&~A).sum()),paired_delay_rows=int(J.sum()),hm69_joint_rows=int(N.sum()),delay_rows_excluded_by_lead=int((J&~L).sum()),paired_delay_distinct_rows=int((J&~eq).sum()),hm69_joint_distinct_rows=int((N&~eq).sum()))
 loc=t.dt.tz_convert('America/New_York');day=loc.dt.date.astype(str)
 delta=pd.DataFrame(dict(hour_utc=t.astype(str),local_day=day,tau_h=x.tau,He=x.He,H0=x.H0,difference=x.He-x.H0,in_hm69=N))
 delta=delta[J&~eq].copy();days=delta.groupby('local_day').size()
 result['distinct_local_days']=len(days);result['largest_day_distinct_rows']=int(days.max()) if len(days) else 0
 result['arrival_predictor_constant']=bool(x.loc[A,'He'].nunique()<=1);result['fixed_predictor_constant']=bool(x.loc[F,'H0'].nunique()<=1)
 return result,delta
READING='\n## HM70 validation and source scope\n\nBatterman,Cook,and Justin(2015),Temporal variation of traffic on highways and the development of accurate temporal allocation factors for air pollution analyses,DOI10.1016/j.atmosenv.2015.02.047,pp11-13 read beyond HM69 radius. The authors separate best-case site-specific performance from the independent I-96 evaluation. National profiles can have high correlation yet substantial relative bias;vehicle class and weekday/Saturday/Sunday/holiday distinctions matter. FHWA axle-size classes do not identify fuel or emissions. Do not import Detroit coefficients or passenger-car-equivalent factors into Savannah. Implemented here: prohibit emission claims and separate predictor construction audit from held-out validation and pollution inference.\n'
METHOD='\n## HM70 mask-specific identifiability\n\nSource:hh_transport_coincidence.py,stats_of and slope. Arrival,fixed and lead slopes use separate finite-data masks. H0 is the month-by-hour heavy-traffic anomaly,not raw counts. HM69 joint support additionally requires Hlead. Its8582cell-rows include8488equal predictors and94different predictors;not8582unique hours or independent observations. HH510649 has634equal rows on that intersection only. HM70 compares original masks,paired delay support and the HM69 intersection;counts distinct local days;exports differing rows without imputing or fitting. Missing future traffic must not remove an otherwise usable paired delay row. Equality uses the HM69 tolerance,not exact bitwise identity. No new posterior,legacy verdict amendment or manuscript change. Any future paired Bayesian comparison must use matching support and acknowledge temporal dependence;this descriptive audit supplies no effective sample size.\n'
def main():
 OUT.mkdir(parents=True,exist_ok=True);(OUT/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}',encoding='utf-8')
 b=Path('met/hm69_bins/execution.json').read_text(encoding='utf-8').encode()
 if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!='cfefaa91168b1e56e9a95254e0dfbb5bcff7620f':raise ValueError('HM69 receipt changed')
 receipt=json.loads(b)
 if receipt['status']!='VERIFIED_INPUTS_AND_BIN_IDENTITIES' or len(receipt['inputs'])!=9:raise ValueError('Invalid receipt')
 old=pd.read_csv('met/hm69_bins/alias_audit.csv',dtype={'station':str});rows=[];deltas=[]
 for name,h in receipt['inputs'].items():
  p=Path(name)
  if getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Online-only input:'+name)
  raw=p.read_bytes()
  if sha(raw)!=h:raise ValueError('Input changed:'+name)
  r,d=inspect(pd.read_csv(io.BytesIO(raw)));parts=p.stem.split('_');rec,st=parts[3:5]
  prev=old[(old.receptor==rec)&(old.station==st)]
  if len(prev)!=1 or r['hm69_joint_rows']!=int(prev.iloc[0].joint_rows) or r['hm69_joint_distinct_rows']!=int(prev.iloc[0].joint_rows-prev.iloc[0].subhour_rows):raise ValueError('HM69 support did not reproduce')
  rows.append(dict(receptor=rec,station=st,**r));d['receptor']=rec;d['station']=st;deltas.append(d)
 pd.DataFrame(rows).to_csv(OUT/'mask_audit.csv',index=False,lineterminator='\n');pd.concat(deltas,ignore_index=True).to_csv(OUT/'distinct_rows.csv',index=False,lineterminator='\n')
 plans=[]
 for kind,n in [('READING',READING),('METHOD',METHOD)]:
  p=Path('literature')/(kind+'_NOTES_v1.md');s=p.read_text(encoding='utf-8')
  if '## HM70 ' in s:
   if n.strip() not in s:raise ValueError('Note collision')
  else:plans.append((p,n))
 for p,n in plans:
  with p.open('a',encoding='utf-8',newline='\n') as f:f.write(n)
 (OUT/'execution.json').write_text(json.dumps(dict(status='MASK_AUDIT_COMPLETE',inputs=receipt['inputs'],code_sha256=sha(Path(__file__).read_bytes()),new_effect_fit=False),indent=2),encoding='utf-8')
 print(pd.DataFrame(rows).to_string(index=False))
def selftest():
 t=pd.date_range('2025-11-02T04:00Z',periods=6,freq='h');g=pd.DataFrame(dict(hour_utc=t.astype(str),y=1.,He=[1.,2.,3.,4.,5.,6.],H0=[1.,2.,30.,4.,5.,6.],Hlead=1.,tau=.5))
 g.loc[2,'Hlead']=np.nan;g.loc[3,'He']=np.nan;g.loc[4,'H0']=np.nan
 r,d=inspect(g)
 assert (r['arrival_mask_rows'],r['fixed_mask_rows'],r['paired_delay_rows'],r['hm69_joint_rows'])==(5,5,4,3)
 assert r['paired_delay_distinct_rows']==1 and r['hm69_joint_distinct_rows']==0 and len(d)==1
 assert r['arrival_only_vs_fixed']==r['fixed_only_vs_arrival']==r['distinct_local_days']==1
 try:inspect(pd.concat([g,g.iloc[[0]]]));raise AssertionError('Duplicate accepted')
 except ValueError:pass
 print('PASS unequal masks,future-missing delay row,UTC DST keys,distinct-day count,duplicate rejection. Synthetic only.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');a=p.parse_args();selftest() if a.selftest else main()
