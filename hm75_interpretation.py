"""HM75: interpret stored coverage/width diagnostics;no new simulations or effect fits."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys
import numpy as np,pandas as pd
from scipy.stats import beta
BASE=Path('met/hm75_interpretation')
SOURCE='3b91b9cf2b532e7bb310715da369725eb90a24b2e18413e3def7aee5a6941ab5'
INPUT='205430cfe422b3c4e2ece14b33d4c3167f3939b1'
OLD=r'\dconclusion{The experiment evaluates the chosen interval under explicitly generated errors on the recorded design. It neither selects a grouping by its most favorable result nor validates the true CEAR error law; the bounded-departure interval remains without an inferential interpretation.}'
NEW=r'\dconclusion{The dependent-Gaussian scenarios expose substantial undercoverage of the tested CR1 bands on this recorded design. The result concerns those stipulated error processes, not an estimate of the empirical error law. No grouping or oracle-based correction is promoted; DK3 and the bounded-departure interval are not validated by this experiment.}'
IDENTITY=r'\dlw{\textsc{Method identity.} A three-day calendar cluster is not a Bartlett HAC estimator with lag three.}{The CR1 group-length comparisons in \tabref{tab:calibration74} do not evaluate DK3, a block-bootstrap procedure, or a posterior sensitivity model \cite{driscoll1998}.}'
def sha(b):return hashlib.sha256(b).hexdigest()
def derive(d):
 if len(d)!=45 or d.duplicated(['innovation_law','rho','method']).any():raise ValueError('Unexpected experiment grid')
 if not (d.scope=='ACTUAL_RECORDED_DESIGN_SIMULATED_OUTCOMES').all() or not (d.repetitions==400).all():raise ValueError('Unexpected scope or repetition count')
 if not np.allclose(d.coverage,d.covered/d.repetitions) or not (d.oracle_sd>0).all():raise ValueError('Invalid simulation summaries')
 q=d.copy();q['mean_estimated_se']=q.average_width/3.92;q['mean_se_over_known_sd']=q.mean_estimated_se/q.oracle_sd
 q['posterior_prob_coverage_at_least_095']=beta.sf(.95,q.covered+1,q.repetitions-q.covered+1)
 if not np.allclose(q.loc[q.method=='known_covariance_normal_band','mean_se_over_known_sd'],1,atol=1e-12):raise ValueError('Oracle width identity failed')
 return q

def fragment(q):
 a=q[(q.innovation_law=='normal')&(q.method=='CR1_1day')].sort_values('rho')
 if list(a.rho)!=[0.,.7,.9]:raise ValueError('Gaussian diagnostic rows ambiguous')
 ratios=', '.join(f'{v:.3f}' for v in a.mean_se_over_known_sd)
 line=r'\dlw{\textsc{Scale diagnostic.} For Gaussian innovations at $\rho=0,0.7,0.9$, the ratios of mean estimated standard error to known sampling standard deviation are '+ratios+r', respectively.}{The mean standard errors decrease while the known sampling variability increases. These ratios describe the generated errors; they are neither variance-bias ratios nor correction factors for the empirical interval.}'
 return IDENTITY+'\n'+line+'\n'+NEW

def patch(t,q):
 block=fragment(q)
 if '% HM75_BEGIN' in t:
  if '% HM75_BEGIN\n'+block+'\n% HM75_END' not in t:raise ValueError('HM75 collision')
  return t
 if sha(t.encode())!=SOURCE or t.count(OLD)!=1:raise ValueError('Source changed;refuse overwrite')
 return t.replace(OLD,'% HM75_BEGIN\n'+block+'\n% HM75_END',1)
READING='\n## HM75 covariance-method identity\n\nExamined met/hm74_calibration/graph/1998_Consistent_Covariance_Matrix_Estimation_with_Spatially___HM74_radius_v1.md,blob a1c09f593893a4dfd38501ba8a108f4500b9cdc4,especially extracted p13:the normality argument requires mixing,moments and asymptotic covariance stationarity. The paper defines a time-series HAC covariance construction on cross-sectional average moments. HM74 instead uses disjoint calendar-group CR1;three-day grouping is not DK3. Neither successful compilation nor the oracle benchmark validates the untested HAC implementation.\n'
METHOD='\n## HM75 stored-result interpretation\n\nReuse all45HM74rows;no new simulations or outcome-model estimates. Mean SE=average band width/(2*1.96). Divide by the known DGP sampling SD,not by an empirical CEAR estimate. Gaussian day-CR1 ratios0.927,0.546,0.399 at rho0,0.7,0.9. This is mean(SE)/trueSD,not mean(SE^2)/trueVar;do not square it into a variance-bias estimate. No ad hoc inflation of the empirical0.269706SE. Coverage uncertainty remains Beta(1,1) updated by400independent Monte Carlo outcomes;the probabilities concern simulation coverage only. The precise calm-guard cause was60missing values outside the fitted support;retained flags,raw data and mask were unchanged. Update one existing derivation,without another table or model run.\n'
def call(cmd,name):
 with (BASE/name).open('w',encoding='utf-8') as f:return subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode

def main(a):
 if not Path('.git').is_dir():raise ValueError('Run from canonical repository')
 if a.publish and not a.build:raise ValueError('--publish requires --build')
 BASE.mkdir(parents=True,exist_ok=True);(BASE/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}',encoding='utf-8')
 p=Path('met/hm74_calibration/actual_design_stress.csv');b=p.read_text(encoding='utf-8').encode()
 if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!=INPUT:raise ValueError('Input results changed')
 q=derive(pd.read_csv(p));q.to_csv(BASE/'interval_scale_diagnostic.csv',index=False)
 f=Path('hh_preliminary_analysis.tex');raw=f.read_bytes();t=raw.decode('utf-8').replace('\r\n','\n');new=patch(t,q)
 plans=[]
 for kind,n in [('READING',READING),('METHOD',METHOD)]:
  p=Path('literature')/(kind+'_NOTES_v1.md');s=p.read_text(encoding='utf-8')
  if '## HM75 ' in s:
   if n.strip() not in s:raise ValueError('Note collision')
  else:plans.append((p,n))
 backup=Path('.git/hm75_backup');backup.mkdir(exist_ok=True);b=backup/(sha(raw)+'.tex')
 if not b.exists():b.write_bytes(raw)
 f.write_bytes(new.encode())
 for p,n in plans:
  with p.open('a',encoding='utf-8',newline='\n') as stream:stream.write(n)
 receipt=dict(source_sha256=sha(new.encode()),input_blob=INPUT,new_simulations_run=False,new_causal_fit=False,compiled=False,visual_QA=False,all_intervals_calibrated=False,mirror=False)
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if a.build:
  import hh_tex_hygiene as hygiene
  for i in [1,2]:
   if call([sys.executable,'hh_tex_hygiene.py','--dry'],f'hygiene{i}.txt'):raise RuntimeError('Hygiene failed')
   if hygiene.run(f.read_text(encoding='utf-8'))[0]!=new:raise ValueError('Hygiene requires review')
   rc=call(['pdflatex','-halt-on-error','-interaction=nonstopmode',str(f)],f'compile{i}.txt');log=f.with_suffix('.log').read_text(encoding='utf-8',errors='replace');lines=new.splitlines();contexts=[]
   for m in re.finditer(r'(?m)^.*(?:Warning:|Overfull|Underfull|^!).*(?:\n[^\n]*){0,4}',log):
    block=m[0];contexts.append(block)
    for n in set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',block))):contexts.append('\n'.join(f'{j+1}: {lines[j]}' for j in range(max(0,n-3),min(len(lines),n+2))))
   (BASE/f'warning_context{i}.txt').write_text('\n\n'.join(contexts),encoding='utf-8')
   if rc:raise RuntimeError('Compilation failed;inspect logs')
  if re.search('undefined|multiply defined',log,re.I):raise ValueError('Unresolved references')
  pdf=f.with_suffix('.pdf')
  if not pdf.exists() or not pdf.stat().st_size:raise ValueError('No PDF')
  receipt.update(compiled=True,pdf_sha256=sha(pdf.read_bytes()),warning_review_pending=bool(contexts))
  (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(q[(q.innovation_law=='normal')&(q.method=='CR1_1day')][['rho','coverage','mean_estimated_se','oracle_sd','mean_se_over_known_sd']].to_string(index=False));print(json.dumps(receipt,indent=2))
 if a.publish:
  files=['hm75_interpretation.py','hh_preliminary_analysis.tex',str(BASE),'literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']
  subprocess.run(['git','add','-f','--',*files],check=True);rc=subprocess.run(['git','diff','--cached','--quiet','--',*files]).returncode
  if rc not in [0,1]:raise RuntimeError('git diff failed')
  if rc:subprocess.run(['git','commit','--only','-m','HM75 interval-scale interpretation and CR1 versus HAC distinction','--',*files],check=True)
  subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True);subprocess.run(['git','push','origin','main'],check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--build',action='store_true');p.add_argument('--publish',action='store_true');main(p.parse_args())
