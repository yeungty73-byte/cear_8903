"""Install a same-target sampler experiment;run results remain separate from the admitted model."""
from pathlib import Path
import argparse,ast,hashlib,importlib.util,json,os,re,subprocess,sys
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parent;DEST=ROOT/'met/sampler_pilot'
BASE_BLOB='d79ae287378945577e2e86825a94d98234440690'
MARK='# SAMPLER_PILOT_ESIS_V1'

def norm(b):return b.decode('utf-8-sig').replace('\r\n','\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def gitblob(t):
 b=t.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def local(p):
 p=Path(p)
 if p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged:'+str(p))
 return p.read_bytes()
def module(p):
 s=importlib.util.spec_from_file_location('sampler_candidate',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def patch(t,addon):
 if t.count('def sample_chain(')!=1 or t.count("if __name__=='__main__':main()")!=1:raise ValueError('Unexpected source structure')
 protected=['to_theta','inv_yj','log_prior','gneiting','factor','beta_moments','conditional_gp','transform_response','design','load_hm80','predictive','diagnostics']
 before={n.name:ast.dump(n,include_attributes=False) for n in ast.parse(t).body if isinstance(n,ast.FunctionDef) and n.name in protected}
 t=t.replace('def sample_chain(','def sample_chain_mh(',1)
 t=t.replace('proposal_covariance=proposal,acceptance=accepted/iters)','proposal_covariance=proposal,acceptance=accepted/iters,elapsed_seconds=time.monotonic()-t0)',1)
 t=t.replace('def main():\n','def main():\n global SAMPLER\n',1)
 anchor="p.add_argument('--out');a=p.parse_args()"
 if t.count(anchor)!=1:raise ValueError('CLI anchor changed')
 t=t.replace(anchor,"p.add_argument('--out');p.add_argument('--sampler',choices=['mh','elliptical'],default='mh');a=p.parse_args()\n SAMPLER=a.sampler",1)
 t=t.replace("receipt=dict(status='CORRECTED_JOINT_FIT_EXECUTED',","receipt=dict(status='CORRECTED_JOINT_FIT_EXECUTED',sampler=SAMPLER,",1)
 t=t.replace("if __name__=='__main__':main()",addon+"\nif __name__=='__main__':main()",1)
 after={n.name:ast.dump(n,include_attributes=False) for n in ast.parse(t).body if isinstance(n,ast.FunctionDef) and n.name in protected}
 if before!=after:raise AssertionError('Protected model or prediction function changed')
 compile(t,'hh_l1_joint_v3.py','exec');return t

def logged(cmd,name):
 with (DEST/name).open('w',encoding='utf-8') as f:r=subprocess.run(cmd,cwd=ROOT,stdout=f,stderr=subprocess.STDOUT)
 if r.returncode:
  print('\n'.join((DEST/name).read_text(encoding='utf-8',errors='replace').splitlines()[-35:]));raise RuntimeError('Command failed:'+name)

def install():
 DEST.mkdir(parents=True,exist_ok=True);payload=json.loads(local(ROOT/'sampler_pilot_payload.json'))
 old=norm(subprocess.check_output(['git','cat-file','blob',BASE_BLOB],cwd=ROOT))
 if gitblob(old)!=BASE_BLOB:raise ValueError('Base blob mismatch')
 new=patch(old,payload['addon']);path=ROOT/'hh_l1_joint_v3.py';current=norm(local(path))
 if current not in [old,new]:raise ValueError('Joint model changed outside this experiment')
 tex=norm(local(ROOT/'hh_preliminary_analysis.tex'))
 if tex.count('% JOINT_V3_REPAIR_BEGIN')!=1 or tex.count('% JOINT_V3_REPAIR_END')!=1:raise ValueError('Existing joint-model panel unavailable')
 backup=ROOT/'.git/sampler_pilot_backup';backup.mkdir(parents=True,exist_ok=True);candidate=backup/'candidate.py';candidate.write_text(new,encoding='utf-8');m=module(candidate)
 native=m.sampler_selftest();m.SAMPLER='elliptical';native['joint_kernel_tests']=m.selftest();(DEST/'native_tests.json').write_text(json.dumps(native,indent=2))
 note=ROOT/'literature/sampler_pilot_review.txt'
 if note.exists() and norm(local(note))!=payload['review']:raise ValueError('Literature note collision')
 note.write_text(payload['review'],encoding='utf-8')
 for kind in ['graph','radius']:
  command=[sys.executable,'hh_reading_'+kind+'.py',str(note),'--root',str(DEST),'--tag','SAMPLERPILOT','--seed','posterior;prior;sampling;covariance']
  command+=['--klocal','20','--maxdf','1.0','--top-edges','100000'] if kind=='graph' else ['--cover','1.0','--maxpar','12']
  logged(command,kind+'.txt')
 if current!=new:
  p=backup/(sha(local(path))+'.py')
  if not p.exists():p.write_bytes(local(path))
  path.write_text(new,encoding='utf-8')
 notes={'READING':'Examined the Turing elliptical-slice implementation overview and its Murray,Adams and MacKay2010reference,and the prior/MCMC sections of Kastner\'s updated stochvol article/vignette. Scope and primary-text limits are explicit in literature/sampler_pilot_review.txt. This motivates a sampler-only experiment,not a financial observation law for pollution.',
 'METHOD':'Preserve the v3 likelihood,priors,input construction,split,response transform and prediction code. Add Gaussian prior coordinates via exact CDF transforms,two-block elliptical slice updates,and the derived seasonal-scale Gamma interweaving conditional. AST checks protect the existing model functions. Native Jacobian,conditional-density,covariance-invariance and Gaussian-target tests pass before an empirical pilot. The two2000iteration/four-chain sensor-only pilots retain all chains and do not overwrite the14000iteration results. No numerical threshold is lowered,no automatic long rerun is authorized,and a predictive-screen pass cannot validate a nonconverged posterior.'}
 for kind,body in notes.items():
  p=ROOT/'literature'/(kind+'_NOTES_v1.md');entry='\n## Sampler-only pilot ESIS v1\n\n'+body+'\n';t=norm(local(p))
  if entry.strip() not in t:
   if '## Sampler-only pilot ESIS v1' in t:raise ValueError('Master-note collision')
   with p.open('a',encoding='utf-8',newline='\n') as f:f.write(entry)
 (DEST/'installation.json').write_text(json.dumps(dict(status='INSTALLED',model_target_changed=False,sampler_changed=True,baseline_tex_sha256=sha(tex.encode()),empirical_pilot_executed=False),indent=2))
 print('Sampler-only candidate installed;native checks and literature processing completed.')

def finish():
 m=module(ROOT/'hh_l1_joint_v3.py');rows=[];chain_rows=[];correlations=[];frames=[]
 for sampler in ['mh','elliptical']:
  path=DEST/sampler;job=json.loads(local(path/'job_complete.json'))
  for name,pin in job['artifacts'].items():
   if m.artifact_hash(path/name)!=pin:raise ValueError('Completed pilot changed:'+name)
  frame=pd.read_csv(path/'design_and_split.csv');frames.append(frame[['day','site','outcome','training','week']]);diag=pd.read_csv(path/'diagnostics.csv');hyp=diag[diag.parameter.isin(m.NAMES)];seconds=0.
  for k in range(1,5):
   with np.load(path/f'chain_{k}.npz',allow_pickle=False) as c:
    seconds+=float(c['elapsed_seconds']);theta=np.array([m.to_theta(z) for z in c['z_raw']])
    for j,name in enumerate(m.NAMES):chain_rows.append(dict(sampler=sampler,chain=k,parameter=name,mean=float(theta[:,j].mean()),sd=float(theta[:,j].std()),median=float(np.median(theta[:,j]))))
    for representation,values in [('physical_parameters',theta),('stored_z',c['z_raw'])]:
     corr=np.corrcoef(values.T)
     names=m.NAMES if representation=='physical_parameters' else ['log_sigma','log_tau_cool','log_sigma_squared_c','log_A','logit_alpha','logit_b','log_tau_warm']
     for i,left in enumerate(names):
      for j,right in enumerate(names):correlations.append(dict(sampler=sampler,chain=k,representation=representation,parameter_i=left,parameter_j=right,correlation=float(corr[i,j])))
  r=json.loads(local(path/'execution.json'));s=pd.read_csv(path/'predictive_scores.csv').set_index('season')
  rows.append(dict(sampler=sampler,sampling_seconds=seconds,max_rhat=float(diag.rhat.max()),min_covariance_bulk_ESS=float(hyp.ess_bulk.min()),min_covariance_tail_ESS=float(hyp.ess_tail.min()),minimum_covariance_bulk_ESS_per_second=float(hyp.ess_bulk.min()/seconds),coverage95=float(s.loc['all','coverage95']),mean_width=float(s.loc['all','mean_width']),mean_log_predictive_density=float(s.loc['all','mean_log_predictive_density']),numerical_checks_pass=r['numerical_checks_pass'],predictive_screen_pass=r['predictive_screen_pass']))
 if not frames[0].equals(frames[1]):raise ValueError('Pilot observation/split mismatch')
 result=pd.DataFrame(rows);result.to_csv(DEST/'pilot_comparison.csv',index=False);pd.DataFrame(chain_rows).to_csv(DEST/'chain_parameter_summaries.csv',index=False);pd.DataFrame(correlations).to_csv(DEST/'parameter_correlations.csv',index=False)
 source=ROOT/'hh_preliminary_analysis.tex';raw=local(source);t=norm(raw);base=json.loads(local(DEST/'installation.json'))['baseline_tex_sha256']
 if sha(t.encode())!=base:raise ValueError('Manuscript changed during pilot;no automatic merge')
 begin='% SAMPLER_PILOT_BEGIN';end='% SAMPLER_PILOT_END'
 insertion=begin+'\n'+r'\dlw{\textsc{Sampler experiment.} Keep the likelihood,priors and observations fixed.}{A two-block elliptical slice sampler operates in Gaussian prior coordinates;an exact scale-interweaving move retains $\tau_g^2/\omega_i$,with $g$ indexing season. This follows the computational strategy discussed in the sampler literature,not a new pollution observation law.\cite{murray2010slice,kastner_stochvol_note}}'+'\n'
 for r in rows:
  insertion+=r'\dlw{\textsc{'+r['sampler']+r' pilot.} Four chains,2,000 iterations,1,000 warmup.}{'+f"Maximum rank $\\widehat R$ {r['max_rhat']:.3f}; minimum covariance bulk ESS {r['min_covariance_bulk_ESS']:.1f}; sampling seconds {r['sampling_seconds']:.0f}. Numerical checks: {'pass' if r['numerical_checks_pass'] else 'fail'}."+'}\n'
 insertion+=r'\dlw{\textsc{Limit.}}{These are shorter computational pilots. A coverage-screen pass does not validate a nonconverged posterior,and no chain is discarded to improve the diagnostics. The previous longer runs remain separately reported;no causal verdict follows.}'+'\n'+end+'\n'
 if begin in t:
  t,n=re.subn(re.escape(begin)+'.*?'+re.escape(end)+'\n',lambda _:insertion,t,flags=re.S)
  if n!=1:raise ValueError('Pilot marker collision')
 else:
  a=t.index('% JOINT_V3_REPAIR_BEGIN');b=t.index('% JOINT_V3_REPAIR_END',a);pos=t.find(r'\dconclusion{',a,b)
  if pos<0:raise ValueError('Joint-model conclusion anchor absent')
  t=t[:pos]+insertion+t[pos:]
 bibs={
 'murray2010slice':"\\bibitem{murray2010slice} I. Murray, R. Adams, and D. MacKay, ``Elliptical slice sampling,'' \\emph{Proceedings of Machine Learning Research}, vol. 9, pp. 541--548, 2010.",
 'kastner_stochvol_note':"\\bibitem{kastner_stochvol_note} G. Kastner, ``Dealing with stochastic volatility in time series using the R package stochvol,'' updated article/vignette source. \\url{https://github.com/gregorkastner/stochvol/blob/HEAD/vignettes/article.Rnw}."}
 for key,bib in bibs.items():
  if r'\bibitem{'+key+'}' not in t:t=t.replace(r'\end{thebibliography}',bib+'\n'+r'\end{thebibliography}',1)
 back=ROOT/'.git/sampler_pilot_backup';p=back/(sha(raw)+'.tex')
 if not p.exists():p.write_bytes(raw)
 build=ROOT/'met/sampler_pilot_build';build.mkdir(exist_ok=True)
 try:
  source.write_text(t,encoding='utf-8')
  for k in [1,2]:logged(['pdflatex','-file-line-error','-halt-on-error','-interaction=nonstopmode','-jobname=sampler_pilot_candidate','-output-directory='+str(build),'hh_preliminary_analysis.tex'],f'compile{k}.txt')
  log=(build/'sampler_pilot_candidate.log').read_text(encoding='utf-8',errors='replace')
  if re.search(r'LaTeX Warning:.*(?:undefined|multiply defined)|There were undefined',log,re.I):raise RuntimeError('Unresolved references')
  warnings=[x for x in log.splitlines() if re.search('Warning:|Overfull|Underfull',x)];(DEST/'warning_review.txt').write_text('\n'.join(warnings),encoding='utf-8')
  pdf=build/'sampler_pilot_candidate.pdf'
  if not pdf.exists() or not pdf.stat().st_size:raise RuntimeError('No candidate PDF')
 except BaseException:source.write_bytes(raw);raise
 (DEST/'integration.json').write_text(json.dumps(dict(status='SAMPLER_PILOT_CHECKPOINT',comparisons=rows,model_target_changed=False,causal_verdict=False,full_sampler_SBC_completed=False,visual_QA=False,warning_review_pending=bool(warnings),pdf_candidate=str(pdf),pdf_sha256=sha(pdf.read_bytes())),indent=2))
 print(result.to_string(index=False))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--install',action='store_true');p.add_argument('--finish',action='store_true');a=p.parse_args();os.chdir(ROOT)
 if a.install:install()
 if a.finish:finish()
