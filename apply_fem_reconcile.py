"""Transactional in-place FEM method,figure,table and caption reconciliation."""
from pathlib import Path
import argparse,ast,hashlib,importlib.util,json,os,re,shutil,subprocess,sys,tempfile
ROOT=Path(__file__).resolve().parent
GITPINS={'hh_fem_receptor_reconcile.py':'e5fa14e55eb8c32cef768c62d90fc3b8dc49e9f1','hh_fig_femrecon.py':'752de116d89e987f4f47a8aa303cc11cc2cfc876'}
PINS={'hh_fem_receptor_reconcile.py':'e81e7af9861ee256eb7f6bd3154dbf73786da6372993052b63ae880705eb9c42','hh_fig_femrecon.py':'da9e7eb56e00b6a5912c6535f81212c7cf82d292ec26ccb019f536c31d65467e','hh_figures_v3.py':'efccf51d7114372752c1c585923e33f9715ed946c7cf4131a68f0792224f7aff'}
TEX_HASH='066c3b128f6298bbd45c7b1fabf96a485a52a2b7efae0408700485b6b410f93c'

def sha(b):return hashlib.sha256(b).hexdigest()
def text(p):return Path(p).read_text(encoding='utf-8-sig')
def module(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def delegate(t):
 nodes=[n for n in ast.parse(t).body if isinstance(n,ast.FunctionDef) and n.name=='fig_femrecon']
 if len(nodes)!=1:raise ValueError('Ambiguous FEM aggregate entry point')
 n=nodes[0];lines=t.splitlines(keepends=True)
 new='def fig_femrecon(met="met", out="."):\n    from hh_fig_femrecon import draw\n    draw(out=os.path.join(out,"fig_femrecon.pdf"),met=met)\n    return True\n'
 return ''.join(lines[:n.lineno-1])+new+''.join(lines[n.end_lineno:])

def replacement_tex(t,R):
 import numpy as np
 from hh_tex_orphan_audit import strip_comments,float_blocks,scan_floats
 for key in ['rubin1981','lahiri2003']:
  if ('\\bibitem{'+key+'}') not in t:raise ValueError('Required bibliography entry absent:'+key)
 if '\\label{sec:s84}' not in t:raise ValueError('Missing return-link destination')
 if '\\label{eq:fempaired_v2}' in t:raise ValueError('FEM replacement already present')
 primary=R[(R.basis=='pm25loc')&(R.comparison=='post26_minus_ctrl25')&(R.min_hours==1)&(R.block_days==4)].set_index('receptor')
 if set(primary.index)!={'og','hh','wv'}:raise ValueError('Incomplete primary summary rows')
 def num(x):return '--' if not np.isfinite(x) else f'{x:.3f}'
 table=r"""\begin{table*}[tp]\centering\footnotesize
\caption{Paired sensor and FEM changes in Tybee-netted daily means,using the same retained hours within each receptor--reference pair. The primary rows use the stored \texttt{pm25loc} basis,at least one common hour per day,and four-day calendar blocks. The control and post windows retain the original UTC cuts:15 July through 31 August in their respective years. The intervals are 95\% equal-tail Bayesian-bootstrap intervals,conditional on the observed blocks and their exchangeability;seven-day blocks,the stored \texttt{pm25} basis,and an eighteen-hour completeness threshold are sensitivity calculations. These are non-colocated observations,not a calibration experiment. No formal verdict is released without calibration of this comparison.\cite{rubin1981,lahiri2003} \tabback{sec:s84}{8.4 Receptor measurement and calibration}}\label{tab:femrecon}
\setlength{\tabcolsep}{4pt}\begin{tabular}{@{}lcrrrr@{}}\toprule
\headrow Pair & Days (control/post) & $\Delta_s$ & $\Delta_F$ & $D_s$ [95\% interval] & $\Pr(D_s<0)$\\\midrule
"""
 for code in ['og','hh','wv']:
  r=primary.loc[code];interval=num(r.difference_median)+' ['+num(r.difference_lo95)+', '+num(r.difference_hi95)+']'
  table+=f'{code.upper()}--FEM & {int(r.baseline_days)}/{int(r.post_days)} & {num(r.sensor_median)} & {num(r.fem_median)} & {interval} & {num(r.difference_Pr_lt0)}'+r'\\'+'\n'
 table+=r'\bottomrule\end{tabular}\end{table*}'+'\n'
 body=r"""
The paired calculation in Table~\ref{tab:femrecon} and Fig.~\ref{fig:femrecon} compares observed changes on a common measurement support. For posterior draw $b$,write
\begin{equation}\label{eq:fempaired_v2}
D_s^{(b)}=\Delta_s^{(b)}-\Delta_F^{(b)}.
\end{equation}
The same retained hours and block weights enter both Tybee-netted excesses,so the background cancels in Eq.~\eqref{eq:fempaired_v2}. Each pair has its own retained dates;the three rows are not independent replications of one FEM estimate. These window contrasts do not validate the separate port-interaction coefficients,establish measurement equivalence,or identify a connector effect. A zero-crossing interval is unresolved direction,not evidence of agreement.
"""
 figure=r"""\begin{figure*}[tp]\centering
\figfile{fig_femrecon}
\caption{\textbf{Object.} Changes in sensor and FEM excess over Tybee,on pair-specific common hours. Panel (a) compares the two changes under four-day block weights;the FEM estimate is recomputed for each pair rather than borrowed from an unmatched reference sample. Panel (b) displays their paired difference under four- and seven-day blocks. \textbf{Model.} Shared Dirichlet$(1,\ldots,1)$ weights on observed calendar blocks implement the Bayesian-bootstrap limiting prior;the functional is an equal-day mean,with no imputation.\cite{rubin1981} Whiskers are marginal 95\% equal-tail intervals;the difference is calculated draw by draw,not by subtracting interval endpoints. \textbf{Rule.} Table~\ref{tab:femrecon} reports the conditional mass for $D_s<0$. Block exchangeability and missingness remain assumptions,not results of the software tests. \judgement{The paired difference measures disagreement between observed changes;it does not establish calibration,equivalence,or freight attribution.} \tabback{sec:s84}{8.4 Receptor measurement and calibration}}
\label{fig:femrecon}
\end{figure*}
"""
 blocks=float_blocks(strip_comments(t));edits=[]
 for label,new in [('tab:femrecon',table+body),('fig:femrecon',figure)]:
  found=[b for b in blocks if ('\\label{'+label+'}') in b['body']]
  if len(found)!=1:raise ValueError('Ambiguous target float:'+label)
  edits.append((found[0]['start'],found[0]['end'],new))
 for a,b,new in sorted(edits,reverse=True):t=t[:a]+new+t[b:]
 rows,dangling=scan_floats('hh_preliminary_analysis.tex',t)
 row=next(r for r in rows if r['labels']=='fig:femrecon')
 if row['graphics']!='fig_femrecon.pdf' or row['n_body_refs']<1 or not row['judgment_present']:raise ValueError('FEM linkage repair failed')
 if dangling:raise ValueError('Dangling figure/table references:'+str(dangling))
 return t

METHOD=r"""
## FEM paired reconciliation v2
Existing producer hh_fem_receptor_reconcile.py now computes shared-support block Bayesian functionals rather than independent ordinary day bootstraps. POC3/hourly88101/site1002 is selected from the staged2025and2026hourlyCSVfiles;POC1daily observations are excluded. Qualifiers are recorded;the reduced files do not independently establish regulatory-compliance eligibility or method-code stationarity. Preserve the original UTC windows and add explicit one-versus-eighteen-common-hour daily thresholds. Both stored pm25 and pm25loc bases share the same hours within each pair. Four-day primary and seven-day sensitivity blocks use shared Dirichlet weights for sensor/reference/background and correction bases. The difference-in-changes is formed within every draw,so Tybee cancels algebraically. Saved draws permit later contrasts without substituting marginal intervals. Conditional posterior intervals are not calibrated predictive intervals;formal verdicts remain withheld. Legacyv1outputs are preserved as historical artifacts;the active figure and table consume v2. This changes the window-contrast comparison,not the separately estimated port-interaction parameter. Three receptor/reference pairs are not treated as independent FEM replications.
"""
READING=r"""
## FEM paired reconciliation v2
Examined the legacy FEM producer,hh_aqs_fem_check.py,the reduced AQS schema,hh_screen_parity.py,and the two competing figure generators. The original producer used ordinary independent day resampling and did not select POC explicitly. The replacement follows the Rubin1981Bayesian-bootstrap definition already cited in the manuscript,with explicit observed-block support and exchangeability assumptions. Lahiri2003supplies the dependence context;four/seven-day sensitivity is not itself a calibration proof. The staged Rubin transcription is a retrieval aid,not a newly verified primary scan. Existing figure labels,return links,and table identity are retained;the old interval-cross judgment is not imported into the paired posterior.
"""

def run_logged(cmd,log):
 cmd=list(cmd)
 if Path(str(cmd[0])).name.lower() in ['pdflatex','pdflatex.exe'] and '-file-line-error' not in cmd:cmd.insert(1,'-file-line-error')
 print('RUN',' '.join(map(str,cmd)),flush=True)
 with Path(log).open('w',encoding='utf-8') as f:result=subprocess.run(cmd,cwd=ROOT,stdout=f,stderr=subprocess.STDOUT)
 if result.returncode:
  from recover_fem_build import excerpt
  detail=excerpt(Path(log).read_text(encoding='utf-8',errors='replace'))
  (ROOT/'met/fem_reconcile_v2/last_command_error.txt').write_text(detail,encoding='utf-8')
  print('ACTUAL COMMAND ERROR:',str(log),'\n'+detail,flush=True)
 return result.returncode

def main(a):
 os.chdir(ROOT);dest=ROOT/'met/fem_reconcile_v2';dest.mkdir(parents=True,exist_ok=True)
 payload=json.loads((ROOT/'fem_reconcile_payload.json').read_text(encoding='utf-8'));original={};candidates={}
 previous=dest/'integration.json'
 if previous.exists():
  done=json.loads(previous.read_text(encoding='utf-8'))
  if done.get('version')=='FEMPAIR_V2_1' and done.get('source_applied'):
   for name,pin in done['applied_checksums'].items():
    raw=(ROOT/name).read_bytes();raw=raw.decode('utf-8-sig').replace('\r\n','\n').encode() if Path(name).suffix in ['.py','.tex','.md'] else raw
    if sha(raw)!=pin:raise ValueError('Applied FEM source/output changed:'+name)
   for item in done['inputs']:
    if sha(Path(item['path']).read_bytes())!=item['sha256']:raise ValueError('Applied FEM input changed')
   print('FEM replacement already applied;continuing publication without another fit.');return
 for name,pin in PINS.items():
  p=ROOT/name;b=p.read_bytes();t=b.decode('utf-8-sig').replace('\r\n','\n')
  tb=t.encode();blob=hashlib.sha1(b'blob '+str(len(tb)).encode()+b'\0'+tb).hexdigest()
  if sha(b)!=pin and sha(tb)!=pin and blob!=GITPINS.get(name):raise ValueError('Source changed before FEM replacement:'+name)
  original[name]=b;candidates[name]=delegate(t) if name=='hh_figures_v3.py' else payload[name]
  compile(candidates[name],name,'exec')
 texpath=ROOT/'hh_preliminary_analysis.tex';texraw=texpath.read_bytes();t=texraw.decode('utf-8-sig').replace('\r\n','\n')
 if sha(t.encode())!=TEX_HASH:raise ValueError('Manuscript changed before FEM replacement')
 if not a.apply:print('Source pins and candidate syntax pass. Use --apply --build for the complete run.');return
 stage=Path(tempfile.mkdtemp(prefix='fem_pair_',dir=ROOT/'.git'));(stage/'hh_fem_receptor_reconcile.py').write_text(candidates['hh_fem_receptor_reconcile.py'],encoding='utf-8');(stage/'hh_fig_femrecon.py').write_text(candidates['hh_fig_femrecon.py'],encoding='utf-8')
 engine=module('fem_v2_candidate',stage/'hh_fem_receptor_reconcile.py')
 native=engine.selftest();(dest/'native_tests.json').write_text(json.dumps(native,indent=2),encoding='utf-8')
 if sha((ROOT/'hh_hourly_v2.csv').read_bytes())!='0c2d7abd51f1ab8474274ed6fc61b4e1d9802e24c48225e4f9fc226c76d38816':raise ValueError('Hourly observation snapshot changed;no automatic reinterpretation')
 from recover_fem_build import verified_cache
 receipt=verified_cache(dest,a.draws)
 import pandas as pd
 R=pd.read_csv(dest/'paired_bayes_v2.csv');newtex=replacement_tex(t,R)
 fig=module('fem_figure_candidate',stage/'hh_fig_femrecon.py');fig.draw(out=stage/'fig_femrecon.pdf',met=ROOT/'met')
 paper=ROOT/'text_lit/repo/literature/rubin1981_bayesian_bootstrap_cleaned.txt'
 for kind in ['graph','radius']:
  cmd=[sys.executable,'hh_reading_'+kind+'.py',str(paper),'--root',str(dest),'--tag','FEMPAIR','--seed','posterior;model assumptions;observed;parameter']
  cmd+=['--klocal','20','--maxdf','1.0','--top-edges','100000'] if kind=='graph' else ['--cover','1.0','--maxpar','12']
  if run_logged(cmd,dest/(kind+'.txt')):raise RuntimeError('Literature processing failed;source not changed')
 changes={name:value.encode() for name,value in candidates.items()};changes['hh_preliminary_analysis.tex']=newtex.encode()
 for name,addition in [('literature/METHOD_NOTES_v1.md',METHOD),('literature/READING_NOTES_v1.md',READING)]:
  old=(ROOT/name).read_bytes()
  if '## FEM paired reconciliation v2' in old.decode('utf-8-sig'):raise ValueError('Notes already contain this replacement')
  original[name]=old;changes[name]=old+addition.encode()
 original['hh_preliminary_analysis.tex']=texraw
 for suffix in ['pdf','png']:
  name='fig_femrecon.'+suffix;p=ROOT/name;original[name]=p.read_bytes() if p.exists() else None;changes[name]=(stage/name).read_bytes()
 for name,b in original.items():
  p=ROOT/name
  if (p.read_bytes() if p.exists() else None)!=b:raise ValueError('Concurrent edit:'+name)
 for name,b in original.items():
  if b is not None:(stage/(name.replace('/','__')+'.before')).write_bytes(b)
 written=[]
 try:
  for name,b in changes.items():(ROOT/name).write_bytes(b);written.append(name)
  build=ROOT/'met/fem_reconcile_build';build.mkdir(parents=True,exist_ok=True)
  if a.build:
   for i in [1,2]:
    if run_logged(['pdflatex','-halt-on-error','-interaction=nonstopmode','-output-directory='+str(build),'hh_preliminary_analysis.tex'],dest/f'compile{i}.txt'):raise RuntimeError('LaTeX failed')
   log=(build/'hh_preliminary_analysis.log').read_text(encoding='utf-8',errors='replace')
   if re.search(r'LaTeX Warning:.*(?:undefined|multiply defined)|There were undefined',log,re.I):raise RuntimeError('Unresolved LaTeX references')
   warnings=[line for line in log.splitlines() if re.search('Warning:|Overfull|Underfull',line)]
   (dest/'warning_review.txt').write_text('\n'.join(warnings),encoding='utf-8')
   pdf=build/'hh_preliminary_analysis.pdf'
   if not pdf.exists() or not pdf.stat().st_size:raise RuntimeError('Compiled candidate PDF absent')
  if run_logged([sys.executable,'hh_tex_orphan_audit.py','hh_preliminary_analysis.tex','--out',str(dest/'float_links.csv')],dest/'float_links_stdout.txt'):raise RuntimeError('Structural audit failed')
  checksums={name:sha(b.decode('utf-8-sig').replace('\r\n','\n').encode() if Path(name).suffix in ['.py','.tex','.md'] else b) for name,b in changes.items()}
  receipt.update(version='FEMPAIR_V2_1',applied_checksums=checksums,source_applied=True,figure_rendered=True,automated_figure_QA=True,compiled=bool(a.build),warning_review_pending=bool(warnings) if a.build else None,pdf_candidate=str(build/'hh_preliminary_analysis.pdf') if a.build else None,visual_QA=False,mirror=False,published=False,global_manuscript_claims_reconciled=False,source_sha256=sha(newtex.encode()),changed_files=list(changes))
  (dest/'integration.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 except BaseException:
  for name in written:
   p=ROOT/name
   if original[name] is None:p.unlink(missing_ok=True)
   else:p.write_bytes(original[name])
  (dest/'integration.json').write_text(json.dumps(dict(status='INTEGRATION_ROLLED_BACK',calculations_completed=True,source_applied=False,visual_QA=False)),encoding='utf-8')
  raise
 print(json.dumps(receipt,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--apply',action='store_true');p.add_argument('--build',action='store_true');p.add_argument('--draws',type=int,default=6000);a=p.parse_args()
 if a.build and not a.apply:raise ValueError('--build requires --apply')
 if a.draws<1000:raise ValueError('At least1000draws')
 main(a)
