"""Summarize completed CLOCK_SOURCE results and build an additive review candidate."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys
import numpy as np,pandas as pd
TAG='CLOCK_RESULTS20261109'
def main(a):
 root=Path(a.root).resolve();pkg=Path(__file__).resolve().parent;dest=root/'met'/TAG
 def git(*args):return subprocess.check_output(['git',*args],cwd=root,text=True).strip()
 if dest.exists():raise RuntimeError('Existing results review; preserve it')
 if a.publish and (git('branch','--show-current')!='main' or git('status','--porcelain','--untracked-files=no')):raise RuntimeError('Publication requires clean tracked main')
 src=root/'met/CLOCK_SOURCE20261109';D=pd.concat([pd.read_csv(src/f'reference_{s}_all.csv') for s in [510107,510129]],ignore_index=True)
 keys=['station','window','site','lag_h','phi'];r=D[D.method.eq('row')];c=D[D.method.eq('clock')]
 P=r.merge(c,on=keys,suffixes=('_row','_clock'),validate='one_to_one')
 if len(P)!=54:raise ValueError('Expected 54 all-window comparisons')
 for v in ['n','support_sha256','dose_scale']:
  if not P[v+'_row'].equals(P[v+'_clock']):raise ValueError('Unmatched '+v)
 P['difference_of_means']=P.beta_mean_clock-P.beta_mean_row
 B=pd.concat([pd.read_csv(src/f'baseline_{s}_all.csv') for s in [510107,510129]],ignore_index=True);B=B[B.method.eq('row')][keys+['beta_mean']].rename(columns={'beta_mean':'baseline_row_mean'})
 P=P.merge(B,on=keys,validate='one_to_one');P['support_sensitivity']=P.beta_mean_row-P.baseline_row_mean;P['total_change']=P.beta_mean_clock-P.baseline_row_mean
 if not np.allclose(P.total_change,P.support_sensitivity+P.difference_of_means):raise ValueError('Decomposition failed')
 dest.mkdir(parents=True);P.to_csv(dest/'paired_sensitivity.csv',index=False)
 (dest/'runner_source.py').write_bytes(Path(__file__).read_bytes())
 source=dest/'source_excerpt.txt';source.write_bytes((pkg/'source_excerpt.txt').read_bytes())
 print('SOURCE GRAPH AND RADIUS',flush=True)
 for tool in ['hh_reading_graph_seedguard.py','hh_reading_radius.py']:
  p=subprocess.run([sys.executable,'-B',str(root/tool),str(source),'--root',str(dest),'--tag',TAG,'--seed','independence;variance;forecast'],cwd=root,capture_output=True,text=True,encoding='utf-8',errors='replace')
  (dest/(tool+'.log')).write_bytes((p.stdout+'\n'+p.stderr).encode())
  if p.returncode:raise RuntimeError('Source examination failed; numerical results preserved')
 text=(src/'candidate.tex').read_text(encoding='utf-8');anchor=r'\label{dr:source_domain_clock}'
 if text.count(anchor)!=1:raise ValueError('Ambiguous source-domain panel')
 end=text.index(r'\end{derivation}',text.index(anchor))+len(r'\end{derivation}')
 addition=(pkg/'clock_source_results_panel.tex').read_text(encoding='utf-8');text=text[:end]+'\n'+addition+text[end:]
 candidate=dest/'candidate.tex';candidate.write_bytes(text.encode())
 sys.path.insert(0,str(root));import hh_tex_hygiene as h
 compiled=False
 if a.compile:
  for i in [1,2]:
   print('HYGIENE AND XELATEX',i,flush=True);_,aa,bb,cc,rr=h.run(text);h.report(aa,bb,cc,rr,fp=str(dest/f'hygiene_{i}.md'))
   p=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-output-directory='+dest.as_posix(),candidate.as_posix()],cwd=root,capture_output=True,text=True,encoding='utf-8',errors='replace')
   output=p.stdout+'\n'+p.stderr;(dest/f'compile_{i}.txt').write_bytes(output.encode())
   if p.returncode:print(output[-12000:],flush=True);raise RuntimeError('Compile failed; no note appends or promotion')
  compiled=True
 touched=[]
 for n,app in [('READING_NOTES_v1.md','READING_APPEND_CLOCK_RESULTS.md'),('METHOD_NOTES_v1.md','METHOD_APPEND_CLOCK_RESULTS.md')]:
  p=root/'literature'/n;b=p.read_bytes()
  if b'## CLOCK_SOURCE_RESULTS20261109 ' not in b:p.write_bytes(b+(pkg/app).read_bytes())
  touched.append(p)
 status=dict(comparisons=54,compiled=compiled,canonical_changed=False,visual_qa=False,new_fit=False,grade='WITHHELD')
 (dest/'status.json').write_text(json.dumps(status,indent=2),encoding='utf-8')
 files=touched+[p for p in dest.rglob('*') if p.is_file()]
 (dest/'inventory.json').write_text(json.dumps([dict(path=p.relative_to(root).as_posix(),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in files],indent=2),encoding='utf-8');files.append(dest/'inventory.json')
 if a.publish:
  if git('diff','--cached','--name-only'):raise RuntimeError('Concurrent staged changes')
  paths=[p.relative_to(root).as_posix() for p in files]
  for p in paths:git('add','-f','--',p)
  if set(git('diff','--cached','--name-only').splitlines())-set(paths):raise RuntimeError('Unexpected staging')
  git('commit','-m','CLOCK_RESULTS: source-time sensitivity and additive manuscript results');git('fetch','origin','main')
  subprocess.run(['git','merge-base','--is-ancestor','origin/main','HEAD'],cwd=root,check=True);git('push','origin','HEAD:main');status['commit']=git('rev-parse','HEAD')
 print(json.dumps(status,indent=2),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--compile',action='store_true');p.add_argument('--publish',action='store_true');main(p.parse_args())
