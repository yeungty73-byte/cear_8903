"""HM53: coordinated manuscript correction; preserves old data and figure."""
from pathlib import Path
import argparse,difflib,hashlib,json,re,subprocess,sys
SOURCE='1fa5b1dfe6b4205add0843e8772902f7124a939f612b1bb1e9d5854d96ce6992'
TARGET='3c3b9bc9313210ea72c1e47f012389bb9d5fa430818aa5f41ba38e064c8b430f'
BASE=Path('met/hm53_review')
REPLACEMENTS=[(r'\includegraphics[width=\textwidth]{fig_weekly_cycle.pdf}',r'\includegraphics[width=\textwidth]{fig_weekly_cycle_HM53.pdf}'),(r'and its seasonal contrast does not differ between them ($\Pr=0.88$), so the two SO$_2$ sites may be pooled within season;',r'and the between-site seasonal contrast remains unresolved ($\Pr=0.879$); this result establishes neither equivalence nor permission to pool;'),('seasonal; poolable with 1002 within season','seasonal; cross-site pooling not established'),(r'SO$_2$ is seasonal and separable across its two receptors, the inverse of the PM$_{2.5}$ finding, so its two sites pool within season and its annual means stand for the 18 complete site-years;',r'The between-site SO$_2$ seasonal contrast remains unresolved. This scalar contrast establishes neither space--time separability nor cross-site exchangeability; retain site-specific terms. Annual completeness admits descriptive summaries for 18 site-years, not an additional pooling assumption;'),(r'Judgement: the hourly response that the first three estimators reported was in the main the weekday cycle that heavy traffic and receptor PM$_{2.5}$ share, since removing that cycle from the estimand leaves no cell that passes J10 on the full record; what remains is',r'Judgement: the revised anomaly definition leaves no cell that passes J10 on the full record; coefficients differ across these specifications, but E6 alone does not identify that difference. The revised fit yields')]
WEEKLY=r'''\dl{\textsc{Weekly contrasts.} $A_x$ denotes weekday-minus-weekend mean of the hour~$\times$~month anomaly. The stored single-series intervals in Fig.~\ref{fig:weeklycycle} concern legacy summaries, not new matched-hour receptor-minus-Tybee fits.}{\repofile{met/weekly_amplitude_v1_abclean.csv}}
\dl{\textsc{Decision.} All three counted-road amplitudes have positive stored intervals; OG, WV, HH and Tybee intervals include zero. Unresolved direction does not establish a zero weekly amplitude. An interval half-width is not a validated detection limit.}{\hyperref[dr:grade]{Grading rule}}
\dl{\textsc{Projection premise.} On one common sample with identical weights and cell partition, let $x=c_x+r_x$, $y=c_y+r_y$, $V=\mathrm{Var}(x)>0$, and $V_r=\mathrm{Var}(r_x)>0$. Cell-mean projection gives cross-term orthogonality and $V=V_c+V_r$.}{$V_c=\mathrm{Var}(c_x)$}
\dl{\textsc{Covariance component.} $C=\frac{\mathrm{Cov}(c_x,c_y)}{V}$, $\beta=\frac{\mathrm{Cov}(x,y)}{V}$, and $\beta_r=\frac{\mathrm{Cov}(r_x,r_y)}{V_r}$ imply $\beta-\beta_r=C-\frac{V_c}{V}\beta_r$. Therefore $C$ alone need not equal the regression change.}{Common support and projection weights are necessary.}
\dl{\textsc{Posterior summaries.} Draw-wise component sums do not imply additive marginal medians. The stored E6 medians differ from that sum by up to $0.0049$; Fig.~\ref{fig:weeklycycle} therefore uses separate marks. Woodville profile probabilities range from $0.988$ to $0.998$, not uniformly at least $0.99$.}{\repofile{met/weekly_structure_e6_v1.csv}}
\dl{\textsc{Scope.} E6 describes weekly covariance under the stored construction; it does not identify a freight source, a dose, or the coefficient removed by a different adjustment. Receptor-minus-Tybee contrasts require matched hours and shared block weights.}{Fig.~\ref{fig:weeklycycle}\dqed}'''
CAPTION=r'''\caption{\textsc{Object.} Legacy weekday-minus-weekend contrasts of hour~$\times$~month anomalies: (a) PM$_{2.5}$ at OG (Ogeecheeton), WV (Woodville), HH (Hudson Hill) and TY (Tybee); (b) standardised heavy counts on roads 0649, 0107 and 0129; (c) E6 covariance components. \textsc{Comparison.} Separate receptor and road scales; separate whole, profile and mean-component marks. Whiskers reproduce stored 95\% intervals for amplitudes, whole components and profile components; mean components show medians only. Marginal medians need not add. \textsc{Rule.} \hyperref[dr:grade]{The grading rule}, conditional on the legacy ISO-week construction. \textsc{Judgement.} Road amplitudes are positive under that model; receptor amplitudes remain unresolved, while E6 represents covariance rather than a source-specific effect or an adjustment-induced slope change. \tabback{sec:s84}{8.4\ Receptor measurement and calibration}}'''
READING='\n## HM53 credible regions\n\nRobert (2007), The Bayesian Choice, section5.5.1, selected project-file paragraphs12082 and12109. Native graph:14 nodes,3 PMI edges;radius1.661,two paragraphs,5/5 phrases. Sparse excerpt retrieval, not whole-book review. Credible-region construction presupposes a defined posterior; it is not a point-null test or an equivalence criterion. Native two-posterior fixture:both Pr(positive)=0.879 and both intervals include zero,but equivalence mass at epsilon0.1 is1 versus0. Synthetic only. The source motivates the separate equivalence condition; the fixture proves the implementation-independent distinction.\n'
METHOD='\n## HM53 manuscript and figure repair\n\nMatched HM52 attachment hashes. All66 PDF pages have text;no nonblank glyph box exceeds the page by more than1pt. This is geometry,not global visual clearance. E6 medians are nonadditive by up to0.0049;WV510129 profile probability0.988. Redraw preserves values,uses compact units,separate scales and unstacked marks;hh_style passes all geometry flags. Old figure retained. Projection identity beta-beta_r=C-(V_c/V)beta_r passes100 weighted fixtures,max error4.44e-16. Requires common sample,weights,partition and positive variances.\n\nWeekly caption and derivation corrected together;SO2 pooling overclaims corrected in caption,table cell,status. Weather section moves to8.4.6 before8.5;references start after a page break. No refit. Input source and target candidate hashes guard repeat application. Notes append once;backups remain in.git. No direct footnote calls or Hfootnote auxiliary anchors found;microtype root cause unresolved,no suppression. Native full-source transformation verified;local compilation and full PDF visual inspection remain required before Dropbox publication.\n'
def sha(t):return hashlib.sha256(t.encode()).hexdigest()
def revise(t):
 if sha(t)==TARGET:return t
 if sha(t)!=SOURCE:raise ValueError('Source differs from inspected HM52; no overwrite')
 for a,b in REPLACEMENTS:
  if t.count(a)!=1:raise ValueError('Replacement is not unique')
  t=t.replace(a,b,1)
 for prefix,replacement in [(r'\dl{\textsc{Weekly cycle (exposure contrast).}',WEEKLY),(r'\caption{The working week in the counts and in the receptors.',CAPTION)]:
  matches=[l for l in t.splitlines() if l.startswith(prefix)]
  if len(matches)!=1:raise ValueError('Weekly source is ambiguous')
  t=t.replace(matches[0],replacement,1)
 a=t.index('% HM45_WEATHER_INPUT');b=t.index('% HM48_WEATHER_END',a)+len('% HM48_WEATHER_END');weather=t[a:b]
 weather=weather.replace(r'\subsection*{Weather contrasts with a paired reference}',r'\goalsubsub{8.4.6\ \ Weather contrasts with a paired reference}{8.4.6 --- Paired weather contrasts}\label{sec:weather}')
 t=t[:a]+t[b:];anchor=r'\mappedsubsection{8.5\ \ Bayesian attribution}{8.5 --- Bayesian attribution}\label{sec:s85}'
 if t.count(anchor)!=1:raise ValueError('Attribution heading is ambiguous')
 t=t.replace(anchor,'\\FloatBarrier\n'+weather+'\n\\FloatBarrier\n'+anchor,1)
 if t.count(r'\markright{References}')!=1:raise ValueError('References marker is ambiguous')
 t=t.replace(r'\markright{References}',r'\clearpage\markright{References}',1)
 if sha(t)!=TARGET:raise ValueError('Candidate differs from native-tested transformation')
 return t

