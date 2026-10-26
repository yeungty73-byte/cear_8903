"""HM54: integrate native styling after HM53; no model refit or Dropbox release."""
from pathlib import Path
import argparse,difflib,hashlib,importlib.util,json,re,subprocess,sys
BASE=Path('met/hm54_style')
ORIGINAL='1fa5b1dfe6b4205add0843e8772902f7124a939f612b1bb1e9d5854d96ce6992'
PRIOR='3c3b9bc9313210ea72c1e47f012389bb9d5fa430818aa5f41ba38e064c8b430f'
AFTER='e432380391c6af86bb07be007bab837d9fc872fb1d04f846d8c2a3cfd6902844'
SPEC_SHA='81d73ed2472cb4a052263836b095ad76b84e70bd33b66d6a88012f783ecc5232'
READING='\n## HM54 style integration: empirical measures\n\nContinues the preceding native style preparation: selected Rubin repository-aid paragraphs pp.1-2, graph15 nodes and8 PMI edges,radius1.930. The probability-weight paragraph and its preceding assumptions paragraph were inspected. This is not an original-transcription verification or new whole-corpus run. The empirical-measure formulation re-expresses the existing paired block functional; it does not introduce a Dirichlet-process estimator. The preparation fixture matched the two formulations across1000 draws and7 strata to1.78e-15.\n'
METHOD='\n## HM54 integration after concurrent HM53\n\nHM53 commit a5d59272 was inspected, and its target3c3b9bc9313210ea72c1e47f012389bb9d5fa430818aa5f41ba38e064c8b430f was reproduced exactly. HM54 applies only after that target, preserving weekly and SO2 interpretation repairs and the new figure reference. No concurrent file is overwritten. The earlier HM52-based style candidate is superseded.\n\nReuse native derivation and table macros; preserve21 numerical weather rows, existing labels, bibliography and figure references. Add measure-theoretic numbered steps, table captions and links, consistent striping, header bands and row spacing; separate the long parking cell and decision paragraph into derivations. No model refit. Preparatory palette checks:ink/sand13.80,navy/sand7.54,rust/sand5.17. Full-source tests, dependency and target hashes, repeat application, and changed-source refusal are distinct from compilation and visual QA. The microtype warning remains unsuppressed; no Dropbox mirror.\n'
def norm(b):return b.decode('utf-8').replace('\r\n','\n')
def sha(t):return hashlib.sha256(t.encode()).hexdigest()
def panel(title,label,goal,rows):
 out=[r'\begin{derivation}{'+title+r'}\phantomsection\label{'+label+'}',r'\dgoal{'+goal+'}']
 for i,(a,b) in enumerate(rows):
  lead,rest=a.split('. ',1)
  out.append(r'\dlw{\textsc{'+lead+'.} '+rest+'}{'+b+(r'\dqed' if i==len(rows)-1 else '')+'}')
 return '\n'.join(out+[r'\end{derivation}'])+'\n'
def tab(label,caption,header,rows,met=True):
 return '\n'.join([r'\begin{table}[H]\centering\footnotesize',r'\caption{'+caption+r' \tabback{sec:weather}{8.4.6\ Weather contrasts}}',r'\label{'+label+'}',(r'\stripesmet' if met else r'\stripes')+r'\renewcommand{\arraystretch}{1.10}',r'\begin{tabular}{@{}'+('l'*len(header.split('&')))+r'@{}}\toprule',r'\headrow '+header+r'\\\midrule',*rows,r'\bottomrule\end{tabular}',r'\end{table}'])+'\n'
