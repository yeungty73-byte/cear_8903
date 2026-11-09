"""REDO20261109B: native-tested support audit and direct principal-note appends.
No sampler fit. --publish commits only this audit and the two principal notes.
"""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path
import numpy as np
import pandas as pd
TAG='REDO20261109B'
R='\n\n## REDO20261109B - Boybeyi source correction\nBoybeyi, Z. (Ed.). (2000). Mesoscale atmospheric dispersion. WIT Press. PDF p.56, retrieved from the HN28 radius output, discusses nonstationarity and cases where even three or four hours do not give a stable sample. It does not justify a universal hourly floor or 168-hour bootstrap blocks. This amends HN-R27(ii); averaging and resampling need separate empirical justification. Graph/radius outputs and source hashes accompany this append. Full-note parsing is navigation, not revalidation of every historical inference. HN-R26 already records heavy tails and concavity. No new literature acquisition claimed.\n'
M='\n\n## REDO20261109B - history used in support reconciliation\nHN-M19 shelved the confounded AR-CP prototype; do not treat it as a validated tensor posterior. HN-M76/M87 preserve T09/R07 and require R04/R09 predictive comparators. HN-M88 keeps the current baseline compile unresolved. AO/AP screen SO2 and counts; AP.2 audits monthly contrasts, not annual bars; AQ corrects the longer-block shortcut.\nThis run reconciles all sector cells in the two published summary CSVs. Feasible integer missing counts are enumerated under an explicit four-decimal rounding assumption. The generated support_audit.csv is authoritative for this run; violations block pooling pending timestamp/filter reconciliation. This reproduces and sharpens R11, not a new pollution effect. No posterior upgrade, raw-data refit, TeX compile or visual QA is claimed. Direct append preserves all prior bytes; a repeated marker is skipped.\n'
def run(a):
 root=Path(a.root).resolve(); d=root/'met'/TAG
 def git(*args): return subprocess.check_output(['git',*args],cwd=root,text=True).strip()
 def sha(b): return hashlib.sha256(b).hexdigest()
 files=[root/'literature'/n for n in ['READING_NOTES_v1.md','METHOD_NOTES_v1.md']]
 old={p:p.read_bytes() for p in files}
 if d.exists(): raise RuntimeError('Audit exists; preserve it, do not overwrite')
 if a.publish:
  if not a.append or git('branch','--show-current')!='main': raise RuntimeError('Publication requires --append on main')
  if git('status','--porcelain','--untracked-files=no'): raise RuntimeError('Tracked changes: preserve/reconcile before publication')
  for state in ['rebase-merge','rebase-apply','MERGE_HEAD','CHERRY_PICK_HEAD']:
   if (root/git('rev-parse','--git-path',state)).exists(): raise RuntimeError('Git operation in progress')
 d.mkdir(parents=True); headings=[]; sources=[]
 for k,p in enumerate(sorted(set(files+list((root/'literature').glob('*NOTES*.md'))))):
  raw=p.read_bytes(); text=raw.decode('utf-8-sig'); rel=p.relative_to(root).as_posix()
  sources.append(dict(path=rel,bytes=len(raw),sha256=sha(raw)))
  headings.extend(dict(path=rel,line=i,heading=s) for i,s in enumerate(text.splitlines(),1) if re.match(r'^#{1,6}\s',s))
  f=d/'chunks'/str(k);f.mkdir(parents=True)
  for j,start in enumerate(range(0,len(text),16000)): (f/f'{j:04d}.txt').write_text(text[start:start+16000],encoding='utf-8')
 pd.DataFrame(headings).to_csv(d/'headings.csv',index=False);pd.DataFrame(sources).to_csv(d/'note_sources.csv',index=False)
 mp=root/'met/hh_missing_by_sector_v1.csv';sp=root/'met/hh_increment_by_stability_v1.csv'
 missing=pd.read_csv(mp); strata=pd.read_csv(sp,comment='#')
 strata['site']=strata.site.map({'og':'ogeecheeton','hh':'hudson','wv':'woodville'})
 if strata.site.isna().any() or missing.duplicated(['site','win','fromport']).any(): raise ValueError('Invalid support keys')
 sums=strata.groupby(['site','window'])[['port_h','other_h']].sum(); rows=[]
 for r in missing.itertuples():
  n=int(r.hours)
  if n<=0 or not 0<=r.share_missing<=1: raise ValueError('Invalid support count')
  m=np.arange(n+1); m=m[np.abs(m/n-r.share_missing)<=.0000500001]
  if not len(m): raise ValueError('Rounding assumption inconsistent')
  available=n-m; v=int(sums.loc[(r.site,r.win),'port_h' if r.fromport else 'other_h'])
  rows.append(dict(site=r.site,window=r.win,fromport=bool(r.fromport),hours=n,available_min=int(available.min()),available_max=int(available.max()),strata_hours=v,exceeds_total=v>n,exceeds_available=v>available.max()))
 audit=pd.DataFrame(rows);audit.to_csv(d/'support_audit.csv',index=False)
 src=root/'met/HN_reading_HN28/boybeyi2000_mesoscale__HN28_radius_v1.md'
 body=src.read_text(encoding='utf-8-sig'); hit=re.search(r'## p\.56[^\n]*\n(.*?)(?=\n## |\Z)',body,re.S)
 if not hit: raise ValueError('Expected source passage absent')
 excerpt=d/'boybeyi_p56.txt';excerpt.write_text('=== p.56 ===\n'+hit[1].strip()+'\n',encoding='utf-8')
 for tool in [a.graph,'hh_reading_radius.py']:
  args=[sys.executable,str(root/tool),str(excerpt),'--root',str(d),'--tag',TAG,'--seed','nonstationarity;averaging;time']
  p=subprocess.run(args,cwd=root,capture_output=True,text=True,encoding='utf-8',errors='replace')
  (d/(Path(tool).stem+'.log')).write_text(p.stdout+'\n'+p.stderr,encoding='utf-8')
  if p.returncode: raise RuntimeError(tool+' failed; notes unchanged')
 if a.append:
  if any(p.read_bytes()!=old[p] for p in files): raise RuntimeError('Concurrent note edit')
  for p,addition in zip(files,[R,M]):
   if ('## '+TAG+' ').encode() not in old[p]: p.write_bytes(old[p]+addition.encode())
 report=dict(cells=len(rows),exceeds_total=int(audit.exceeds_total.sum()),exceeds_available=int(audit.exceeds_available.sum()),note_files=len(sources),headings=len(headings),notes_appended=a.append,inputs={p.relative_to(root).as_posix():sha(p.read_bytes()) for p in [mp,sp,src,root/a.graph,root/'hh_reading_radius.py']})
 (d/'execution.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
 targets=files+sorted(p for p in d.rglob('*') if p.is_file())
 pd.DataFrame([dict(path=p.relative_to(root).as_posix(),sha256=sha(p.read_bytes())) for p in targets]).to_csv(d/'inventory.csv',index=False)
 if a.publish:
  if git('diff','--cached','--name-only'): raise RuntimeError('Concurrent staging; no commit')
  paths=[p.relative_to(root).as_posix() for p in targets]+[(d/'inventory.csv').relative_to(root).as_posix()]
  for path in paths: git('add','-f','--',path)
  if set(git('diff','--cached','--name-only').splitlines())-set(paths): raise RuntimeError('Unexpected staged files')
  git('commit','-m',TAG+': principal-note appends and support reconciliation');git('fetch','origin','main')
  subprocess.run(['git','merge-base','--is-ancestor','origin/main','HEAD'],cwd=root,check=True)
  git('push','origin','HEAD:main');report['published_commit']=git('rev-parse','HEAD')
 print(json.dumps(report,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--graph',default='hh_reading_graph.py');p.add_argument('--append',action='store_true');p.add_argument('--publish',action='store_true');run(p.parse_args())
