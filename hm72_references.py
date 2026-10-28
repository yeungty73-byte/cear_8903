"""HM72: verified REAL citation, duplicate merges, and weight-law sensitivity."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys
import numpy as np
import pandas as pd
BASE=Path('met/hm72_references')
BEFORE='c3d056471ce2ef5d772fcb3463cfcb497820df8721f02fcbc87a346088708ecb'
AFTER='93d301eb5dbed5e9a9a259b842368d89a37ff75ef7a224c7ead6549d29dd2514'
PIN='573b1090aed42e4b578fc9e10c6d617d7abc7183'
URL='https://psequity.org/wp-content/uploads/2021/09/Report-to-Sapelo-Foundation-Savannahs-REAL-Taskforce-Final.pdf'
REAL=r'\bibitem{real2021hm71} Racial Equity and Leadership Task Force, \emph{Georgia Systemic Change Alliance Savannah Report}, submitted to the Mayor and City Council of Savannah, Georgia, 2021. [Online]. Available: \url{'+URL+r'}. Environmental Justice, printed pp.~57--60 (PDF pp.~29--31).'+'\n'
def sha(b):return hashlib.sha256(b).hexdigest()
def analyse(d):
 if d.duplicated(['tract','grade','pollutant']).any() or not np.isfinite(d[['population','weighted_concentration']]).all().all() or not d.population.gt(0).all():raise ValueError('Invalid statistics')
 tr=sorted(d.tract.unique());rows=[];previous=None
 for alpha in [.5,1.,2.]:
  rng=np.random.default_rng(57);W=rng.exponential(size=(40000,len(tr))) if alpha==1 else rng.gamma(alpha,size=(40000,len(tr)))
  for pol in ['no2','pm25']:
   x=d[d.pollutant==pol];A=x.pivot(index='tract',columns='grade',values='population').reindex(index=tr,columns=list('ABCD')).fillna(0).to_numpy();B=x.pivot(index='tract',columns='grade',values='weighted_concentration').reindex(index=tr,columns=list('ABCD')).fillna(0).to_numpy()
   if previous is not None and not np.allclose(A,previous):raise ValueError('Population support changed')
   previous=A;mu=(W@B)/(W@A)
   for comp,ids in [('AB',[0,1]),('ABC',[0,1,2]),('C',[2])]:
    ref=(W@B[:,ids].sum(1))/(W@A[:,ids].sum(1));z=100*(mu[:,3]/ref-1);lo,md,hi=np.quantile(z,[.025,.5,.975]);p=float((z>0).mean())
    rows.append(dict(alpha=alpha,pollutant=pol,comparator=comp,median_percent=md,lo95=lo,hi95=hi,pr_positive=p,mcse=np.sqrt(p*(1-p)/len(z)),draws=len(z),status='REWEIGHTING_LAW_SENSITIVITY_NOT_SPATIAL_CALIBRATION'))
 return pd.DataFrame(rows)
def panel(S):
 t=r"""% HM72_SENSITIVITY_BEGIN
