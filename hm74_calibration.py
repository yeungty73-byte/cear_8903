"""HM74: simulation-conditioned interval stress test; no causal-effect refit."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,re,subprocess,sys
import numpy as np,pandas as pd
import hm74_core as C
from hm74_flagfix import audit_legacy_flags
# HM74A retained-support flag audit
BASE=Path('met/hm74_calibration')
SOURCE='f51cd65715a679992e63a52442ebd36b8c9e58ef0985a8b1dcd0b6fabe62fa5c'
MODEL='3aafef556b582267f3c59bc0dead6a43859e340a'
def sha(b):return hashlib.sha256(b).hexdigest()
def actual_design(site,xi):
 p=Path('hh_model.py');b=p.read_text(encoding='utf-8').encode()
 if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!=MODEL:raise ValueError('Legacy model code changed')
 source=Path('hh_hourly_v2.csv')
 if getattr(source.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Online-only hourly input;no hydration authorized')
 input_hash=sha(source.read_bytes())
 import hh_model as HM
 previous=HM.D;HM.D=str(Path.cwd())+os.sep
 try:H=HM.load()
 finally:HM.D=previous
 if H.t.isna().any() or H.t.duplicated().any() or not H.t.is_monotonic_increasing:raise ValueError('Invalid hourly order or keys')
 if xi=='none':regional=pd.Series(0.,index=H.index)
 elif xi=='tybee':regional=H.a_tybee
 else:regional=H[[f'a_{o}' for o in HM.SITES if o!=site]].mean(axis=1,skipna=True)
 port=(~H.calm_b)&(HM.angdiff(H.drct,HM.bearing(HM.SITES[site],HM.P))<=HM.HALF)
 keep=H[f'pm25_{site}'].notna()&regional.notna()&H.drct.notna()&H.ws_ms.notna();d=H.loc[keep].copy()
 flag_report=audit_legacy_flags(H,keep)
 X=pd.DataFrame({'post':d.post,'portXpost':(port[keep]&(d.post==1)).astype(float),'smoke':d.smoke_b},index=d.index)
 if xi!='none':X.insert(0,'xi',regional[keep])
 X=pd.concat([X,pd.get_dummies(d.hod.astype(str)+'_'+d.mon.astype(str),dtype=float),pd.get_dummies(d.met_cell,prefix='m',drop_first=True,dtype=float)],axis=1)
 k=list(X.columns).index('portXpost');dates=pd.to_datetime(d.date);day=(dates-dates.min()).dt.days.to_numpy();P=C.prepare(X.to_numpy(float),k,day);y=d[f'pm25_{site}'].to_numpy(float)
 if not np.isfinite(y).all():raise ValueError('Nonfinite outcome')
 estimate=float(P['a']@y);res=y-P['Q']@(P['Q'].T@y);se=float(C.score_se(P,res[:,None],1)[0]);legacy=HM.fit_site(H,site,xi)
 if not np.isclose(estimate,legacy['delta'],rtol=1e-7,atol=1e-8) or not np.isclose(se,legacy['se'],rtol=1e-6,atol=1e-8):raise ValueError('Estimator or CR1 reproduction failed')
 if sha(source.read_bytes())!=input_hash:raise ValueError('Hourly input changed during preparation')
 meta=dict(scope='ACTUAL_RECORDED_DESIGN_SIMULATED_OUTCOMES',site=site,xi=xi,observations=len(y),observed_days=len(np.unique(day)),calendar_days=P['D'],rank=P['rank'],legacy_delta=estimate,legacy_day_CR1_se=se,legacy_model_blob=MODEL,input_sha256=input_hash,support_sha256=sha(pd.DatetimeIndex(d.t).asi8.astype('<i8').tobytes()),regional_covariate_fixed=True,missingness_conditioned_not_modelled=True,flag_audit=flag_report)
 return P,meta

def section(R,meta):
 s=r"""% HM74_BEGIN