def style(t,S):
 if sha(t)==AFTER:return t
 if sha(t)!=PRIOR:raise ValueError('Apply HM53 before HM54; unknown source refused')
 old=re.search(r'% HM45_WEATHER_INPUT.*?% HM48_WEATHER_END',t,re.S)
 if not old:raise ValueError('Weather block absent')
 rows=old.group().splitlines()
 a=[x for x in rows if re.match(r'^(ogeecheeton|hudson|woodville) &',x)]
 b=[x for x in rows if re.match(r'^(OG|HH|WV) & \d',x)]
 c=[x for x in rows if re.match(r'^(hh|og|wv) & (EPA|local)',x)]
 if tuple(map(len,[a,b,c]))!=(6,3,12):raise ValueError('Expected21 weather rows')
 names={'ogeecheeton':'og','hudson':'hh','woodville':'wv'}
 a=[' & '.join([names[x.split(' & ')[0]]]+x.split(' & ')[1:]) for x in a];b=[x[:2].lower()+x[2:] for x in b]
 w='% HM54_WEATHER_BEGIN\n'+r'\goalsubsub{8.4.6\ \ Weather contrasts and empirical support}{8.4.6 --- Weather contrasts and empirical support}\label{sec:weather}'+'\n'
 w+=panel('Paired weather contrasts','dr:weather_measure','Define the paired functional before comparing its conditional distributions.',S['P1'])
 w+=tab('tab:weather_initial',r'Initial EPA-corrected fixed-target weather contrasts, $\mu\mathrm{g\,m^{-3}}$: seven-day blocks. Comparison: condition against its operational comparator. Rule: empirical support and fixed corrections condition the intervals. Judgement: zero exclusion supplies no physical-source verdict; assess \tabref{tab:weather_targets}.','Site & Condition & Median & Lower & Upper',a)
 w+=panel('Singleton strata and conditional variation','dr:weather_support','Bound target weight assigned to condition means that cannot vary under block reweighting.',S['P2'])
 w+=tab('tab:weather_support',r'Minimum singleton weight in the fixed storm target: seven-day blocks, EPA correction, all eligible hours. Comparison: $N_1$ hours against $J$ strata. Rule: \hyperref[dr:weather_support]{the counting bound}. Judgement: at least 80\% of each listed target weights singleton condition means; this restricts the uncertainty represented by reweighting.','Site & $N_1$ & $J$ & Minimum mass',b,False)
 w+=panel('Target-weight and humidity sensitivity','dr:weather_targets','Distinguish a shared point functional from a shared distributional model.',S['P3'])
 w+=tab('tab:weather_targets',r'Conditional 95\% intervals for paired weather contrasts, $\mu\mathrm{g\,m^{-3}}$. Comparison: fixed and reweighted targets; EPA and local corrections. Rule: shared support and block weights. Judgement: target sensitivity prevents a target-invariant zero-exclusion conclusion; it does not establish no weather effect.','Site & Basis & Condition & Fixed & Reweighted',c)
 w+=r'\noindent\footnotesize og: Ogeecheeton; hh: Hudson Hill; wv: Woodville. Fog denotes the humidity-wind proxy, not confirmed fog. Definitions: \repofile{met/hm47_weather/provenance.json}; intervals: \repofile{met/hm47_weather/contrasts.csv}.\par\normalsize'+'\n% HM54_WEATHER_END'
 t=t[:old.start()]+w+t[old.end():]
 for label in ['tab:remedy','tab:measures','tab:readers','tab:pending']:
  matches=[m.group() for m in re.finditer(r'\\begin\{table\*\}.*?\\end\{table\*\}',t,re.S) if '\\label{'+label+'}' in m.group()]
  if len(matches)!=1:raise ValueError('Ambiguous table '+label)
  old=matches[0];new=old.replace(r'\renewcommand{\arraystretch}{0.94}',r'\renewcommand{\arraystretch}{1.10}')
  if r'\renewcommand{\arraystretch}' not in new:new=new.replace(r'\begin{tabular}',r'\renewcommand{\arraystretch}{1.10}\begin{tabular}',1)
  if label=='tab:pending':new=new.replace(r'\begin{tabular}{@{}p{.24\textwidth}p{.34\textwidth}p{.35\textwidth}@{}}',r'\stripesx\begin{tabular}{@{}>{\raggedright\arraybackslash}p{.24\textwidth}>{\raggedright\arraybackslash}p{.34\textwidth}>{\raggedright\arraybackslash}p{.35\textwidth}@{}}')
  new=re.sub(r'(\\toprule\s*\n)(?!\\headrow)',lambda m:m[1]+r'\headrow ',new,count=1)
  if label=='tab:measures':
   x=r'drayage labour studies; truck-parking surveys: shortages sit on shoulders, ramps and local streets along major truck corridors, peak from late night to late morning, and a restriction without a safe alternative relocates the shortage rather than resolving it \cite{belzer2000,viscelli2016,fhwa_parking2019}'
   if new.count(x)!=1:raise ValueError('Parking cell differs')
   new=panel('Parking restrictions and driver time','dr:parking_condition','Separate the parking premise from an unestimated Savannah effect.',S['PARK'])+new.replace(x,r'Drayage labour and truck parking; \hyperref[dr:parking_condition]{the parking condition} \cite{belzer2000,viscelli2016,fhwa_parking2019}')
  t=t.replace(old,new,1)
 m=re.search(r'\\paragraph\{Decision rule\.\}[^\n]*',t)
 if not m:raise ValueError('Decision paragraph absent')
 t=t[:m.start()]+panel('Precaution and intervention-specific claims','dr:precaution','Separate a precautionary proposal from demonstrated local joint gain.',S['DEC']).rstrip()+t[m.end():]
 t=t.replace(r'\mappedsection{9\ \ Limitations}',r'\FloatBarrier'+'\n'+r'\mappedsection{9\ \ Limitations}',1)
 return t

