"""HM71: evidence-led policy section, comparator sensitivity, guarded TeX integration."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,subprocess,sys
import numpy as np
import pandas as pd
BASE=Path('met/hm71_manuscript')
PIN='573b1090aed42e4b578fc9e10c6d617d7abc7183'
ANCHOR=r'\mappedsubsection{8.6\ \ Environmental-justice decision}{8.6 --- Environmental-justice decision}\label{sec:s86}'
OLD=r'Because the redlining and zoning lineage of the corridor is treated in a companion review, it enters here through two quantities only, who bears $\ell_{\mathrm R}$ and where the receptors stand (Fig.~\ref{fig:map});'
NEW=r'Because historical policy, exposure and infrastructure concern different quantities, their connection is examined in \secref{sec:policy71}{Historical policy and exposure}, alongside who bears $\ell_{\mathrm R}$ and where the receptors stand (Fig.~\ref{fig:map});'
def sha(b):return hashlib.sha256(b).hexdigest()
def analyse(d):
 if d.duplicated(['tract','grade','pollutant']).any():raise ValueError('Duplicate statistics')
 if not np.isfinite(d[['population','weighted_concentration']]).all().all() or not d.population.gt(0).all():raise ValueError('Invalid weights')
 tracts=sorted(d.tract.unique());W=np.random.default_rng(57).exponential(size=(40000,len(tracts)));rows=[];omits=[];first=None
 for pol in ['no2','pm25']:
  x=d[d.pollutant==pol];A=x.pivot(index='tract',columns='grade',values='population').reindex(index=tracts,columns=list('ABCD')).fillna(0).to_numpy();B=x.pivot(index='tract',columns='grade',values='weighted_concentration').reindex(index=tracts,columns=list('ABCD')).fillna(0).to_numpy()
  if first is None:first=A.copy()
  elif not np.allclose(A,first):raise ValueError('Different population supports')
  mu=(W@B)/(W@A)
  for comp,idx in [('AB',[0,1]),('ABC',[0,1,2]),('C',[2])]:
   base=(W@B[:,idx].sum(1))/(W@A[:,idx].sum(1));v=100*(mu[:,3]/base-1);lo,md,hi=np.quantile(v,[.025,.5,.975])
   rows.append(dict(pollutant=pol,comparator=comp,median_percent=md,lo95=lo,hi95=hi,pr_positive=float((v>0).mean()),status='CONDITIONAL_CHECKS_NOT_DISCHARGED'))
   for i,tr in enumerate(tracts):
    a=A.sum(0)-A[i];b=B.sum(0)-B[i];omits.append(dict(pollutant=pol,comparator=comp,omitted_tract=tr,difference=b[3]/a[3]-b[idx].sum()/a[idx].sum()))
 return pd.DataFrame(rows),pd.DataFrame(omits)
def patch(t,body,bib):
 payload='% HM71_BEGIN\n'+body+'% HM71_END\n'
 if '% HM71_BEGIN' in t:
  if payload not in t or bib not in t or NEW not in t:raise ValueError('HM71 collision')
  return t
 if t.count(ANCHOR)!=1 or t.count(OLD)!=1 or t.count(r'\end{thebibliography}')!=1:raise ValueError('Manuscript anchors changed')
 if any(k in t for k in ['noelke2022hm71','real2021hm71','keber2008hm71','sec:policy71']):raise ValueError('Citation or label collision')
 return t.replace(OLD,NEW,1).replace(ANCHOR,ANCHOR+'\n'+payload,1).replace(r'\end{thebibliography}',bib+r'\end{thebibliography}',1)
def command(args,name):
 with (BASE/name).open('w',encoding='utf-8') as f:p=subprocess.run(args,stdout=f,stderr=subprocess.STDOUT)
 return p.returncode
READING='\n## HM71 policy and community evidence\n\nRead REAL2021 printed57-60:McClain is EJ committee convener and approach designer;recommendations are committee positions,not private instructions or endorsement. Read Keber2008 printed37,45-46,121-122:paving,drainage interventions,protective rezoning and resident participation;no current service shortage inferred. Read Noelke et al2022,DOI10.1371/journal.pone.0267606,especially pp2-8,19:geographical support and classification are not causal identification. Correct the misleading2021 filename in citations,not by renaming source files. Native hash-verified graph runtime53d8e708248252890b7e5feea364a5c6a5b07889 ran on REAL EJ excerpt and full Noelke text;44nodes214edges and41nodes420edges respectively. Inverse-PMI radius page selection retained whole pages rather than greedy paragraph selection.\n'
METHOD='\n## HM71 manuscript integration and comparator sensitivity\n\nShared40000Exp(1) tract weights,seed57,27tracts,fixed2010prediction surface. Report D versus AB,ABC and C for both pollutants,relative percent contrasts and leave-one-tract-out point diagnostics. Reproduce native medians before TeX insertion. Do not treat population weights as observations or infer zoning,connector,individual health or current infrastructure effects. Spatial dependence,prediction error,selection and boundary error remain unresolved;no admitted causal verdict. Native source snapshot patched and references checked;canonical source requires guarded local application. Source-only publishing is permitted after successful compilation;PDF visual QA and every warning disposition remain pending and no Dropbox mirror is performed.\n'
def main(a):
 if a.build and not a.apply:raise ValueError('--build requires --apply')
 if a.publish and not a.build:raise ValueError('--publish requires --build')
 if not Path('.git').is_dir():raise ValueError('Run from canonical repository')
 BASE.mkdir(parents=True,exist_ok=True);(BASE/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}',encoding='utf-8')
 p=Path('met/hm43_support/tract_grade_sufficient_statistics.csv');b=p.read_text(encoding='utf-8').encode()
 if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!=PIN:raise ValueError('Statistics changed')
 R,J=analyse(pd.read_csv(p,dtype={'tract':str}));expected=[12.786659,7.337974,-.294169,.830163,-.137028,-1.622104]
 if not np.allclose(R.median_percent,expected,atol=1e-5,rtol=0):raise ValueError('Native results not reproduced')
 R.to_csv(BASE/'relative_disparity.csv',index=False);J.to_csv(BASE/'tract_omissions.csv',index=False)
 for slug,seed in [('noelke2022','redlining;classification;unrated;health;predictive validity'),('keber2008','zoning;housing;drainage;sidewalk;community')]:
  source='text_lit/extracts/HM67/'+slug+'.txt'
  for tool in ['graph','radius']:
   args=[sys.executable,'hh_reading_'+tool+'.py',source,'--root',str(BASE),'--tag','HM71','--seed',seed]
   args+=['--klocal','30','--maxdf','0.85','--top-edges','100000'] if tool=='graph' else ['--cover','1.0','--maxpar','12']
   if command(args,slug+'_'+tool+'.log'):raise RuntimeError('Reading failed:'+slug+tool)
 f=Path('hh_preliminary_analysis.tex');raw=f.read_bytes();t=raw.decode('utf-8').replace('\r\n','\n');body=Path('hm71_policy_section.tex').read_text(encoding='utf-8');bib=Path('hm71_policy_bib.tex').read_text(encoding='utf-8');candidate=patch(t,body,bib)
 plans=[]
 for kind,n in [('READING',READING),('METHOD',METHOD)]:
  p=Path('literature')/(kind+'_NOTES_v1.md');s=p.read_text(encoding='utf-8')
  if '## HM71 ' in s:
   if n.strip() not in s:raise ValueError('Note collision')
  else:plans.append((p,n))
 if a.apply:
  backup=Path('.git/hm71_backup');backup.mkdir(exist_ok=True);bp=backup/(sha(raw)+'.tex')
  if not bp.exists():bp.write_bytes(raw)
  f.write_bytes(candidate.replace('\n','\r\n' if b'\r\n' in raw else '\n').encode())
  for p,n in plans:
   with p.open('a',encoding='utf-8',newline='\n') as stream:stream.write(n)
 receipt=dict(status='ANALYSED_AND_PATCH_PREPARED',input_blob=PIN,applied=a.apply,compiled=False,visual_QA=False,warning_review_pending=True,mirror=False)
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if a.build:
  for i in [1,2]:
   if command([sys.executable,'hh_tex_hygiene.py','--dry'],f'hygiene{i}.txt'):raise RuntimeError('Hygiene command failed')
   spec=importlib.util.spec_from_file_location('hyg','hh_tex_hygiene.py');hyg=importlib.util.module_from_spec(spec);spec.loader.exec_module(hyg)
   now=f.read_text(encoding='utf-8');clean,*_=hyg.run(now)
   if clean!=now:raise ValueError('Hygiene requests additional edits;review before compiling')
   rc=command(['pdflatex','-halt-on-error','-interaction=nonstopmode',str(f)],f'compile{i}.txt')
   log=f.with_suffix('.log').read_text(encoding='utf-8',errors='replace');lines=now.splitlines();contexts=[]
   for m in re.finditer(r'(?m)^.*(?:Warning:|Overfull|Underfull|^!).*(?:\n[^\n]*){0,4}',log):
    block=m[0];contexts.append(block)
    for n in set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',block))):contexts.append('\n'.join(f'{j+1}: {lines[j]}' for j in range(max(0,n-3),min(len(lines),n+2))))
   (BASE/f'warning_context{i}.txt').write_text('\n\n'.join(contexts),encoding='utf-8')
   if rc:raise RuntimeError('Compilation failed;see saved log and warning contexts')
  pdf=f.with_suffix('.pdf')
  if not pdf.exists() or not pdf.stat().st_size:raise ValueError('No compiled PDF')
  receipt.update(status='SOURCE_COMPILED_VISUAL_QA_PENDING',compiled=True,pdf_sha256=sha(pdf.read_bytes()),source_sha256=sha(f.read_bytes()))
  (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(R.to_string(index=False));print(json.dumps(receipt,indent=2))
 if a.publish:
  files=['hm71_manuscript.py','hm71_policy_section.tex','hm71_policy_bib.tex','hh_preliminary_analysis.tex',str(BASE),'literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']
  subprocess.run(['git','add','-f','--',*files],check=True)
  rc=subprocess.run(['git','diff','--cached','--quiet','--',*files]).returncode
  if rc not in [0,1]:raise RuntimeError('git diff failed')
  if rc:subprocess.run(['git','commit','--only','-m','HM71 policy,community priorities and comparator-explicit disparity;source checkpoint','--',*files],check=True)
  subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True);subprocess.run(['git','push','origin','main'],check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--apply',action='store_true');p.add_argument('--build',action='store_true');p.add_argument('--publish',action='store_true');main(p.parse_args())