\begin{derivation}{Proxy validity and reweighting sensitivity}
\dgoal{Retain the historical classification while distinguishing a proxy from a treatment and testing the weight-law dependence of the reported contrast.}
\dlw{\textsc{Reading.} Discriminatory lending preceded HOLC maps; the maps record and helped institutionalize a broader discriminatory system.}{Mujahid et al. defend their utility as a proxy while encouraging other historical measures \cite{mujahid2022holc}. The D-versus-other-rated comparison is not discrimination versus its absence.}
\dlw{\textsc{Sensitivity.} Replace shared $\operatorname{Exp}(1)$ weights by shared $W_i\sim\operatorname{Gamma}(\alpha,1)$, shape and rate, with $\alpha\in\{0.5,1,2\}$.}{Normalized weights follow $\operatorname{Dirichlet}(\alpha,\ldots,\alpha)$. The baseline remains $\alpha=1$; other concentrations stress the reweighting law and are not alternative spatial calibrations.}
\dlw{\textsc{Rule.} Retain both pollutants and all three comparator definitions; change only the weight concentration.}{40,000 draws per concentration, seed 57; medians and intervals below concern the fixed prediction surface. No concentration is selected for yielding a preferred sign.}
\dlw{\textsc{Result.} The NO$_2$ D-versus-A-through-C median stays near 7.34\%, but its positive mass falls to 0.9461 at $\alpha=0.5$.}{That concentration crosses the numerical 0.95 threshold without changing the approximate magnitude. D-versus-A-and-B retains positive mass at least 0.99945 across this stress range.}
\dlw{\textsc{Restriction.} Stable medians do not establish stable uncertainty or validated inference.}{Prediction error, spatial dependence and historical exposure measurement remain open. The table reports conditional sensitivity, not an admitted policy or health verdict.}
\end{derivation}
\begin{table*}[tp]\centering\footnotesize
\caption{Reweighting-law sensitivity of the HOLC-D versus A-through-C relative contrast. Object: the fixed 2010 modeled surface. Comparison: shared Gamma weights at three concentrations, with baseline $\alpha=1$ retained. Rule: report both pollutants and do not treat concentration as a spatial-dependence correction. Judgement: the NO$_2$ median is stable but the 0.95 positive-mass threshold is not; PM$_{2.5}$ remains unresolved across these concentrations. \tabback{sec:policy71}{Historical policy and exposure}}\label{tab:weights72}
\stripesmetx\begin{tabular}{@{}lrrrr@{}}\toprule
\headrow Pollutant & $\alpha$ & Median (\%) & 95\% interval (\%) & Positive mass\\\midrule
"""
 for q in S[S.comparator=='ABC'].sort_values(['pollutant','alpha']).itertuples():
  pol=r'NO$_2$' if q.pollutant=='no2' else r'PM$_{2.5}$';t+=f'{pol} & {q.alpha:g} & {q.median_percent:.2f} & [{q.lo95:.2f},{q.hi95:.2f}] & {q.pr_positive:.6f} '+r'\\'+'\n'
 return t+r'\bottomrule\end{tabular}\end{table*}'+'\n% HM72_SENSITIVITY_END\n'
def redirect(t):
 m={'noelke2022hm71':'noelke2022','keber2008hm71':'keber2008'}
 return re.sub(r'(\\cite(?:\[[^\]]*\])*\{)([^}]+)(\})',lambda x:x[1]+','.join(m.get(k.strip(),k.strip()) for k in x[2].split(','))+x[3],t)
def patch(t,body,S):
 if sha(t.encode())==AFTER:return t,body
 if sha(t.encode())!=BEFORE:raise ValueError('Canonical source changed;refuse overwrite')
 if t.count(body)!=1:raise ValueError('Section template does not match')
 old='Judgement: the conditional NO$_2$ contrast is positive against A-and-B and A-through-C, but not C; PM$_{2.5}$ does not show the same pattern.'
 new=r'Judgement: under the baseline weight law, the NO$_2$ contrast is positive against A-and-B and A-through-C, but not C; PM$_{2.5}$ does not show the same pattern. Weight-law sensitivity is reported in \tabref{tab:weights72}.'
 b=redirect(body).replace(old,new,1).replace(r'\lead{Community priorities and attribution.}',panel(S)+'\n'+r'\lead{Community priorities and attribution.}',1);t=t.replace(body,b,1)
 for k in ['noelke2022hm71','keber2008hm71']:
  t,n=re.subn(r'\\bibitem\{'+k+r'\}[^\n]*\n','',t)
  if n!=1:raise ValueError('Duplicate reference mismatch')
 t,n=re.subn(r'\\bibitem\{real2021hm71\}[^\n]*\n',lambda m:REAL,t)
 if n!=1:raise ValueError('REAL reference mismatch')
 t=redirect(t).replace(r'\begin{thebibliography}{999}',r'\begin{thebibliography}{999}'+'\n% HM72 bibliography layout\n'+r'\raggedright',1)
 if sha(t.encode())!=AFTER:raise ValueError('Candidate differs from native-tested source')
 return t,b
READING='\n## HM72 bibliographic identity and HOLC proxy reading\n\nRead text_lit/extracts/HM67/mujahid2022holc.txt,blob75aae374599503faa9a78acf78805f61e443baed,and raw extraction858a14d437cd4aa2f725465dae09f179fc2ac8c6. HOLC maps proxy a broader discriminatory system;discriminatory lending predates the maps. Read REAL PDF cover,purpose and introduction:group author Racial Equity and Leadership Task Force;cover title Georgia Systemic Change Alliance Savannah Report;submitted to Mayor and City Council. Sapelo is funder and report recipient;PSE provides technical assistance. Do not invent a dual-edition distinction or infer publisher from recipient. Year2021 is supported;September creation metadata is not treated as a publication date. User-supplied URL retained as locator;live URL availability not independently checked. Merge duplicate Noelke and Keber entries introduced by HM71;preserve pinpoint citations.\n'
METHOD='\n## HM72 weight concentration and reference correction\n\nFixed27-tract2010surface;shared40000Gamma(alpha,1) weights at alpha0.5,1,2,seed57. Alpha1 reproduces HM71. Other concentrations are weight-law stress tests,not alternative spatial calibration or evidence that assumptions pass. NO2 D-ABC median remains near7.34percent but positive mass is0.9461 at alpha0.5;report beside baseline0.9829. All pollutants and AB,ABC,C comparators retained. Native canonical source restored and verified against HM71 SHA256before patch. References137to135;zero undefined citation keys. Ragged-right scope limited to bibliography to address three URL underfull lines and one1.18205pt overfull line. Microtype footnote-patch warning is a pre-existing integration warning:retain for source checkpoint,inspect footnote typography before release;do not suppress globally. New compilation,warning dispositions and visual QA remain distinct gates.\n'
def call(cmd,name):
 with (BASE/name).open('w',encoding='utf-8') as f:return subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode

def main(a):
 if not Path('.git').is_dir():raise ValueError('Run from canonical repository')
 if a.publish and not a.build:raise ValueError('--publish requires --build')
 BASE.mkdir(parents=True,exist_ok=True);(BASE/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}',encoding='utf-8')
 p=Path('met/hm43_support/tract_grade_sufficient_statistics.csv');b=p.read_text(encoding='utf-8').encode()
 if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!=PIN:raise ValueError('Input statistics changed')
 S=analyse(pd.read_csv(p,dtype={'tract':str}));S.to_csv(BASE/'sensitivity.csv',index=False)
 source='text_lit/extracts/HM67/mujahid2022holc.txt'
 for tool in ['graph','radius']:
  args=[sys.executable,'hh_reading_'+tool+'.py',source,'--root',str(BASE),'--tag','HM72','--seed','redlining;housing discrimination;HOLC maps;proxy;exposure']
  args+=['--klocal','20','--maxdf','1.0','--top-edges','100000'] if tool=='graph' else ['--cover','1.0','--maxpar','12']
  if call(args,tool+'.log'):raise RuntimeError('Reading failed')
 f=Path('hh_preliminary_analysis.tex');t=f.read_text(encoding='utf-8');bp=Path('hm71_policy_section.tex');body=bp.read_text(encoding='utf-8');new,nb=patch(t,body,S)
 keys=re.findall(r'\\bibitem\{([^}]+)\}',new);used={k.strip() for g in re.findall(r'\\cite(?:\[[^\]]*\])*\{([^}]+)\}',new) for k in g.split(',')}
 if len(keys)!=135 or len(set(keys))!=135 or used-set(keys):raise ValueError('Citation audit failed')
 plans=[]
 for kind,n in [('READING',READING),('METHOD',METHOD)]:
  p=Path('literature')/(kind+'_NOTES_v1.md');s=p.read_text(encoding='utf-8')
  if '## HM72 ' in s:
   if n.strip() not in s:raise ValueError('Note collision')
  else:plans.append((p,n))
 backup=Path('.git/hm72_backup');backup.mkdir(exist_ok=True)
 for p,v in [(f,new),(bp,nb),(Path('hm71_policy_bib.tex'),REAL)]:
  raw=p.read_bytes();b=backup/(p.name+'.'+sha(raw))
  if not b.exists():b.write_bytes(raw)
  p.write_bytes(v.encode())
 for p,n in plans:
  with p.open('a',encoding='utf-8',newline='\n') as stream:stream.write(n)
 receipt=dict(status='SOURCE_UPDATED',source_sha256=AFTER,references=135,compiled=False,visual_QA=False,mirror=False)
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if a.build:
  for i in [1,2]:
   if call([sys.executable,'hh_tex_hygiene.py','--dry'],f'hygiene{i}.txt'):raise RuntimeError('Hygiene failed')
   import hh_tex_hygiene as hygiene
   if hygiene.run(f.read_text(encoding='utf-8'))[0]!=new:raise ValueError('Hygiene requires additional edits')
   rc=call(['pdflatex','-halt-on-error','-interaction=nonstopmode',str(f)],f'compile{i}.txt')
   log=f.with_suffix('.log').read_text(encoding='utf-8',errors='replace');lines=new.splitlines();contexts=[]
   for m in re.finditer(r'(?m)^.*(?:Warning:|Overfull|Underfull|^!).*(?:\n[^\n]*){0,4}',log):
    chunk=m[0];contexts.append(chunk)
    for n in set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',chunk))):contexts.append('\n'.join(f'{j+1}: {lines[j]}' for j in range(max(0,n-3),min(len(lines),n+2))))
   (BASE/f'warning_context{i}.txt').write_text('\n\n'.join(contexts),encoding='utf-8')
   if rc:raise RuntimeError('Compile failed;inspect saved log')
  if re.search(r'undefined|multiply defined',log,re.I):raise ValueError('Reference resolution failed')
  pdf=f.with_suffix('.pdf')
  if not pdf.exists() or not pdf.stat().st_size:raise ValueError('No PDF')
  receipt.update(status='COMPILED_VISUAL_QA_PENDING',compiled=True,pdf_sha256=sha(pdf.read_bytes()),warning_review_pending=bool(contexts))
  (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(S.to_string(index=False));print(json.dumps(receipt,indent=2))
 if a.publish:
  files=['hm72_references.py','hh_preliminary_analysis.tex','hm71_policy_section.tex','hm71_policy_bib.tex',str(BASE),'literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']
  subprocess.run(['git','add','-f','--',*files],check=True);rc=subprocess.run(['git','diff','--cached','--quiet','--',*files]).returncode
  if rc not in [0,1]:raise RuntimeError('git diff failed')
  if rc:subprocess.run(['git','commit','--only','-m','HM72 verified references,deduplication and weight-law sensitivity;source checkpoint','--',*files],check=True)
  subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True);subprocess.run(['git','push','origin','main'],check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--build',action='store_true');p.add_argument('--publish',action='store_true');main(p.parse_args())
