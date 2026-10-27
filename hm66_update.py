"""HM66: guarded source/citation update; no model rerun or Dropbox write."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys
BASE=Path('met/hm66_update')
BEFORE='78a2db20b5ac17aaf3e07a0162bc70ef06f5233e1763a815b91b2848aebe713d'
AFTER='a773f55117b0db0d5ba67f34f45cc68e87498bdb7e2ffc78edb5463116c5f83c'
HISTORY="% HM66_HISTORY_BEGIN\n\\begin{derivation}{Community history, municipal geography and HOLC classification}\\phantomsection\\label{dr:historicaldomains}\n\\dgoal{Keep the documented history, the neighborhood boundary and the lending-map classification distinct.}\n\\dlw{\\textsc{Record.} Keber's municipal history was published in 2008; its final map credits SAGIS, February 2008.}{The introduction concerns Hudson Hill, West Savannah and Woodville together; Ogeecheeton is not added to that stated scope. \\cite[pp.~iii,138]{keber2008}}\n\\dlw{\\textsc{Map legend.} The letter D in the reproduced 1916 Sanborn map denotes a dwelling.}{It is not HOLC grade D; map series and date precede interpretation of the symbol. \\cite[p.~34]{keber2008}}\n\\dlw{\\textsc{History.} The book documents segregated employee housing and unequal housing conditions.}{This evidence supports the historical account; it does not establish the contemporary no-connector counterfactual or instrument stationarity. \\cite[pp.~39--41]{keber2008}}\n\\dlw{\\textsc{Crosswalk.} For municipal neighborhood $C_j$ and historical grade region $H_g$, $q_{jg}=\\frac{\\operatorname{Area}(C_j\\cap H_g)}{\\operatorname{Area}(C_j)}$.}{Mixed grades and unmapped portions remain explicit; geography is fixed without pollutant outcomes, and area shares are not population weights. \\cite{noelke2022}}\n\\dlw{\\textsc{Scope.} A HOLC classification is one proxy for historical housing discrimination.}{Neither a non-D label nor missing HOLC coverage establishes absence of discriminatory lending or environmental injustice. \\cite{mujahid2022holc}\\dqed}\n\\end{derivation}\n% HM66_HISTORY_END\n"
ALIAS='% HM66_ALIAS_BEGIN\n\\goalsubsub{8.4.8\\ \\ What an unresolved lag contrast measures}{8.4.8 --- What an unresolved lag contrast measures}\\label{sec:lagresolution}\n\\begin{derivation}{Hourly observation bins and transport identifiability}\\phantomsection\\label{dr:lagresolution}\n\\dgoal{Distinguish a weak pollutant response from a mechanically identical traffic predictor.}\n\\dlw{\\textsc{Index.} The transport implementation uses $e(t)=t-\\lfloor\\tau(t)\\rfloor$, with $\\tau$ measured in hours.}{\\repofile{hh_transport_coincidence.py}; retained results remain unchanged.}\n\\dlw{\\textsc{Identity.} $0\\le\\tau(t)<1\\ \\Rightarrow\\ e(t)=t\\ \\Rightarrow\\ H_{e(t)}=H_t$.}{Within those rows, a separate subhour response cannot be identified by comparing these identical covariates.}\n\\dlw{\\textsc{Clock.} Classified traffic has vehicle-specific daily, weekly and seasonal structure.}{A future-traffic comparison checks specificity; it is not a causal adjustment variable. \\cite{batterman2015temporal}}\n\\dlw{\\textsc{Diagnosis.} The design audit reports shared observation support and residual traffic variation, not a new effect posterior.}{\\repofile{met/hm63_design/lag_design.csv}; the bin identity must be evaluated on matched observation support before interpreting a lag comparison.}\n\\dlw{\\textsc{Next test.} Any fractional-bin or distributed-lag sensitivity requires explicit observation-window assumptions and injection--recovery checks.}{No subhour observations are invented; implementation calibration and predictive evaluation remain distinct from identification. \\cite{talts2018,vehtari2017}\\dqed}\n\\end{derivation}\n% HM66_ALIAS_END\n'
BIB="% HM66_REFERENCES_BEGIN\n\\bibitem{keber2008} M. L. Keber, \\emph{Low Land and the High Road}. Savannah, GA: City of Savannah, Department of Cultural Affairs, Leisure Services Bureau, 2008. Introduction p.~iii; historical housing pp.~39--41; map legend p.~34; SAGIS map p.~138.\n\\bibitem{noelke2022} C. Noelke, M. Outrich, M. Baek, J. Reece, T. L. Osypuk, N. McArdle, R. W. Ressler, and D. Acevedo-Garcia, ``Connecting past to present: Examining different approaches to linking historical redlining to present day health inequities,'' \\emph{PLoS ONE}, vol.~17, no.~5, e0267606, 2022, doi: \\href{https://doi.org/10.1371/journal.pone.0267606}{10.1371/journal.pone.0267606}.\n\\bibitem{mujahid2022holc} M. S. Mujahid, X. Gao, L. P. Tabb, C. Morris, and T. T. Lewis, ``Reply to Gomby: The utility of HOLC maps to capture historical housing discrimination,'' \\emph{Proc. Natl. Acad. Sci. U.S.A.}, vol.~119, no.~17, e2201140119, 2022, doi: \\href{https://doi.org/10.1073/pnas.2201140119}{10.1073/pnas.2201140119}.\n\\bibitem{batterman2015temporal} S. Batterman, R. Cook, and T. Justin, ``Temporal variation of traffic on highways and the development of accurate temporal allocation factors for air pollution analyses,'' \\emph{Atmospheric Environment}, vol.~107, pp.~351--363, 2015, doi: \\href{https://doi.org/10.1016/j.atmosenv.2015.02.047}{10.1016/j.atmosenv.2015.02.047}.\n% HM66_REFERENCES_END\n"
CHANGES=[('At $u\\ge1$~m\\,s$^{-1}$ the intra-cluster travel time is below one hour; ty is 2--3~h downwind.', 'Kinematic travel times depend on speed and alignment: 3.7~km at 1~m\\,s$^{-1}$ is 1.03~h; 27.4~km at 3~m\\,s$^{-1}$ is 2.54~h.'), ('HH spans 2--4 km; hourly observations cannot resolve within-cluster travel time. ty is 27--30 km east-south-east and resolves the regional background at a longer lag.', 'Hourly averaging coarsens short travel times; transport to ty must be evaluated at wind-dependent lags rather than a universal two-to-three-hour shift.'), ('without the weekly-completeness restriction of the preceding table.', 'without the weekly-completeness restriction of \\tabref{tab:levels60}.'), ('\\begin{thebibliography}{99}', '\\begin{thebibliography}{999}')]
READING='\n## HM66 primary history and check-in citation update\n\nReceived Martha L.Keber,Low Land and the High Road,City of Savannah Department of Cultural Affairs,2008. Uploaded PDF SHA25613d1f580843bf401f2d70732153f06a88803bd384b0b93d0a45bcb81133d93cb. Publication date corrected from earlier2006 research-project lead. Read title/credits,introduction,selected housing/community passages and final map;scanned extracted text for redlining/HOLC terminology. OCR has duplicated/noisy layers:use PDF page locators and do not treat failed keyword search as exhaustive absence. Printed p.34 identifies Sanborn D as dwelling;printed p.138 credits SAGIS February2008. Native graph on six selected page excerpts:16 nodes,19 PMI edges,radius2.419;selector covered phrases in2/7 paragraphs,so remaining selected source passages were read directly. Not a claim of exhaustive148-page reading or map georeferencing.\n\nVerified Noelke et al.2022 DOI10.1371/journal.pone.0267606,Mujahid et al.2022 DOI10.1073/pnas.2201140119,and Batterman,Cook,and Justin2015 DOI10.1016/j.atmosenv.2015.02.047 against full public source text. Added alongside Keber at their actual points of use. Existing130 bibliography entries retained;new count134. Garcia and Zhou exploratory/course-origin methods not promoted into fitted CEAR claims. No full book or photographs added to the public repository.\n'
METHOD='\n## HM66 check-in and manuscript scope\n\nPreserve all empirical estimates and prior methods. Add documented historical-source/map distinctions and the algebraic hourly-binning identity;neither is a new effect fit. Correct universal travel-time wording and the ambiguous preceding-table pointer. Change bibliography label width from99 to999 for existing three-digit references. Source hash and replacement anchors are guarded;repeat application is idempotent. Check all citation keys,duplicate labels and preservation of prior bibliography entries natively. These checks do not certify every claim across130 references.\n\nHM63 is an executed design audit;HM64 overlap and alias-count outputs were not found in the repository,so do not report them as completed. Operational priorities:execute those input-level checks;retain same observation support;design injection-recovery and blocked out-of-sample assessment before interpreting a new lag model;use higher-frequency/classification or co-location data only when available and justified. Current mapped2010 pollution comparisons remain descriptive,not current-year causal redlining effects. Compile only after hygiene;capture warnings with source context;new rendered review and cloud verification remain separate gates.\n'
def sha(b):return hashlib.sha256(b).hexdigest()
def patch(t):
 if sha(t.encode())==AFTER:return t
 if sha(t.encode())!=BEFORE:raise ValueError('Manuscript changed;refuse overwrite')
 for a,b in CHANGES:
  if t.count(a)!=1:raise ValueError('Replacement anchor mismatch')
  t=t.replace(a,b,1)
 anchor=r'\begin{derivation}{Siting on, not siting of: the redlining--route test}'
 if t.count(anchor)!=1:raise ValueError('Historical insertion anchor mismatch')
 pos=t.index(r'\end{derivation}',t.index(anchor))+len(r'\end{derivation}')
 t=t[:pos]+'\n'+HISTORY+t[pos:]
 if t.count('% HM60_END')!=1 or t.count(r'\end{thebibliography}')!=1:raise ValueError('Insertion anchor mismatch')
 t=t.replace('% HM60_END','% HM60_END\n'+ALIAS,1).replace(r'\end{thebibliography}',BIB+r'\end{thebibliography}',1)
 if sha(t.encode())!=AFTER:raise ValueError('Candidate fingerprint mismatch')
 clean=re.sub(r'(?m)(?<!\\)%[^\n]*','',t)
 keys=re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',clean)
 used={k.strip() for g in re.findall(r'\\cite(?:\[[^\]]*\])*\{([^}]+)\}',clean) for k in g.split(',')}
 labels=re.findall(r'\\label\{([^}]+)\}',clean)
 if len(keys)!=134 or len(set(keys))!=134 or used-set(keys) or len(labels)!=len(set(labels)):raise ValueError('Citation or label audit failed')
 return t

def run(build=False):
 if not Path('.git').is_dir():raise ValueError('Run inside the canonical repository')
 p=Path('hh_preliminary_analysis.tex');raw=p.read_bytes();t=raw.decode('utf-8').replace('\r\n','\n');new=patch(t)
 plans=[]
 for kind,n in [('READING',READING),('METHOD',METHOD)]:
  q=Path('literature')/(kind+'_NOTES_v1.md');old=q.read_text(encoding='utf-8')
  if '## HM66 ' in old:
   if n.strip() not in old:raise ValueError('Notes identifier collision')
  else:plans.append((q,n))
 BASE.mkdir(parents=True,exist_ok=True)
 if new!=t:
  backup=Path('.git/hm66_backup');backup.mkdir(exist_ok=True);b=backup/(sha(raw)+'.tex')
  if not b.exists():b.write_bytes(raw)
  p.write_bytes(new.encode())
 for q,n in plans:
  with q.open('a',encoding='utf-8') as f:f.write(n)
 receipt=dict(source_before=BEFORE,source_after=AFTER,reference_count=134,empirical_estimates_changed=False,compiled=False,rendered_QA=False,dropbox_updated=False)
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if build:
  for i in [1,2]:
   for name,cmd in [('hygiene',[sys.executable,'hh_tex_hygiene.py']),('compile',['pdflatex','-halt-on-error','-interaction=nonstopmode',str(p)])]:
    with (BASE/f'{name}{i}.txt').open('w',encoding='utf-8') as log:subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,check=True)
  pdf=p.with_suffix('.pdf');log=p.with_suffix('.log').read_text(encoding='utf-8',errors='replace');match=re.search(r'Output written on .*?\((\d+) pages?, (\d+) bytes\)',log,re.S)
  if not match or not pdf.is_file() or int(match[2])!=pdf.stat().st_size:raise ValueError('Compilation receipt mismatch')
  lines=p.read_text(encoding='utf-8').splitlines();L=log.splitlines();warnings=[]
  for i,l in enumerate(L):
   if re.search(r'Warning:|Overfull|Underfull|^!',l):
    chunk='\n'.join(L[max(0,i-1):i+6]);warnings.append(chunk)
    for n in set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',chunk))):warnings.append('\n'.join(f'{j+1}: {lines[j]}' for j in range(max(0,n-3),min(len(lines),n+2))))
  (BASE/'warning_context.txt').write_text('\n\n'.join(warnings) or 'No matched warnings.',encoding='utf-8')
  Path('prelim_log.txt').write_text(log,encoding='utf-8')
  receipt.update(compiled=True,pages=int(match[1]),pdf_bytes=pdf.stat().st_size,pdf_sha256=sha(pdf.read_bytes()),source_after=sha(p.read_text(encoding='utf-8').encode()),warning_review_pending=bool(warnings))
  (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(json.dumps(receipt,indent=2))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--build',action='store_true');args=ap.parse_args();run(args.build)
