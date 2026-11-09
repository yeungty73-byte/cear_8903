"""Standalone matched-support clock comparison, preserving untracked collisions.
Fixed-phi Gaussian reference; no causal grade or canonical manuscript promotion.
"""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,subprocess,sys,uuid
import numpy as np,pandas as pd
REF='e4227f6f2eb3ff84efa27c001ea12a61c8322726'
TAG='CLOCK_COMPARE20261109'
SOURCE='=== p.123 ===\nThe previous chapter studies estimation procedures for the general state space model, assuming that the design vector, the transition matrix, the observation variance and the transition covariance matrix, as well as the prior mean vector and the prior covariance matrix, are all known. This chapter discusses how these components may be chosen, either estimated using the data or specified by the user and how their choice may affect the performance of the model.\n\nThe successful application of the Kalman filter and the related estimation procedures require careful specification of these components. Some of these (the design vector and transition matrix) are usually implied by the desired model, while others (the observation variance and transition covariance) are harder to specify.\n'
def run(root,publish=False,reference=REF):
 root=Path(root).resolve();os.environ['PYTHONDONTWRITEBYTECODE']='1';sys.dont_write_bytecode=True
 def git(*args):return subprocess.check_output(['git',*args],cwd=root,stderr=subprocess.PIPE)
 def txt(*args):return git(*args).decode().strip()
 def sha(b):return hashlib.sha256(b).hexdigest()
 def step(message):print(message,flush=True)
 def load(name,path):
  spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
 if txt('branch','--show-current')!='main':raise RuntimeError('Expected main')
 if txt('status','--porcelain','--untracked-files=no'):raise RuntimeError('Tracked changes present; no files moved')
 for state in ['rebase-merge','rebase-apply','MERGE_HEAD','CHERRY_PICK_HEAD']:
  p=Path(txt('rev-parse','--git-path',state))
  if (p if p.is_absolute() else root/p).exists():raise RuntimeError('Git operation in progress')
 dest=root/'met'/TAG
 if dest.exists():raise RuntimeError('Output already exists: preserve it; no rerun')
 step('[1/6] Verify inputs and preserve matching untracked module')
 needed=['hh_hourly_v2.csv','hh_diurnal_align.py','hh_reading_graph_seedguard.py','hh_reading_radius.py','met/FIG24_STYLE20261109/candidate.tex','literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']
 needed += ['open_data/000000'+s+'-051-'+s[-4:]+'.csv' for s in ['510107','510129']]
 for name in needed:
  if not (root/name).is_file():raise FileNotFoundError(name)
 # Both approved objects must already have been fetched; no network download here.
 approved={p:git('show',reference+':'+p) for p in ['clock_bayes_reference.py','tex_staged/clock_contract_panel.tex']}
 collisions=[]
 for rel,remote in approved.items():
  p=root/rel
  if p.exists() and not txt('ls-files','--',rel):
   if p.is_symlink() or not p.is_file():raise RuntimeError('Unexpected collision type: '+rel)
   raw=p.read_bytes()
   if raw.replace(b'\r\n',b'\n')!=remote.replace(b'\r\n',b'\n'):raise RuntimeError('Local copy differs; preserved untouched: '+rel)
   collisions.append((rel,raw))
 if collisions:
  backup=root.parent/('CEAR_clock_backup_'+uuid.uuid4().hex[:12]);backup.mkdir()
  for rel,raw in collisions:
   p=root/rel
   if p.read_bytes()!=raw:raise RuntimeError('Concurrent collision edit')
   target=backup/rel;target.parent.mkdir(parents=True,exist_ok=True);p.rename(target)
  (backup/'manifest.json').write_text(json.dumps({p:sha(b) for p,b in collisions},indent=2),encoding='utf-8')
  step('BACKUP: '+str(backup))
 subprocess.run(['git','merge','--ff-only',reference],cwd=root,check=True)
 for rel,b in approved.items():
  if (root/rel).read_bytes().replace(b'\r\n',b'\n')!=b.replace(b'\r\n',b'\n'):raise RuntimeError('Reference dependency differs: '+rel)
 sys.path.insert(0,str(root));core=load('clock_core',root/'clock_bayes_reference.py');diurnal=load('clock_diurnal',root/'hh_diurnal_align.py')
 h=pd.read_csv(root/'hh_hourly_v2.csv');h['hour_utc']=pd.to_datetime(h.hour_utc,utc=True);h=h.set_index('hour_utc').sort_index()
 if h.index.has_duplicates or h.index.hasnans:raise ValueError('Invalid panel times')
 for name in ['smoke','calm']:
  if not h[name].dropna().isin([True,False]).all():raise ValueError('Invalid boolean flags')
 if h.smoke.isna().any():raise ValueError('Missing smoke flags')
 h=h[~h.smoke.astype(bool)&~h.calm.fillna(True).astype(bool)]
 dest.mkdir(parents=True);(dest/'runner_source.py').write_bytes(Path(__file__).read_bytes())
 hashes={name:sha((root/name).read_bytes()) for name in needed+list(approved)}
 (dest/'inputs.json').write_text(json.dumps(hashes,indent=2),encoding='utf-8')
 notes=[root/'literature/READING_NOTES_v1.md',root/'literature/METHOD_NOTES_v1.md'];note_before={p:p.read_bytes() for p in notes}
 step('[2/6] Matched-support reference fits; progress after each window')
 rows=[]
 for st in ['510107','510129']:
  H=diurnal.hourly_heavy(str(root/'open_data'/('000000'+st+'-051-'+st[-4:]+'.csv')))
  x=H.reindex(h.index);loc=h.index.tz_convert('America/New_York');x=x-x.groupby([loc.month,loc.hour]).transform('mean')
  for window in ['all','weekday','ctrl25','pre26','post26']:
   g=h if window=='all' else h[loc.dayofweek<5] if window=='weekday' else h[h.win.eq(window)]
   z=x.reindex(g.index);scale=z.std(ddof=1)
   if not np.isfinite(scale) or scale<=0:step('SKIP constant/thin '+st+' '+window);continue
   for lag in [1,2,3]:
    old=z.shift(lag);new=z.reindex(g.index-pd.Timedelta(hours=lag));new.index=g.index
    for site,col in diurnal.EXC.items():
     if col not in g:continue
     mask=np.isfinite(g[col])&np.isfinite(old)&np.isfinite(new);times=g.index[mask];support=sha(times.as_unit('ns').asi8.tobytes())
     base=dict(station=st,window=window,site=site,lag_h=lag,n=int(mask.sum()),support_sha256=support)
     if mask.sum()<60:rows.append(dict(base,status='TOO_THIN'));continue
     y=g.loc[mask,col].to_numpy(float)
     for phi in [0.,.6,.9]:
      for method,c in [('row',old),('clock',new)]:
       X=np.column_stack([np.ones(len(y)),c[mask].to_numpy(float)/scale]);v=core.posterior(y,X,times,phi)
       rows.append(dict(base,method=method,phi=phi,beta_mean=v['mean'][1],q05=v['lower'][1],q95=v['upper'][1],Pr_positive=v['Pr_positive'][1],dose_scale=scale,status='CONDITIONAL_GAUSSIAN_REFERENCE_NO_GRADE'))
   step('FINISHED '+st+' '+window)
   pd.DataFrame(rows).to_csv(dest/'matched_reference.csv',index=False)
 step('[3/6] Source graph and radius')
 excerpt=dest/'source_excerpt.txt';excerpt.write_text(SOURCE,encoding='utf-8')
 for name in ['hh_reading_graph_seedguard.py','hh_reading_radius.py']:
  p=subprocess.run([sys.executable,'-B',str(root/name),str(excerpt),'--root',str(dest),'--tag',TAG,'--seed','observation;transition;covariance'],cwd=root,capture_output=True,text=True,encoding='utf-8',errors='replace')
  (dest/(name+'.log')).write_bytes((p.stdout+'\n'+p.stderr).encode())
  if p.returncode:raise RuntimeError('Source process failed; fits preserved, notes unchanged')
 step('[4/6] Uncompiled TeX review source; canonical unchanged')
 src=root/'met/FIG24_STYLE20261109/candidate.tex';text=src.read_text(encoding='utf-8');anchor=r'\label{sec:s852}'
 if text.count(anchor)!=1:raise RuntimeError('Ambiguous TeX anchor; fits preserved')
 panel=approved['tex_staged/clock_contract_panel.tex'].decode()
 text=text.replace(anchor,anchor+'\n'+panel,1);(dest/'candidate.tex').write_bytes(text.encode())
 step('[5/6] Append current principal notes; no existing bytes replaced')
 reading='\n\n## CLOCK_COMPARE20261109 - source and reference model\nTriantafyllopoulos, K. (2021). Bayesian inference of state space models: Kalman filtering and beyond. Springer. Chapter 4 opening, printed p.111 (PDF p.123), distinguishes specification of design, transition and covariance components. Source graph/radius ran on a normalized excerpt; not a full-book claim. Fixed-phi inference conditions on the specified covariance; it is not a fit of all model components.\n'
 method='\n\n## CLOCK_COMPARE20261109 - matched-support lag reference\nRow and clock predictors share target timestamps, outcomes, legacy month-by-hour projection and unlagged-window exposure SD. Fixed hourly phi=0,.6,.9 are sensitivity specifications, not estimated values or model averaging. Proper prior: precision tau~Gamma(2,1); coefficients given tau~N(0,10000 I/tau). Gaussian stationary residuals propagate across actual elapsed hours. Shared support hashes are exported. Heavy tails, proxy calibration, missingness and cross-site errors remain unresolved; no causal or SUPPORTED/CONTRADICTED grade. Full multisource inference is not claimed. Candidate TeX is uncompiled and unpromoted.\n'
 if any(p.read_bytes()!=note_before[p] for p in notes):raise RuntimeError('Concurrent note edit; no append')
 for p,addition in zip(notes,[reading,method]):
  if b'## CLOCK_COMPARE20261109 ' not in note_before[p]:p.write_bytes(note_before[p]+addition.encode())
 status=dict(reference_fit=True,full_joint_model=False,canonical_changed=False,compiled=False,grade='WITHHELD',rows=len(rows))
 (dest/'status.json').write_text(json.dumps(status,indent=2),encoding='utf-8')
 paths=[p.relative_to(root).as_posix() for p in notes]+[p.relative_to(root).as_posix() for p in dest.rglob('*') if p.is_file()]
 (dest/'inventory.json').write_text(json.dumps([dict(path=p,sha256=sha((root/p).read_bytes())) for p in paths],indent=2),encoding='utf-8');paths.append((dest/'inventory.json').relative_to(root).as_posix())
 if publish:
  step('[6/6] Commit exact output paths; fetch and push without rebase')
  if txt('diff','--cached','--name-only'):raise RuntimeError('Concurrent staging; no commit')
  changed=set(txt('diff','--name-only').splitlines())
  if changed-set(p.relative_to(root).as_posix() for p in notes):raise RuntimeError('Other tracked edits; results preserved, no commit')
  for p in paths:git('add','-f','--',p)
  if set(txt('diff','--cached','--name-only').splitlines())-set(paths):raise RuntimeError('Unexpected staged paths')
  git('commit','-m','CLOCK_COMPARE20261109: matched-support Bayesian reference fits and direct notes');git('fetch','origin','main')
  subprocess.run(['git','merge-base','--is-ancestor','origin/main','HEAD'],cwd=root,check=True)
  git('push','origin','HEAD:main');status['published_commit']=txt('rev-parse','HEAD')
 else:step('[6/6] Publication not requested')
 print(json.dumps(status,indent=2),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--publish',action='store_true');a=p.parse_args();run(a.root,a.publish)
