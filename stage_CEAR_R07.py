'''Stage an additive TeX candidate; never promote or clean existing files.'''
from pathlib import Path
import datetime,difflib,hashlib,importlib.util,json,os,re,shutil,subprocess,sys
import pandas as pd

def stage_text(old,section,bib):
 starts=list(re.finditer(r'(?m)^\\begin\{thebibliography\}',old));ends=list(re.finditer(r'(?m)^\\end\{thebibliography\}',old))
 if len(starts)!=1 or len(ends)!=1 or starts[0].start()>=ends[0].start():raise ValueError('Bibliography boundary is not unique')
 if 'sec:r07synthesis' in old or any(k in old for k in ['r07chazal2021','r07ballester2026','r07maroulas2020']):raise ValueError('R07 label or citation collision')
 i,j=starts[0].start(),ends[0].start()
 return old[:i]+section+'\n'+old[i:j]+bib+'\n'+old[j:]

def table(M):
 P=M[M.model.eq('quadratic_1.0') & M.block_days.eq(28) & M.reference.eq('local_weather_k12')].copy()
 if len(P)!=24 or P.source.nunique()!=24:raise ValueError('Expected 24 unique primary comparisons')
 P=P[P.source.str.contains('_F8_')].sort_values('source');rows=[]
 for r in P.itertuples():
  road,site,pollutant,_=r.source.replace('_daily.csv','').split('_')
  rows.append(f'{road} & {site} & {pollutant} & {r.RMSE:.3f} & {r.reference_minus_model_MSE:.3f} & [{r.conditional_lo:.3f}, {r.conditional_hi:.3f}] '+r'\\')
 return r'''\begin{table*}[tp]
\centering\scriptsize
\caption{Object: primary quadratic prediction losses against the background-and-weather local correction, using the F8 design. Positive loss differences favour the quadratic control. Intervals describe the conditional empirical 28-day block-loss functional, not a parameter posterior or future-performance guarantee. Rule: retain every case and its no-verdict status. Judgement: heterogeneous predictive gains do not identify a source. \hyperref[sec:r07synthesis]{Return to the interpretation.}}
\label{tab:r07prediction}
\begin{tabular}{lllrrl}\toprule
Road & Site & Pollutant & RMSE & Local minus quadratic MSE & Conditional 95\% interval\\\midrule
'''+ '\n'.join(rows)+r'''\bottomrule\end{tabular}
\end{table*}
'''

def main():
 if '--selftest' in sys.argv:
  s='a\n'+r'\begin{thebibliography}{9}'+'\nx\n'+r'\end{thebibliography}'+'\nz';t=stage_text(s,'SECTION','BIB');assert t.index('SECTION')<t.index('thebibliography');assert 'x\nBIB' in t;print('R07 insertion selftest passed');return
 root=Path.cwd();master=root/'hh_preliminary_analysis.tex'
 if subprocess.run(['git','diff','HEAD','--quiet','--','hh_preliminary_analysis.tex']).returncode:raise ValueError('Uncommitted master TeX changes; preserve and review them')
 stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');out=root/'tex_staged'/('R07_'+stamp);out.mkdir(parents=True,exist_ok=False)
 oldbytes=master.read_bytes();old=oldbytes.decode('utf-8').replace('\r\n','\n');(out/'master_before.tex').write_bytes(oldbytes);inputs={}
 for name in ['met/nonlinear_control_R05/conditional_loss.csv','met/response_H0_R06/summary.csv']:inputs[name]=hashlib.sha256(Path(name).read_bytes()).hexdigest()
 M=pd.read_csv('met/nonlinear_control_R05/conditional_loss.csv');H=pd.read_csv('met/response_H0_R06/summary.csv')
 if len(H)!=1632 or not (H.H0_bottleneck<=H.vertex_supnorm_bound+1e-8).all():raise ValueError('R06 summary check failed')
 spec=importlib.util.spec_from_file_location('R06','cear_response_H0_R06.py');R=importlib.util.module_from_spec(spec);spec.loader.exec_module(R);R.reading(out)
 section=Path('R07_synthesis_template.tex').read_text(encoding='utf-8').replace('% R07_GENERATED_TABLE',table(M));bib=Path('R07_bibliography.tex').read_text(encoding='utf-8');candidate=stage_text(old,section,bib)
 candidatepath=out/'hh_preliminary_analysis.tex';candidatepath.write_text(candidate,encoding='utf-8');(out/'manuscript.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),candidate.splitlines(True),fromfile='master',tofile='candidate')),encoding='utf-8')
 shutil.copyfile('hh_tex_hygiene.py',out/'hh_tex_hygiene.py');(out/'tex_staged').mkdir();engine=shutil.which('pdflatex')
 if not engine:raise ValueError('pdflatex unavailable; candidate retained without promotion')
 env=dict(os.environ,TEXINPUTS=str(root).replace('\\','/')+'//'+os.pathsep+os.environ.get('TEXINPUTS',''))
 for n in range(1,4):
  h=subprocess.run([sys.executable,'hh_tex_hygiene.py','--dry'],cwd=out,capture_output=True,text=True);(out/f'hygiene_{n}.txt').write_text(h.stdout+h.stderr,encoding='utf-8')
  if h.returncode:raise ValueError('Hygiene execution failed')
  p=subprocess.run([engine,'-interaction=nonstopmode','-halt-on-error','-file-line-error','hh_preliminary_analysis.tex'],cwd=out,env=env,capture_output=True,text=True);(out/f'compile_{n}.txt').write_text(p.stdout+p.stderr,encoding='utf-8')
  if p.returncode:raise ValueError('Candidate compilation failed; no master file changed')
  shutil.copyfile(out/'hh_preliminary_analysis.log',out/'prelim_log.txt')
 h=subprocess.run([sys.executable,'hh_tex_hygiene.py','--dry'],cwd=out,capture_output=True,text=True);(out/'hygiene_final.txt').write_text(h.stdout+h.stderr,encoding='utf-8')
 log=(out/'hh_preliminary_analysis.log').read_text(errors='replace');warnings=[x for x in log.splitlines() if re.search('Warning|Overfull|Underfull|undefined|multiply defined',x)];(out/'warnings.txt').write_text('\n'.join(warnings),encoding='utf-8')
 if master.read_bytes()!=oldbytes:raise ValueError('Master changed concurrently')
 for name,digest in inputs.items():
  if hashlib.sha256(Path(name).read_bytes()).hexdigest()!=digest:raise ValueError('Analytic input changed during staging')
 rec=dict(status='COMPILED_CANDIDATE_REQUIRES_WARNING_AND_VISUAL_REVIEW',master_sha256=hashlib.sha256(oldbytes).hexdigest(),inputs=inputs,candidate_sha256=hashlib.sha256(candidatepath.read_bytes()).hexdigest(),warnings=len(warnings),visual_QA=False,promoted=False)
 (out/'execution.json').write_text(json.dumps(rec,indent=2));print(json.dumps(dict(directory=str(out),**rec),indent=2))
if __name__=='__main__':main()
