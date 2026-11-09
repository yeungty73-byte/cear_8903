"""Time-contract audit; no fitted-model replacement or inferential grading."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,shutil
import numpy as np,pandas as pd
TAG='TIME_CONTRACT20261109'
SOURCE='=== p.76 ===\nIn some situations, the time index t may represent a finite discrete set a1,...,an, which is equivalent to 1,2,...,n, i.e. there is a one-to-one mapping from elements of a1,...,an to 1,2,...,n. For example, ai may represent years, or quarters, or any other, suitably defined discrete objects not necessarily representing time. It is further assumed that a1,...,an is, at least approximately, an equally spaced set.\n\n=== p.85 ===\nThe transition model describes the transition of the states from t-1 to t, and in this case, beta_t is a random walk. The vector x_t is referred to as the design vector, the matrix F_t is known as the transition or state matrix and the independent white noise sequences are known as innovations.\n'
CITATION='Triantafyllopoulos, K. (2021). Bayesian inference of state space models: Kalman filtering and beyond. Springer. Examined printed pp.63-64 and 72 (PDF pp.76-77 and 85): the indexing discussion states an equal-spacing assumption, while the model distinguishes observation and state-transition equations. This does not justify row shifting after deleting observations. The native source graph used a short normalized transcription; it produced no positive-PMI edges, so it supplies no expanded keyword neighborhood.'
def elapsed_lag(s,target,hours):
 if s.index.tz is None or target.tz is None or s.index.has_duplicates:raise ValueError('Require unique timezone-aware source')
 out=s.reindex(target-pd.Timedelta(hours=hours));out.index=target;return out

def audit(root,dest):
 sys.path.insert(0,str(root));from hh_diurnal_align import hourly_heavy,HC,HEAVY,EXC
 panel=root/'hh_hourly_v2.csv';h=pd.read_csv(panel);h['hour_utc']=pd.to_datetime(h.hour_utc,utc=True);h=h.set_index('hour_utc').sort_index()
 if h.index.has_duplicates or h.index.hasnans:raise ValueError('Invalid panel times')
 for col in ['smoke','calm']:
  if not h[col].dropna().isin([True,False]).all():raise ValueError('Nonboolean flags')
 if h.smoke.isna().any():raise ValueError('Missing smoke flags: stop rather than change filtering')
 h=h[~h.smoke.astype(bool)&~h.calm.fillna(True).astype(bool)]
 lagrows=[];days=[];sources=[panel,root/'hh_diurnal_align.py']
 for st in ['510107','510129']:
  p=root/'open_data'/('000000'+st+'-051-'+st[-4:]+'.csv')
  H=hourly_heavy(str(p));sources.append(p)
  raw=pd.read_csv(p,dtype=str);raw.columns=raw.columns.str.strip();raw=raw[raw.Statistic.fillna('').str.match(r'\d{4}-\d{2}-\d{2}')].copy()
  raw['date']=pd.to_datetime(raw.Statistic.str[:10])
  for c in HC+HEAVY:raw[c]=pd.to_numeric(raw[c],errors='coerce') if c in raw else np.nan
  G=raw.groupby('date')[HC+HEAVY].sum(min_count=1)
  totals=H.groupby(H.index.tz_convert('America/New_York').tz_localize(None).normalize()).sum(min_count=1)
  for day,row in G.iterrows():
   total=row[HEAVY].sum(min_count=1);returned=totals.get(day,np.nan)
   midnight=day.tz_localize('America/New_York');nextday=(day+pd.Timedelta(days=1)).tz_localize('America/New_York')
   days.append(dict(station=st,date=str(day.date()),civil_hours=(nextday-midnight)/pd.Timedelta(hours=1),classes_available=int(row[HEAVY].notna().sum()),raw_missing_class_cells=int(raw.loc[raw.date.eq(day),HEAVY].isna().sum().sum()),hour_columns_available=int(row[HC].notna().sum()),legacy_daily_sum=total,returned_sum=returned,difference=returned-total))
  for win in ['all','weekday','ctrl25','pre26','post26']:
   g=h if win=='all' else h[h.index.tz_convert('America/New_York').dayofweek<5] if win=='weekday' else h[h.win.eq(win)]
   if g.empty:continue
   x=H.reindex(g.index)
   for lag in [1,2,3]:
    old=x.shift(lag);new=elapsed_lag(H,g.index,lag)
    dt=(pd.Series(g.index,index=g.index)-pd.Series(g.index,index=g.index).shift(lag)).dt.total_seconds()/3600
    for site,col in EXC.items():
     if col not in g:continue
     valid=g[col].notna()&old.notna()
     lagrows.append(dict(station=st,window=win,site=site,lag_h=lag,legacy_pairs=int(valid.sum()),wrong_elapsed_pairs=int((valid&dt.ne(lag)).sum()),max_legacy_elapsed_h=float(dt[valid].max()) if valid.any() else None,exact_lookup_available=int((g[col].notna()&new.notna()).sum())))
 pd.DataFrame(days).to_csv(dest/'allocation_days.csv',index=False);pd.DataFrame(lagrows).to_csv(dest/'lag_support.csv',index=False)
 return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}

def main(a):
 root=Path(a.root).resolve();dest=root/'met'/TAG
 if dest.exists():raise RuntimeError('Output exists; preserve previous run')
 if a.publish and subprocess.check_output(['git','status','--porcelain','--untracked-files=no'],cwd=root,text=True).strip():raise RuntimeError('Tracked changes; no publication')
 if a.publish:
  branch=subprocess.check_output(['git','branch','--show-current'],cwd=root,text=True).strip()
  if branch!='main':raise RuntimeError('Expected main')
  for state in ['rebase-merge','rebase-apply','MERGE_HEAD','CHERRY_PICK_HEAD']:
   p=Path(subprocess.check_output(['git','rev-parse','--git-path',state],cwd=root,text=True).strip())
   if (p if p.is_absolute() else root/p).exists():raise RuntimeError('Git operation in progress')
 dest.mkdir(parents=True);(dest/'audit_source.py').write_bytes(Path(__file__).read_bytes());print('AUDITING REAL PANEL AND TWO COUNTERS',flush=True);hashes=audit(root,dest)
 (dest/'status.json').write_text(json.dumps(dict(input_sha256=hashes,raw_observation_audit=True,new_fit=False,grade='WITHHELD'),indent=2))
 note='\n\n## TIME_CONTRACT20261109 - upstream temporal construction\nThe audit of hh_diurnal_align.py identifies row-based lagging after filtering, partial FHWA-class sums, and ambiguous/nonexistent clock-hour deletion. These are upstream construction issues, distinct from the HN residual sampler. lag_support.csv measures wrong elapsed pairs on the actual retained panel; allocation_days.csv reports class completeness, civil-day lengths and conservation discrepancies. No clock convention is invented, no alternative allocation is treated as observed, no posterior is regraded. Prior notes already require calibration of allocated hourly heavy traffic using hourly-classified stations. Next: source-clock verification and matched-support refits, not another unsupported positive-effect claim.\n'
 print('SOURCE GRAPH AND RADIUS',flush=True)
 source=dest/'source_excerpt.txt';source.write_text(SOURCE,encoding='utf-8')
 for tool in ['hh_reading_graph_seedguard.py','hh_reading_radius.py']:
  p=subprocess.run([sys.executable,str(root/tool),str(source),'--root',str(dest),'--tag',TAG,'--seed','time;transition;design'],cwd=root,capture_output=True,text=True,encoding='utf-8',errors='replace')
  (dest/(tool+'.log')).write_bytes((p.stdout+'\n'+p.stderr).encode())
  if p.returncode:raise RuntimeError(tool+' failed; notes unchanged')
 note+='\n'+CITATION+'\n'
 notes=[]
 for name in ['READING_NOTES_v1.md','METHOD_NOTES_v1.md']:
  p=root/'literature'/name;b=p.read_bytes()
  if b'## TIME_CONTRACT20261109 ' not in b:p.write_bytes(b+note.encode())
  notes.append(p)
 if a.publish:
  def git(*args):return subprocess.check_output(['git',*args],cwd=root,text=True).strip()
  if git('diff','--cached','--name-only'):raise RuntimeError('Concurrent staging')
  paths=[p.relative_to(root).as_posix() for p in notes]+[p.relative_to(root).as_posix() for p in dest.rglob('*') if p.is_file()]
  for p in paths:git('add','-f','--',p)
  if set(git('diff','--cached','--name-only').splitlines())-set(paths):raise RuntimeError('Unexpected staged paths')
  git('commit','-m',TAG+': actual lag and daily-allocation support audit');git('fetch','origin','main')
  subprocess.run(['git','merge-base','--is-ancestor','origin/main','HEAD'],cwd=root,check=True);git('push','origin','HEAD:main')
  print('PUBLISHED',git('rev-parse','HEAD'),flush=True)
 print('AUDIT COMPLETE; no model fit or grade',flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--publish',action='store_true');main(p.parse_args())
