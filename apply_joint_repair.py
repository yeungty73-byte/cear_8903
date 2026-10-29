# Install the reviewed joint-model repair;integrate completed development results.
from pathlib import Path
import argparse,ast,hashlib,importlib.util,json,os,re,subprocess,sys
ROOT=Path(__file__).resolve().parent
DEST=ROOT/'met/joint_v3_repaired'
ORIGINAL_BLOB='b0a6ec9c3aabbb7f42644038803eee0d9bb3cdd2'
BEGIN='% JOINT_V3_REPAIR_BEGIN';END='% JOINT_V3_REPAIR_END'
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(b):return b.decode('utf-8-sig').replace('\r\n','\n')
def blob(t):
 b=t.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def local(p):
 p=Path(p)
 if p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Source not locally staged:'+str(p))
 return p.read_bytes()
def module(p):
 spec=importlib.util.spec_from_file_location('joint_candidate',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def target_span(t):
 if BEGIN in t:
  m=re.search(re.escape(BEGIN)+'.*?'+re.escape(END),t,re.S)
  if not m:raise ValueError('Broken replacement markers')
  return m.start(),m.end(),True
 matches=list(re.finditer(r'\\begin\{derivation\}\{L1 joint model[^}]*\}',t))
 if len(matches)!=1:raise ValueError('Expected one existing L1 joint-model derivation;no manuscript change')
 a=matches[0].start();b=t.find(r'\end{derivation}',matches[0].end())
 if b<0:raise ValueError('Unclosed target derivation')
 b+=len(r'\end{derivation}');old=t[a:b]
 if re.search(r'\\begin\{(?:equation|align)\}',old):raise ValueError('Target contains numbered equations requiring explicit migration')
 return a,b,False

def run_logged(cmd,name):
 print('RUN',' '.join(map(str,cmd)),flush=True)
 with (DEST/name).open('w',encoding='utf-8') as f:p=subprocess.run(cmd,cwd=ROOT,stdout=f,stderr=subprocess.STDOUT)
 if p.returncode:
  s=(DEST/name).read_text(encoding='utf-8',errors='replace');print('\n'.join(s.splitlines()[-35:]));raise RuntimeError('Command failed;see '+name)
READING='''
## Joint v3 repair: dynamic literature expansion
Added an authored review of the Stan User Guide GP,efficiency and time-series chapters and connected it to the preceding reparameterization,SBC and cross-validation review. Source URLs,Git blob identifiers,examined sections and primary-text follow-up targets are recorded in literature/joint_repair_literature_review.txt. These are reviewed documentation passages and an authored synthesis,not a claim to have examined all underlying papers. Implemented consequences:paired latent scales/covariance/coefficient draws,conditional Gaussian algebra,posterior predictive mixtures,training-only preprocessing,development-only blocked assessment,and documented next candidates for persistent episodes. No time-varying volatility model is claimed fitted.
'''
METHOD='''
## Joint v3 repair: explicit implementation and input changes
Replaced hh_l1_joint_v3.py while retaining the Gneiting covariance,seasonal Student-t nu4 observation family,and the v3 priors. Proposal adaptation stops after warmup. Full post-warmup covariance traces support rank Rhat and bulk/tail ESS via ArviZ;retained covariance,omega and beta arrays share iteration IDs. Prediction uses each saved omega,not its mean,and retains latent predictive covariance before adding fresh mixture noise. Prediction intervals use pooled draws;log predictive density uses log-sum-exp and the response-transform Jacobian. The training-fitted Yeo-Johnson power remains conditional;its uncertainty is not propagated.

The new CLI requires --hm80-route. It uses HM80 daily site-minus-background observations and mean-hourly-product predictors and fits routes separately;the legacy summed-route/daily-product adapter is not invoked. Both geometry predictor variants share rows,holdout seed and actual instrument-coordinate covariance approximation. NO2 remains a site-assigned satellite column,not an areal observation operator. Input changes preclude claiming a numerical replication of the legacy v3 result. Assessment is development held-out-week interpolation,not leave-one-week-out refitting or untouched future validation. No class-robust or causal verdict follows from joint-only fits. Full sampler SBC remains incomplete;component oracle tests do not substitute for it. Legacy results and all failed diagnostic results are retained.
'''

def install():
 DEST.mkdir(parents=True,exist_ok=True);payload=json.loads(local(ROOT/'joint_repair_payload.json'));source=ROOT/'hh_l1_joint_v3.py';raw=local(source);old=norm(raw);new=payload['model']
 if blob(old)!=ORIGINAL_BLOB and old!=new:raise ValueError('Joint-model source changed outside this patch')
 compile(new,str(source),'exec');tex=norm(local(ROOT/'hh_preliminary_analysis.tex'));target_span(tex)
 if r'\end{thebibliography}' not in tex:raise ValueError('Bibliography boundary unavailable')
 back=ROOT/'.git/joint_v3_repair_backup';back.mkdir(parents=True,exist_ok=True);candidate=back/'candidate.py';candidate.write_text(new,encoding='utf-8')
 tests=module(candidate).selftest();(DEST/'native_tests.json').write_text(json.dumps(tests,indent=2))
 p=ROOT/'literature/joint_repair_literature_review.txt'
 if p.exists() and norm(local(p))!=payload['review']:raise ValueError('Literature review collision')
 p.write_text(payload['review'],encoding='utf-8')
 for kind in ['graph','radius']:
  cmd=[sys.executable,'hh_reading_'+kind+'.py',str(p),'--root',str(DEST),'--tag','JOINTFIX','--seed','posterior;latent;predictive;model']
  cmd+=['--klocal','20','--maxdf','1.0','--top-edges','100000'] if kind=='graph' else ['--cover','1.0','--maxpar','12']
  run_logged(cmd,kind+'.txt')
 if old!=new:
  p=back/(sha(raw)+'.py')
  if not p.exists():p.write_bytes(raw)
  source.write_text(new,encoding='utf-8')
 for name,note in [('READING',READING),('METHOD',METHOD)]:
  p=ROOT/'literature'/(name+'_NOTES_v1.md');t=norm(local(p));heading=note.splitlines()[1]
  if heading in t:
   if note.strip() not in t:raise ValueError('Master-note collision')
  else:
   with p.open('a',encoding='utf-8',newline='\n') as f:f.write(note)
 (DEST/'installation.json').write_text(json.dumps(dict(status='INSTALLED',model_sha256=sha(new.encode()),literature_expansion=True,empirical_refit_completed=False,full_sampler_SBC_completed=False,baseline_tex_sha256=sha(tex.encode())),indent=2))
 print('Existing model repaired;component tests passed;literature expansion processed.')

def integrate():
 import pandas as pd
 cases=[]
 for geometry in ['centroid','sensor']:
  path=DEST/f'510129_no2_F8_{geometry}_joint';job=json.loads(local(path/'job_complete.json'))
  for name,pin in job['artifacts'].items():
   b=local(path/name);b=b.replace(b'\r\n',b'\n') if Path(name).suffix in ['.csv','.json','.txt','.py','.md'] else b
   if sha(b)!=pin:raise ValueError('Completed result changed:'+name)
  r=json.loads(local(path/'execution.json'));d=pd.read_csv(path/'diagnostics.csv');s=pd.read_csv(path/'predictive_scores.csv').set_index('season');cases.append(dict(geometry=geometry,train=r['training_rows'],test=r['test_rows'],max_rhat=float(d.rhat.max()),min_bulk_ESS=float(d.ess_bulk.min()),min_tail_ESS=float(d.ess_tail.min()),coverage95=float(s.loc['all','coverage95']),mean_log_predictive_density=float(s.loc['all','mean_log_predictive_density']),numerical_checks_pass=r['numerical_checks_pass'],predictive_screen_pass=r['predictive_screen_pass']))
 A=pd.read_csv(DEST/'510129_no2_F8_centroid_joint/design_and_split.csv');B=pd.read_csv(DEST/'510129_no2_F8_sensor_joint/design_and_split.csv')
 if not A[['day','site','outcome','training','week']].equals(B[['day','site','outcome','training','week']]):raise ValueError('Geometry variants differ in observed/split support')
 result=pd.DataFrame(cases);result.to_csv(DEST/'comparison.csv',index=False)
 source=ROOT/'hh_preliminary_analysis.tex';raw=local(source);t=norm(raw)
 baseline=json.loads(local(DEST/'installation.json'))['baseline_tex_sha256']
 if sha(t.encode())!=baseline:raise ValueError('Manuscript changed during the long fit;no automatic merge')
 a,b,already=target_span(t);old=t[a:b];anchors='\n'.join(re.findall(r'\\label\{[^}]+\}',old))
 body=r'''\begin{derivation}{L1 joint model: corrected posterior propagation and evaluation}
\dgoal{Repair the joint posterior and predictive calculation before interpreting a diagnostic change as evidence about the observation law.}
'''+anchors+'\n'+r'''\dlw{\textsc{Law.} Standardized transformed daily excess follows a regression plus a Gneiting Gaussian process and seasonal Student-$t_4$ noise.}{The v3 covariance and priors are retained;the training-fitted response transformation remains a plug-in,not a sampled parameter.}
\dlw{\textsc{Covariance.}}{$C(h,u)=\sigma^2\psi^{-1}\exp(-ch\psi^{-b/2})$,with $\psi=1+A|u|^{2\alpha}$;distance is in kilometres and lag in days.}
\dlw{\textsc{Priors.}}{$\beta\sim N(0,10I)$;each of $\sigma$, $\tau_{\rm cool}$ and $\tau_{\rm warm}$ has a half-normal $(0,1)$ prior on the model scale.}
\dlw{\textsc{Ranges.}}{$\log c$ is uniform on $[\log .05,\log 2]$;$\log A$ on $[\log(1/60),\log 2]$;$\alpha\sim\operatorname{Beta}(2,2)$ and $b\sim U(0,1)$.}
\dlw{\textsc{Mixture.}}{$\omega_i\sim\operatorname{Gamma}(2,2)$,shape and rate,and $\epsilon_i\mid\omega_i\sim N(0,\tau_{\rm season(i)}^2/\omega_i)$. A fixed numerical GP nugget of $10^{-9}$ is recorded,not tuned to achieve coverage.}
\dlw{\textsc{Input.} Route 510129,FHWA 8--13,three site-assigned NO$_2$ series.}{HM80 daily means of hourly kernel--traffic products replace products of unmatched daily means. This is not a numerical replication of the old summed-route design. Routes are not summed.}
\dlw{\textsc{Geometry.} Centroid and sensor predictor variants share observations and held-out weeks.}{Both covariance matrices use the stored instrument coordinates. Site-assigned satellite columns still require separate areal-support assessment.}
\dlw{\textsc{Posterior.} Covariance,latent-scale and coefficient draws retain shared iteration identity.}{Proposal adaptation ends at warmup. Averaged latent scales do not replace the joint posterior.}
\dlw{\textsc{Prediction.} Draw the conditional latent field and observation noise,then form intervals from pooled draws.}{Predictive densities use log-sum-exp. No average of per-draw interval hits or fictitious leave-one-week-out refit is used.\cite{stan_joint_repair}}
'''
 for r in cases:
  body+=r'\dlw{\textsc{'+r['geometry'].capitalize()+r'.} '+f"Coverage {r['coverage95']:.3f}; maximum rank $\\widehat R$ {r['max_rhat']:.3f}; minimum bulk ESS {r['min_bulk_ESS']:.0f}; minimum tail ESS {r['min_tail_ESS']:.0f}."+'}{'+f"Numerical checks: {'pass' if r['numerical_checks_pass'] else 'fail'}. Predictive screen: {'pass' if r['predictive_screen_pass'] else 'fail'}."+'}\n'
 body+=r'''\dlw{\textsc{Assessment.} This is development held-out-week interpolation,not untouched future validation.}{The full sampler has not completed simulation-based calibration. Conditional-Gaussian component tests and empirical predictive checks answer different questions.}
\dlw{\textsc{History.} Earlier v3 and week-weighted results remain separate versioned analyses.}{They are not marginals of this revised fit,and their verdict labels are not transferred to it. The next residual candidate depends on corrected diagnostics,not a preferred coefficient sign.}
\dconclusion{The repaired fit reports uncertainty and diagnostic failures without converting convergence or predictive performance into source attribution. Joint-only fits establish no class robustness;no connector-specific causal verdict is released.}
\end{derivation}'''
 replacement=BEGIN+'\n'+body+'\n'+END;t=t[:a]+replacement+t[b:]
 bib="\\bibitem{stan_joint_repair} Stan Development Team, ``Stan User's Guide: Gaussian processes, efficiency tuning, simulation-based calibration, cross-validation, and time-series models,'' online documentation. \\url{https://github.com/stan-dev/docs/tree/HEAD/src/stan-users-guide}."
 if r'\bibitem{stan_joint_repair}' not in t:t=t.replace(r'\end{thebibliography}',bib+'\n'+r'\end{thebibliography}',1)
 back=ROOT/'.git/joint_v3_repair_backup';p=back/(sha(raw)+'.tex')
 if not p.exists():p.write_bytes(raw)
 build=ROOT/'met/joint_v3_repaired_build';build.mkdir(exist_ok=True)
 try:
  source.write_text(t,encoding='utf-8')
  for i in [1,2]:run_logged(['pdflatex','-file-line-error','-halt-on-error','-interaction=nonstopmode','-jobname=joint_repair_candidate','-output-directory='+str(build),'hh_preliminary_analysis.tex'],f'compile{i}.txt')
  log=(build/'joint_repair_candidate.log').read_text(encoding='utf-8',errors='replace')
  if re.search(r'LaTeX Warning:.*(?:undefined|multiply defined)|There were undefined',log,re.I):raise RuntimeError('Unresolved LaTeX references')
  warnings=[x for x in log.splitlines() if re.search('Warning:|Overfull|Underfull',x)];(DEST/'warning_review.txt').write_text('\n'.join(warnings),encoding='utf-8')
  pdf=build/'joint_repair_candidate.pdf'
  if not pdf.exists() or not pdf.stat().st_size:raise RuntimeError('No candidate PDF')
  run_logged([sys.executable,'hh_tex_orphan_audit.py','hh_preliminary_analysis.tex','--out',str(DEST/'float_links.csv')],'float_links_stdout.txt')
 except BaseException:source.write_bytes(raw);raise
 (DEST/'integration.json').write_text(json.dumps(dict(status='JOINT_REPAIR_DEVELOPMENT_CHECKPOINT',cases=cases,source_sha256=sha(t.encode()),compiled=True,pdf_candidate=str(pdf),pdf_sha256=sha(pdf.read_bytes()),warning_review_pending=bool(warnings),visual_QA=False,global_claims_reconciled=False,causal_verdict=False,mirror=False),indent=2))
 print(result.to_string(index=False))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--install',action='store_true');p.add_argument('--integrate',action='store_true');a=p.parse_args();os.chdir(ROOT)
 if a.install:install()
 if a.integrate:integrate()