def append_once(raw,n):
 t=raw.decode('utf-8').replace('\r\n','\n');heading=n.strip().splitlines()[0]
 if heading in t:
  if n.strip() not in t:raise ValueError('Note identifier collision')
  return raw
 return raw+n.replace('\n','\r\n' if b'\r\n' in raw else '\n').encode()
def main(a):
 p=Path(a.tex);raw=p.read_bytes();t=raw.decode('utf-8').replace('\r\n','\n');new=revise(t)
 if a.selftest:
  assert revise(new)==new
  try:revise(t+'changed')
  except ValueError:pass
  else:raise AssertionError('Source guard failed')
  for l in t.splitlines():
   if l.startswith(('hh & EPA','hh & local','og & EPA','og & local','wv & EPA','wv & local')):assert l in new
  assert new.index('% HM48_WEATHER_BEGIN')<new.index(r'\label{sec:s85}')<new.index(r'\label{sec:next}')
  print('PASS full-source target hash,idempotence,changed-source refusal,unchanged weather table rows,section ordering. Not a compile.');return
 if a.build and not a.apply:raise ValueError('--build requires --apply')
 notes=[(Path('literature/READING_NOTES_v1.md'),READING),(Path('literature/METHOD_NOTES_v1.md'),METHOD)]
 plans=[(q,q.read_bytes(),append_once(q.read_bytes(),n)) for q,n in notes]
 BASE.mkdir(parents=True,exist_ok=True)
 (BASE/'manuscript.patch').write_text(''.join(difflib.unified_diff(t.splitlines(True),new.splitlines(True))),encoding='utf-8')
 if a.apply:
  if not Path('.git').is_dir():raise ValueError('Canonical repository required')
  subprocess.run([sys.executable,'hm53_weekly_figure.py'],check=True)
  back=Path('.git/hm53_backup');back.mkdir(exist_ok=True)
  encoded=new.replace('\n','\r\n' if b'\r\n' in raw else '\n').encode()
  for q,old,replacement in [(p,raw,encoded)]+plans:
   if old!=replacement:
    b=back/(hashlib.sha256(old).hexdigest()+'.bak')
    if b.exists() and b.read_bytes()!=old:raise ValueError('Backup collision')
    if not b.exists():b.write_bytes(old)
    q.write_bytes(replacement)
 result={'applied':a.apply,'compiled':False,'visual_QA':False,'mirror':False,'source_sha256':sha(p.read_text(encoding='utf-8'))}
 (BASE/'execution.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
 if a.build:
  for i in [1,2]:
   for label,cmd in [('hygiene',[sys.executable,'hh_tex_hygiene.py']),('compile',['pdflatex','-halt-on-error','-interaction=nonstopmode',str(p)])]:
    with (BASE/f'{label}{i}.txt').open('w',encoding='utf-8') as stream:subprocess.run(cmd,stdout=stream,stderr=subprocess.STDOUT,check=True)
  pdf=p.with_suffix('.pdf');log=(BASE/'compile2.txt').read_text(encoding='utf-8',errors='replace')
  match=re.search(r'Output written on .*? \((\d+) pages?, (\d+) bytes\)',log)
  if not match or int(match[2])!=pdf.stat().st_size:raise ValueError('PDF and compiler report differ')
  result.update(compiled=True,pages=int(match[1]),pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),pdf_bytes=pdf.stat().st_size,source_sha256=sha(p.read_text(encoding='utf-8')))
  ls=p.with_suffix('.log').read_text(encoding='utf-8',errors='replace').splitlines();source=p.read_text(encoding='utf-8').splitlines();contexts=[]
  for i,l in enumerate(ls):
   if re.search(r'Warning:|Overfull|Underfull|^!',l):
    c='\n'.join(ls[max(0,i-1):i+5]);contexts.append(c)
    for n in set(re.findall(r'(?:input line|at lines?)\s+(\d+)',c)):
     n=int(n);contexts.append('\n'.join(f'{j+1}: {source[j]}' for j in range(max(0,n-3),min(len(source),n+2))))
  (BASE/'warning_context.txt').write_text('\n\n'.join(contexts) or 'No matched warnings.',encoding='utf-8');result['warning_review_pending']=bool(contexts)
 (BASE/'execution.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--tex',default='hh_preliminary_analysis.tex');p.add_argument('--selftest',action='store_true');p.add_argument('--apply',action='store_true');p.add_argument('--build',action='store_true');main(p.parse_args())