def prerequisite(t):
 if sha(t)!=ORIGINAL:return t
 p=Path('hm53_revision.py');s=norm(p.read_bytes());b=s.encode()
 if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!='c8604af07874a716e2fe699796dc95805950d677':raise ValueError('HM53 dependency changed')
 spec=importlib.util.spec_from_file_location('hm53_prior',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 return m.revise(t)
def append(raw,n):
 t=norm(raw);h=n.strip().splitlines()[0]
 if h in t:
  if n.strip() not in t:raise ValueError('Note collision')
  return raw
 return raw+n.replace('\n','\r\n' if b'\r\n' in raw else '\n').encode()
def main(a):
 if a.build and not a.apply:raise ValueError('--build requires --apply')
 f=Path(a.tex);raw=f.read_bytes();t=norm(raw);payload=norm(Path(a.specs).read_bytes())
 if sha(payload)!=SPEC_SHA:raise ValueError('Style specifications changed')
 S=json.loads(payload);prior=prerequisite(t);candidate=style(prior,S)
 if sha(candidate)!=AFTER:raise ValueError('Candidate differs from native-tested target')
 if a.selftest:
  assert style(candidate,S)==candidate
  try:style(prior+'changed',S)
  except ValueError:pass
  else:raise AssertionError('Changed source accepted')
  for l in prior.splitlines():
   if l.startswith(('hh & EPA','hh & local','og & EPA','og & local','wv & EPA','wv & local')):assert l in candidate
  assert prior[prior.index('\\begin{thebibliography}'):]==candidate[candidate.index('\\begin{thebibliography}'):]
  print('PASS exact combined target,idempotence,source refusal,numeric rows,bibliography; native source test,not a compile.');return
 if a.apply and sha(t)==ORIGINAL:
  subprocess.run([sys.executable,'hm53_revision.py','--apply','--tex',str(f)],check=True)
  raw=f.read_bytes();t=norm(raw)
  if sha(t)!=PRIOR:raise ValueError('HM53 application mismatch')
 notes=[(Path('literature/READING_NOTES_v1.md'),READING),(Path('literature/METHOD_NOTES_v1.md'),METHOD)]
 plans=[(p,p.read_bytes(),append(p.read_bytes(),n)) for p,n in notes]
 BASE.mkdir(parents=True,exist_ok=True)
 (BASE/'style.patch').write_text(''.join(difflib.unified_diff(t.splitlines(True),candidate.splitlines(True))),encoding='utf-8')
 result=dict(applied=False,compiled=False,visual_QA=False,mirror=False,candidate_sha256=AFTER)
 if a.apply:
  if not Path('.git').is_dir():raise ValueError('Canonical repository required')
  back=Path('.git/hm54_backup');back.mkdir(exist_ok=True)
  encoded=candidate.replace('\n','\r\n' if b'\r\n' in raw else '\n').encode()
  for p,old,new in [(f,raw,encoded)]+plans:
   if old!=new:
    b=back/(hashlib.sha256(old).hexdigest()+'.bak')
    if b.exists() and b.read_bytes()!=old:raise ValueError('Backup collision')
    if not b.exists():b.write_bytes(old)
    p.write_bytes(new)
    if p.read_bytes()!=new:raise IOError('Write verification failed')
  result['applied']=True
 (BASE/'execution.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
 if a.build:
  for i in [1,2]:
   for label,cmd in [('hygiene',[sys.executable,'hh_tex_hygiene.py']),('compile',['pdflatex','-halt-on-error','-interaction=nonstopmode',str(f)])]:
    with (BASE/f'{label}{i}.txt').open('w',encoding='utf-8') as log:subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,check=True)
  pdf=f.with_suffix('.pdf');log=(BASE/'compile2.txt').read_text(encoding='utf-8',errors='replace');m=re.search(r'Output written on .*? \((\d+) pages?, (\d+) bytes\)',log)
  if not m or int(m[2])!=pdf.stat().st_size:raise ValueError('PDF completion mismatch')
  L=f.with_suffix('.log').read_text(encoding='utf-8',errors='replace').splitlines();src=f.read_text(encoding='utf-8').splitlines();warnings=[]
  for i,l in enumerate(L):
   if re.search(r'Warning:|Overfull|Underfull|^!',l):
    c='\n'.join(L[max(0,i-1):i+5]);warnings.append(c)
    for n in sorted(set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',c)))):warnings.append('\n'.join(f'{j+1}: {src[j]}' for j in range(max(0,n-3),min(len(src),n+2))))
  (BASE/'warning_context.txt').write_text('\n\n'.join(warnings) or 'No matched warnings.',encoding='utf-8')
  result.update(compiled=True,pages=int(m[1]),pdf_bytes=pdf.stat().st_size,pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),source_sha256=sha(norm(f.read_bytes())),warning_review_pending=bool(warnings))
  (BASE/'execution.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
 print(json.dumps(result,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--tex',default='hh_preliminary_analysis.tex');p.add_argument('--specs',default='tex_staged/hm54/specs.json');p.add_argument('--selftest',action='store_true');p.add_argument('--apply',action='store_true');p.add_argument('--build',action='store_true');main(p.parse_args())