\begin{derivation}{Fixed-design interval stress test}\phantomsection\label{dr:calibration74}
\dgoal{Measure how often the stated interval procedure covers a known injected coefficient, conditional on the recorded design and an explicit simulated error law.}
\dlw{\textsc{Design.} The Ogeecheeton model with the Tybee covariate retains its observed time controls, meteorological cells, timestamps and complete-case mask.}{The empirical coefficient and day-cluster standard error are reproduced before simulation. The target coefficient in the simulated outcomes is zero; no environmental effect is re-estimated here.}
\dlw{\textsc{Errors.} $\epsilon_i=\sqrt{0.8}\,g_{d(i)}+\sqrt{0.2}\,u_i$, where $g_d=\rho g_{d-1}+\sqrt{1-\rho^2}\,z_d$.}{Independent innovations have mean zero and unit variance; normal, standardized Student-$t_3$ and standardized lognormal laws are tested at $\rho\in\{0,0.7,0.9\}$. The weights and laws are stress assumptions, not estimates of the true error process.}
\dlw{\textsc{Procedure.} Full least-squares coefficients and residuals are recomputed by projection for each simulated outcome at the fixed design.}{The original CR1 construction is retained, then evaluated with 1-, 3-, 7- and 14-day calendar groups and multiplier 1.96. The known-covariance normal band is a simulation benchmark, not a usable empirical interval.}
\dlw{\textsc{Monte Carlo uncertainty.} If $K$ of $R$ independent repetitions cover the injected coefficient, $K\mid q\sim\operatorname{Binomial}(R,q)$.}{A $\operatorname{Beta}(1,1)$ prior gives $q\mid K,R\sim\operatorname{Beta}(K+1,R-K+1)$. This posterior concerns simulation coverage, not the study's causal effect.}
\dlw{\textsc{Scope.} The observed design and constructed Tybee covariate are held fixed.}{Calibration error, endogenous regressors, uncertainty in the nuisance construction and selection of the observation mask are not modeled. The Student-$t_3$ stress law does not satisfy a finite-fourth-moment requirement. Large-sample covariance consistency is not a finite-sample coverage certificate \cite{driscoll1998,bertrand2004}.}
\dconclusion{The experiment evaluates the chosen interval under explicitly generated errors on the recorded design. It neither selects a grouping by its most favorable result nor validates the true CEAR error law; the bounded-departure interval remains without an inferential interpretation.}
\end{derivation}
\begin{table*}[tp]\centering\footnotesize
\caption{Coverage of nominal 95\% bands under Gaussian simulated errors on the recorded Ogeecheeton--Tybee design. Object: independent simulated outcomes with a known zero coefficient. Comparison: calendar-group CR1 bands and a known-covariance benchmark under identical generated outcomes. Rule: retain every grouping and distinguish simulation performance from empirical validity. The full output also reports heavy-tailed and skewed laws and posterior uncertainty in simulation coverage. \tabback{sec:checks}{Model and identification checks}}\label{tab:calibration74}
\stripesmetx\begin{tabular}{@{}lrrrrr@{}}\toprule
\headrow Daily $\rho$ & 1 day & 3 days & 7 days & 14 days & Known covariance\\\midrule
"""
 for rho in [0.,.7,.9]:
  q=R[(R.innovation_law=='normal')&(R.rho==rho)].set_index('method');v=[100*q.loc[m,'coverage'] for m in ['CR1_1day','CR1_3day','CR1_7day','CR1_14day','known_covariance_normal_band']];s+=f'{rho:g} & '+' & '.join(f'{z:.2f}\\%' for z in v)+r'\\'+'\n'
 s+=r'\bottomrule\end{tabular}\par\smallskip'+'\n'
 s+=f"Recorded design: {meta['observations']:,} observations, {meta['observed_days']:,} observed days, rank {meta['rank']}; "+str(int(R.repetitions.iloc[0]))+r' repetitions per error-law scenario. Five hundred burn-in days are discarded; seed 74.\end{table*}'+'\n% HM74_END\n'
 return s

def apply_source(t,body):
 if '% HM74_BEGIN' in t:
  if body not in t:raise ValueError('Existing HM74 differs')
  return t
 if sha(t.encode())!=SOURCE:raise ValueError('Manuscript changed;refuse overwrite')
 anchor=r'\hypertarget{chk:C2}'
 if t.count(anchor)!=1:raise ValueError('Insertion anchor changed')
 t=t.replace(anchor,body+'\n'+anchor,1)
 anchor=r'\label{sec:checks}'
 t=t.replace(anchor,anchor+'\n'+r'\noindent The \hyperref[dr:calibration74]{fixed-design stress experiment} tests a stated interval procedure under known generated errors; it does not certify the empirical error law.\par'+'\n',1)
 keys=set(re.findall(r'\\bibitem\{([^}]+)\}',t));used={x.strip() for g in re.findall(r'\\cite(?:\[[^\]]*\])*\{([^}]+)\}',t) for x in g.split(',')};labels=re.findall(r'\\label\{([^}]+)\}',t)
 if used-keys or len(labels)!=len(set(labels)):raise ValueError('Citation or label failure')
 return t
READING='\n## HM74 covariance conditions and coverage experiment\n\nExamined staged Driscoll-Kraay1998 text,blob89a4b5a5433ab686efd86f7237a2758a41e2a865,returned pp1-6:large-time asymptotics,mixing and moment conditions,covariance stationarity for estimator normality. This does not validate a finite-sample interval by citation alone. Revisited HM73 Bertrand-Duflo-Mullainathan radius selection,especially extracted p17:their state-block bootstrap preserves whole state time series and refits the model;it is not evidence that one-day blocks suffice in CEAR. Li et al2023,chapter4,pp174-179 distinguishes the regression error law and coefficient covariance.\n'
METHOD='\n## HM74 conditional-design interval stress test\n\nRules before runs:one Ogeecheeton-Tybee site design,zero injected target,normal,t3 and standardized-lognormal innovations,daily AR0,0.7,0.9;variance allocation0.8daily/0.2hourly;500burn-in days;CR1 calendar groups1,3,7,14days,critical multiplier1.96. Known-covariance normal band is an oracle benchmark only. Student-t3 has infinite fourth moment and is a stress outside such moment conditions. Do not choose a grouping for favorable results. Coverage uncertainty uses independent Monte Carlo repetitions and Beta(1,1) prior.\n\nNative synthetic design140days560observations,2000repetitions/scenario:Gaussian day-CR1 coverage0.9320,0.6865,0.6410 at AR0,0.7,0.9;oracle0.9485,0.9440,0.9490. Native OLS coefficient and legacy CR1 algebra verified directly. These are NOT actual CEAR-design results. Local actual-design mode verifies hh_model.py blob3aafef556b582267f3c59bc0dead6a43859e340a,reproduces the original coefficient and SE,and redirects its stale home-directory input root in memory to the canonical repository without editing the legacy file. The recorded missingness and derived regional covariate are fixed,not simulated. No GPA acquisition or new causal fit.\n'
def run_command(args,name):
 with (BASE/name).open('w',encoding='utf-8') as f:return subprocess.run(args,stdout=f,stderr=subprocess.STDOUT).returncode

def main(a):
 if a.apply and not a.actual_design:raise ValueError('Synthetic results cannot enter the empirical manuscript table')
 if a.build and not a.apply:raise ValueError('--build requires --apply')
 if a.publish and not a.build:raise ValueError('--publish requires --build')
 if a.apply and (a.site!='ogeecheeton' or a.xi!='tybee'):raise ValueError('Current narrative is scoped to Ogeecheeton-Tybee')
 if a.actual_design and not Path('.git').is_dir():raise ValueError('Use canonical repository')
 if a.apply:
  existing=Path('hh_preliminary_analysis.tex').read_text(encoding='utf-8')
  if '% HM74_BEGIN' not in existing and sha(existing.encode())!=SOURCE:raise ValueError('Manuscript changed before simulation')
 BASE.mkdir(parents=True,exist_ok=True);(BASE/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}',encoding='utf-8')
 if a.actual_design:
  print('Preparing the recorded design and checking the legacy estimator...',flush=True)
  P,meta=actual_design(a.site,a.xi)
 else:
  X,k,day=C.synthetic_design();P=C.prepare(X,k,day);meta=dict(scope='SYNTHETIC_DESIGN',observations=len(day),observed_days=len(np.unique(day)),rank=P['rank'])
 print('Design prepared:',json.dumps(meta),flush=True)
 if a.actual_design:
  source='text_lit/repo/literature/1998 Consistent Covariance Matrix Estimation with Spatially Dependent Panel Data.txt'
  for tool in ['graph','radius']:
   cmd=[sys.executable,'hh_reading_'+tool+'.py',source,'--root',str(BASE),'--tag','HM74','--seed','covariance;mixing;time dimension;finite sample;normality']
   cmd+=['--klocal','30','--maxdf','0.95','--top-edges','100000'] if tool=='graph' else ['--cover','1.0','--maxpar','12']
   if run_command(cmd,tool+'.log'):raise RuntimeError('Reading pipeline failed')
 R=C.experiment(P,R=a.replicates,chunk=a.chunk,scope=meta['scope'],progress=True);R.to_csv(BASE/('actual_design_stress.csv' if a.actual_design else 'synthetic_stress.csv'),index=False)
 receipt=dict(**meta,repetitions=a.replicates,chunk=a.chunk,seed=74,actual_design_run=a.actual_design,applied=False,compiled=False,visual_QA=False,all_intervals_calibrated=False,new_causal_fit=False,mirror=False,code_sha256=sha(Path(__file__).read_bytes()),core_sha256=sha(Path('hm74_core.py').read_bytes()))
 if a.actual_design:
  if sha(Path('hh_hourly_v2.csv').read_bytes())!=meta['input_sha256']:raise ValueError('Input changed during simulation')
 if a.apply:
  f=Path('hh_preliminary_analysis.tex');raw=f.read_bytes();t=raw.decode('utf-8').replace('\r\n','\n');body=section(R,meta);new=apply_source(t,body)
  plans=[]
  for kind,note in [('READING',READING),('METHOD',METHOD)]:
   p=Path('literature')/(kind+'_NOTES_v1.md');s=p.read_text(encoding='utf-8')
   if '## HM74 ' in s:
    if note.strip() not in s:raise ValueError('Note collision')
   else:plans.append((p,note))
  backup=Path('.git/hm74_backup');backup.mkdir(exist_ok=True);b=backup/(sha(raw)+'.tex')
  if not b.exists():b.write_bytes(raw)
  f.write_bytes(new.encode())
  for p,note in plans:
   with p.open('a',encoding='utf-8',newline='\n') as stream:stream.write(note)
  receipt.update(applied=True,source_sha256=sha(new.encode()))
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if a.build:
  import hh_tex_hygiene as hygiene
  for i in [1,2]:
   if run_command([sys.executable,'hh_tex_hygiene.py','--dry'],f'hygiene{i}.txt'):raise RuntimeError('Hygiene failed')
   if hygiene.run(f.read_text(encoding='utf-8'))[0]!=new:raise ValueError('Further hygiene edits require review')
   rc=run_command(['pdflatex','-halt-on-error','-interaction=nonstopmode',str(f)],f'compile{i}.txt');log=f.with_suffix('.log').read_text(encoding='utf-8',errors='replace');lines=new.splitlines();contexts=[]
   for m in re.finditer(r'(?m)^.*(?:Warning:|Overfull|Underfull|^!).*(?:\n[^\n]*){0,4}',log):
    block=m[0];contexts.append(block)
    for n in set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',block))):contexts.append('\n'.join(f'{j+1}: {lines[j]}' for j in range(max(0,n-3),min(len(lines),n+2))))
   (BASE/f'warning_context{i}.txt').write_text('\n\n'.join(contexts),encoding='utf-8')
   if rc:raise RuntimeError('Compile failed')
  if re.search('undefined|multiply defined',log,re.I):raise ValueError('References unresolved')
  pdf=f.with_suffix('.pdf')
  if not pdf.exists() or not pdf.stat().st_size:raise ValueError('No PDF')
  receipt.update(compiled=True,pdf_sha256=sha(pdf.read_bytes()),warning_review_pending=bool(contexts))
  (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(R[['innovation_law','rho','method','coverage','coverage_posterior_lo95','coverage_posterior_hi95']].to_string(index=False));print(json.dumps(receipt,indent=2))
 if a.publish:
  files=['hm74_calibration.py','hm74_core.py','hm74_flagfix.py','hh_preliminary_analysis.tex',str(BASE),'literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']
  subprocess.run(['git','add','-f','--',*files],check=True);rc=subprocess.run(['git','diff','--cached','--quiet','--',*files]).returncode
  if rc not in [0,1]:raise RuntimeError('git diff failed')
  if rc:subprocess.run(['git','commit','--only','-m','HM74 fixed-design interval stress experiment;conditional simulation only','--',*files],check=True)
  subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True);subprocess.run(['git','push','origin','main'],check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--actual-design',action='store_true');p.add_argument('--site',default='ogeecheeton');p.add_argument('--xi',default='tybee',choices=['none','tybee','loo']);p.add_argument('--replicates',type=int,default=400);p.add_argument('--chunk',type=int,default=8);p.add_argument('--apply',action='store_true');p.add_argument('--build',action='store_true');p.add_argument('--publish',action='store_true');a=p.parse_args()
 if a.replicates<100 or a.chunk<1:raise ValueError('Invalid repetition or chunk count')
 main(a)
