"""HM69: audit existing transport bins; preserve all fits and source data."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,io
import numpy as np
import pandas as pd
BASE=Path('met/hm69_bins')
FIELDS=['y','He','H0','Hlead','tau']
def sha(b):return hashlib.sha256(b).hexdigest()
def audit(g):
 if not set(['hour_utc']+FIELDS).issubset(g):raise ValueError('Required transport fields missing')
 t=pd.to_datetime(g.hour_utc,utc=True,errors='raise')
 if t.isna().any() or t.duplicated().any():raise ValueError('Missing or duplicate UTC keys')
 x=g[FIELDS].apply(pd.to_numeric,errors='raise')
 if np.isinf(x.to_numpy()).any() or (x.tau.dropna()<0).any():raise ValueError('Invalid transport values')
 q=x.loc[np.isfinite(x.to_numpy()).all(axis=1)].copy();tt=pd.DatetimeIndex(t.loc[q.index]);q.index=tt
 sub=q.tau<1;eq=np.isclose(q.He,q.H0,rtol=1e-10,atol=1e-10)
 n=len(q);row=dict(export_rows=len(g),joint_rows=n,subhour_rows=int(sub.sum()),subhour_fraction=float(sub.mean()) if n else None,He_equals_H0_fraction=float(eq.mean()) if n else None,subhour_mismatches=int((sub&~eq).sum()),near_integer_rows=int(np.isclose(q.tau,np.round(q.tau),rtol=0,atol=1e-10).sum()),support_sha256=sha(np.sort(tt.asi8).astype('<i8').tobytes()),status='DESIGN_AUDIT_NOT_EFFECT_POSTERIOR')
 bins=[]
 for lag in sorted(set(np.floor(q.tau).astype(int))):
  m=np.floor(q.tau).astype(int)==lag;bins.append(dict(lag_bin=int(lag),rows=int(m.sum()),He_equals_H0_rows=int(eq[m].sum())))
 # Compare by UTC timestamp,not adjacent rows in a filtered export.
 h0=pd.Series(x.H0.to_numpy(),index=pd.DatetimeIndex(t));emission=tt-pd.to_timedelta(np.floor(q.tau),unit='h')
 for label,when,col in [('arrival',emission,'He'),('lead',emission+pd.Timedelta(hours=3),'Hlead')]:
  expected=h0.reindex(when).to_numpy();valid=np.isfinite(expected);observed=q[col].to_numpy()
  row[label+'_verifiable_rows']=int(valid.sum());row[label+'_timestamp_mismatches']=int((~np.isclose(observed[valid],expected[valid],rtol=1e-10,atol=1e-10)).sum())
 return row,bins
READING='\n## HM69 traffic bins and community scope\n\nBatterman,Cook,and Justin(2015),DOI10.1016/j.atmosenv.2015.02.047,author-manuscript pp.4-6 read beyond the graph selector. Their commercial class4-13 aggregate includes buses and is not interchangeable with our legacy heavy class8-13 or9-13 sensitivities. Their descriptive same-weekday normalization uses preceding AND subsequent weeks;do not reuse that baseline across a forward-validation boundary. REAL Task Force(2021),printed57/PDF29,read:Dr.Mildred McClain is EJ convener and approach designer;retain co-founder in our project attribution. HH/CFEJ constituency is broader than sampled communities. No new health claim is inferred.\n'
METHOD='\n## HM69 immutable-input hour-bin audit\n\nNine exports pinned by the HM63 execution manifest. Strict UTC uniqueness,finite numeric inputs,no negative travel times,no imputation. Reproduce the HM63 finite y,He,H0,Hlead,tau support. Count subhour bins and He=H0 identities. Verify He and Hlead against H0 at exact UTC emission and emission+3h timestamps when those records survive the filtered export;unavailable timestamps are unverified,not mismatches. Near-integer tau values are reported without rounding or changing old fits. Any mismatch blocks the successful receipt and note appends. No effect posterior,no hypothetical fractional interpolation,no recompile,no Dropbox or ISYE writes.\n'
def run():
 BASE.mkdir(parents=True,exist_ok=True);(BASE/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}',encoding='utf-8')
 mp=Path('met/hm63_design/execution.json');b=mp.read_text(encoding='utf-8').encode()
 if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!='7738d5cec5b23c0c3679778214c5b4a710480739':raise ValueError('HM63 manifest changed')
 expected={k.replace(chr(92),'/'):v for k,v in json.loads(b)['inputs'].items()};rows=[];allbins=[];inputs={}
 for rec in ['og','hh','wv']:
  for st in ['510649','510107','510129']:
   p=Path(f'met/hh_transport_hourly_{rec}_{st}_v1.csv')
   if getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Online-only input:'+str(p))
   raw=p.read_bytes();h=sha(raw)
   if expected.get(p.as_posix())!=h:raise ValueError('Input changed:'+str(p))
   a,bb=audit(pd.read_csv(io.BytesIO(raw)));a.update(receptor=rec,station=st);rows.append(a);inputs[p.as_posix()]=h
   for v in bb:allbins.append(dict(receptor=rec,station=st,**v))
 pd.DataFrame(rows).to_csv(BASE/'alias_audit.csv',index=False);pd.DataFrame(allbins).to_csv(BASE/'lag_bins.csv',index=False)
 if any(a['subhour_mismatches']+a['arrival_timestamp_mismatches']+a['lead_timestamp_mismatches'] for a in rows):raise ValueError('Identity mismatch;inspect audit outputs;no success claimed')
 plans=[]
 for kind,n in [('READING',READING),('METHOD',METHOD)]:
  p=Path('literature')/(kind+'_NOTES_v1.md');s=p.read_text(encoding='utf-8')
  if '## HM69 ' in s:
   if n.strip() not in s:raise ValueError('Note collision')
  else:plans.append((p,n))
 for p,n in plans:
  with p.open('a',encoding='utf-8') as f:f.write(n)
 receipt=dict(status='VERIFIED_INPUTS_AND_BIN_IDENTITIES',inputs=inputs,code_sha256=sha(Path(__file__).read_bytes()),new_effect_fit=False)
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8');print(pd.DataFrame(rows).to_string(index=False))
def selftest():
 t=pd.date_range('2025-11-02T04:00Z',periods=12,freq='h');h=np.arange(12,dtype=float)
 g=pd.DataFrame(dict(hour_utc=t.astype(str),y=1.,He=h,H0=h,Hlead=np.r_[h[3:],np.full(3,np.nan)],tau=.25))
 a,bb=audit(g);assert a['joint_rows']==9 and a['subhour_rows']==9 and a['subhour_mismatches']==a['lead_timestamp_mismatches']==0
 sparse=g.drop(index=[2]);a,_=audit(sparse);assert a['arrival_timestamp_mismatches']==a['lead_timestamp_mismatches']==0
 bad=g.copy();bad.loc[1,'He']=999;assert audit(bad)[0]['subhour_mismatches']==1
 try:audit(pd.concat([g,g.iloc[[0]]]));raise AssertionError('Duplicate accepted')
 except ValueError:pass
 bad=g.copy();bad.loc[0,'tau']=-1
 try:audit(bad);raise AssertionError('Negative tau accepted')
 except ValueError:pass
 print('PASS subhour identity,missing support,UTC gaps,DST keys,planted mismatch,duplicate and negative-tau rejection. Synthetic only.')
def publish():
 files=['hm69_bins.py','run_HM69.cmd','met/hm69_bins','literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']
 subprocess.run(['git','add','-f','--',*files],check=True);v=subprocess.run(['git','diff','--cached','--quiet','--',*files]).returncode
 if v not in [0,1]:raise RuntimeError('git diff failed')
 if v:subprocess.run(['git','commit','--only','-m','HM69 transport-bin identities and reading logs;no effect fit','--',*files],check=True)
 subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True);subprocess.run(['git','push','origin','main'],check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');p.add_argument('--publish',action='store_true');a=p.parse_args()
 if a.selftest:selftest()
 elif a.publish:publish()
 else:run()
