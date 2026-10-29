"""HM80: multi-pollutant matched-support refits and forward predictive comparison."""
from pathlib import Path
import argparse,json,re,subprocess,sys
import pandas as pd,numpy as np
import hm80_inputs as I
import hm80_refit_core as F
BASE=Path('met/hm80_refits')
SOURCE='c2ef2a2f74fdc7a8b1df2cf2af194eaeb026f0bdc651ea2015a571dbc8ce6a42'

def section(metrics,status):
 t=r"""% HM80_BEGIN
\begin{derivation}{Matched-geometry analytical refits}\phantomsection\label{dr:refits80}
\dgoal{Carry the coordinate correction through the fitted pollutant--traffic associations and compare predictions on observations excluded from training.}
\dlw{\textsc{Scope.} Fit both PM$_{2.5}$ and NO$_2$ at Ogeecheeton,Hudson Hill and Woodville,for each stored route separately.}{The overlapping routes are not summed. FHWA classes 8--13 and 9--13 supply parallel heavy-vehicle definitions,with classes 1--3 as the light-vehicle comparator. Daily class totals are allocated using all-vehicle hourly shares;these are constructed proxies,not observed hourly class counts.}
\dlw{\textsc{Common observations.} Match each pollutant,background,traffic,meteorology and both kernel variants by UTC time before daily averaging.}{PM$_{2.5}$ requires at least six paired hours per day;NO$_2$ requires two. NO$_2$ support is reconstructed from cached meteorological states rather than restricted to HM79's PM availability. A mean of hourly products is used,not the product of unmatched daily means.}
\dlw{\textsc{Specifications.} Compare background/weather,raw traffic,centroid-weighted traffic,sensor-weighted traffic,and heavy-only versions of both weighted models.}{Background concentration,log wind,humidity,temperature,annual harmonics and weekday terms enter all variants. Calendar and scaling choices are common;every fit retains its own reported sample.}
\dlw{\textsc{Bayesian functional.} Draw shared positive weights on 14- and 28-day calendar blocks and refit each variant under the same weights.}{Normalized exponential weights correspond to a Dirichlet posterior on the observed blocks. The target is a penalized linear-projection functional with penalty $10^{-6}$ on standardized non-intercept coefficients,not a Gaussian-error likelihood. Finite observed support and block exchangeability remain assumptions;residual dependence is reported.}
\dlw{\textsc{Forward comparison.} Reserve three successive 56-day test windows and exclude the preceding 14 days from training.}{Each training set contains only earlier data. Standardization uses training data alone;prediction is conditional on contemporaneous covariates,not a forecast of weather or traffic. Report all model errors on identical test days.}
\dlw{\textsc{Evidence limits.} Shared-block loss summaries quantify uncertainty conditional on held-out losses.}{Fewer than 30 blocks permits descriptive screening only. These refits do not validate source attribution,spatial pooling,unobserved community exposures or the withdrawn bounded-departure interval.}
\dconclusion{The corrected geometry is tested inside fitted models and against forward-held-out observations,rather than credited for changing a kernel alone. The recorded results determine predictive performance;no geometry variant is declared superior in advance and no positive coefficient alone identifies freight causation.}
\end{derivation}
\begin{table*}[tp]\centering\footnotesize
\caption{Forward-time predictive comparison on matched test days,FHWA 8--13 definition. Object: observed PM$_{2.5}$ concentrations or NO$_2$ columns at the stored receptor series. Comparison: background,traffic-only,centroid and sensor models with common observations. Rule: report all variants;smaller RMSE indicates lower realized test error,not a causal verdict. All heavy-only and 9--13 sensitivities remain in the analytical outputs. \tabback{sec:checks}{Model and identification checks}}\label{tab:refits80}
\stripesmetx\begin{tabular}{@{}lllrrrrr@{}}\toprule
\headrow Pollutant & Site & Route & Days & Background & Traffic & Centroid & Sensor\\\midrule
"""
 if not metrics.empty:
  q=metrics[(metrics.firstheavy==8)&(metrics.block_days==14)]
  for (pol,site,st),g in q.groupby(['pollutant','site','station']):
   z=g.set_index('variant');label=r'PM$_{2.5}$' if pol=='pm25' else r'NO$_2$'
   t+=f'{label} & {site} & {st} & {int(z.test_days.iloc[0])} & '+' & '.join(f'{z.loc[v,"RMSE"]:.3f}' for v in ['background','traffic_only','centroid','sensor'])+r'\\'+'\n'
 t+=r'\bottomrule\end{tabular}\par\smallskip PM$_{2.5}$ errors use the stored concentration units;NO$_2$ errors use $10^{15}$ column units. Unavailable or failed cells are recorded explicitly rather than replaced by synthetic results.\end{table*}'+'\n% HM80_END\n'
 return t

READING='\n## HM80 reanalysis rather than repeated status edits\n\nExamined hh_diurnal_align.py to verify hourly heavy construction and DST handling;its traffic is daily classified volume allocated by all-vehicle hourly fractions. Examined hh_l1_bb.py and stored NO2 results;Bayesian block regressions and Gaussian space-time models are separate methods with separate validation. Read staged rubin1981_bayesian_bootstrap_cleaned.txt,explicitly a transcription aid:observed-support and model assumptions remain substantive. This implementation uses a defined penalized projection functional and shared calendar-block weights,not a stationary-bootstrap label or an IID-normal confidence interval.\n'
METHOD='\n## HM80 affected-model refit batch\n\nThree receptors,two pollutants,two routes,two heavy definitions,six regression variants;14/28day Bayesian block weighting and three56dayforward test windows with14dayembargo. Common UTC matches;strict class completeness and DST ambiguous hours excluded;no interpolation. Training-only predictor and outcome scaling. All full-fit block counts and residual lag-one-day correlations reported. Predictive models condition on same-hour background/weather/traffic;they are not operational forecasts. Existing kernel state caches are used to avoid restricting NO2 observations by PM missingness. Keep routes separate;do not treat source overlap as independent emission streams. This is a replacement/sensitivity family,not a byte-for-byte rerun of historical L1 preprocessing or a universal validation of all manuscript methods. Other affected branches are tracked separately. No new GPA requests,no raw-data overwrites,no automatic causal promotion.\n'
DEPENDENCIES=[
 {'family':'PM2.5 and NO2 point-receptor weighted regressions','action':'RUN_NOW','reason':'coordinate correction changes predictor'},
 {'family':'heavy-only and F9-13 sensitivity','action':'RUN_NOW','reason':'separate class robustness from geometry'},
 {'family':'forward predictive evaluation','action':'RUN_NOW','reason':'changed weights alone do not demonstrate accuracy'},
 {'family':'full nonseparable GP','action':'REBUILD_AFTER_MATCHED_INPUTS','reason':'point coordinate covariance and predictive-mixture diagnostics require separate tested implementation'},
 {'family':'HH versus non-HH satellite areal contrast','action':'REBUILD_ON_EXACT_MEMBERSHIP','reason':'coarse archived field run had6versus1cells and no population weights;not repaired by point refits'},
 {'family':'network-wide summed road dose','action':'FLOW_ALLOCATION_REQUIRED','reason':'two observed route geometries share639m'},
 {'family':'fixed2010HOLC grade-fragment contrast','action':'RETAIN_SEPARATE','reason':'not calculated using the changed point-coordinate kernel'},
 {'family':'SO2 shutdown chronology','action':'RETAIN_UNLESS_ITS_INPUTS_CHANGE','reason':'different pollutant,source and observation model'},
 {'family':'connector causal effect and joint gains','action':'REASSESS_ONLY_AFTER_IDENTIFICATION','reason':'no gate delivery assumed;prediction improvement alone is insufficient'}]

def call(cmd,name):
 with (BASE/name).open('w',encoding='utf-8') as f:return subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode

def main(a):
 if not Path('.git').is_dir():raise ValueError('Use canonical repository')
 if a.build and not a.apply:raise ValueError('--build requires --apply')
 if a.publish and not a.build:raise ValueError('--publish requires --build')
 source=Path('hh_preliminary_analysis.tex')
 if a.apply and I.sha(source.read_text(encoding='utf-8').encode())!=SOURCE:raise ValueError('Manuscript changed')
 BASE.mkdir(parents=True,exist_ok=True);(BASE/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}',encoding='utf-8');pd.DataFrame(DEPENDENCIES).to_csv(BASE/'dependency_plan.csv',index=False)
 h=I.load_hourly();fits=[];scores=[];statuses=[];inputs=[]
 for st in ['510107','510129']:
  path=I.resolve_station(st)
  for first in [8,9]:
   traffic,trafficmeta=I.traffic(path,first);inputs.append(trafficmeta)
   for code in ['og','hh','wv']:
    for pol in ['pm25','no2']:
     tag=f'{st}_{code}_{pol}_F{first}';meta=dict(station=st,site=code,pollutant=pol,firstheavy=first);print('REFIT',tag,flush=True)
     d,support=I.build_daily(h,st,code,pol,traffic);inputs.append(dict(**meta,**support));d.to_csv(BASE/(tag+'_daily.csv'))
     if len(d)<90:statuses.append(dict(**meta,status='FEWER_THAN_90_DAYS',days=len(d)));continue
     try:
      R=F.blocked_refits(d,a.draws);P,Folds,V=F.forward_compare(d,a.loss_draws)
     except ValueError as e:statuses.append(dict(**meta,status='FAILED_CHECK:'+str(e),days=len(d)));continue
     for key,value in meta.items():R[key]=value;V[key]=value
     fits.append(R)
     if not V.empty:scores.append(V)
     P.to_csv(BASE/(tag+'_predictions.csv'),index=False);Folds.to_csv(BASE/(tag+'_folds.csv'),index=False)
     statuses.append(dict(**meta,status='FITS_EXECUTED',days=len(d),forward_days=len(P)));print('  fitted days',len(d),'forward test days',len(P),flush=True)
 fit=pd.concat(fits,ignore_index=True) if fits else pd.DataFrame();score=pd.concat(scores,ignore_index=True) if scores else pd.DataFrame();status=pd.DataFrame(statuses)
 fit.to_csv(BASE/'coefficient_refits.csv',index=False);score.to_csv(BASE/'forward_comparison.csv',index=False);status.to_csv(BASE/'cell_status.csv',index=False);(BASE/'input_provenance.json').write_text(json.dumps(inputs,indent=2),encoding='utf-8')
 if fit.empty:raise ValueError('No fits completed;see status outputs')
 if I.sha(I.read_local('hh_hourly_v2.csv'))!=I.HOUR_HASH:raise ValueError('Hourly input changed during batch')
 for x in inputs:
  if 'file' in x and I.sha(I.read_local(x['file']))!=x['sha256']:raise ValueError('Traffic input changed during batch')
  if 'kernel_cache' in x and I.sha(I.read_local(x['kernel_cache']))!=x['kernel_sha256']:raise ValueError('Kernel cache changed during batch')
 read='text_lit/repo/literature/rubin1981_bayesian_bootstrap_cleaned.txt'
 for tool in ['graph','radius']:
  cmd=[sys.executable,'hh_reading_'+tool+'.py',read,'--root',str(BASE),'--tag','HM80','--seed','posterior;model assumptions;observed;parameter']
  cmd+=['--klocal','20','--maxdf','1.0','--top-edges','100000'] if tool=='graph' else ['--cover','1.0','--maxpar','12']
  if call(cmd,tool+'.log'):raise RuntimeError('Reading failed')
 receipt=dict(status='REFIT_BATCH_EXECUTED',cells_requested=24,cells_fitted=int((status.status=='FITS_EXECUTED').sum()),coefficient_rows=len(fit),predictive_rows=len(score),draws=a.draws,loss_draws=a.loss_draws,all_families_reworked=False,causal_verdict=False,applied=False,compiled=False,visual_QA=False,mirror=False)
 if a.apply:
  raw=source.read_bytes();t=raw.decode('utf-8').replace('\r\n','\n')
  if I.sha(t.encode())!=SOURCE:raise ValueError('Manuscript changed during refit')
  anchor=r'\hypertarget{chk:C2}'
  if t.count(anchor)!=1 or 'dr:refits80' in t:raise ValueError('Source insertion collision')
  new=t.replace(anchor,section(score,status)+'\n'+anchor,1).replace(r'\label{sec:checks}',r'\label{sec:checks}'+'\n'+r'\noindent The \hyperref[dr:refits80]{matched-geometry refit batch} carries the new predictors into pollutant models and forward-held-out comparisons;it does not convert predictive performance into source attribution.\par'+'\n',1)
  plans=[]
  for kind,n in [('READING',READING),('METHOD',METHOD)]:
   p=Path('literature')/(kind+'_NOTES_v1.md')
   if '## HM80 ' in p.read_text(encoding='utf-8'):raise ValueError('Note collision')
   plans.append((p,n))
  backup=Path('.git/hm80_backup');backup.mkdir(exist_ok=True);b=backup/(I.sha(raw)+'.tex')
  if not b.exists():b.write_bytes(raw)
  source.write_bytes(new.encode())
  for p,n in plans:
   with p.open('a',encoding='utf-8',newline='\n') as stream:stream.write(n)
  receipt.update(applied=True,source_sha256=I.sha(new.encode()))
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if a.build:
  import hh_tex_hygiene as hygiene
  for i in [1,2]:
   if call([sys.executable,'hh_tex_hygiene.py','--dry'],f'hygiene{i}.txt'):raise RuntimeError('Hygiene failed')
   if hygiene.run(new)[0]!=new:raise ValueError('Hygiene requests additional edits')
   rc=call(['pdflatex','-halt-on-error','-interaction=nonstopmode',str(source)],f'compile{i}.txt');log=source.with_suffix('.log').read_text(encoding='utf-8',errors='replace');lines=new.splitlines();warnings=[]
   for m in re.finditer(r'(?m)^.*(?:Warning:|Overfull|Underfull|^!).*(?:\n[^\n]*){0,4}',log):
    block=m[0];warnings.append(block)
    for n in set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',block))):warnings.append('\n'.join(f'{j+1}: {lines[j]}' for j in range(max(0,n-3),min(len(lines),n+2))))
   (BASE/f'warning_context{i}.txt').write_text('\n\n'.join(warnings),encoding='utf-8')
   if rc:raise RuntimeError('Compile failed')
  if re.search('undefined|multiply defined',log,re.I):raise ValueError('Reference failure')
  pdf=source.with_suffix('.pdf')
  if not pdf.exists() or not pdf.stat().st_size:raise ValueError('No PDF')
  receipt.update(compiled=True,pdf_sha256=I.sha(pdf.read_bytes()),warning_review_pending=bool(warnings));(BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(status.to_string(index=False));print(score.to_string(index=False));print(json.dumps(receipt,indent=2))
 if a.publish:
  files=['hm80_refit_suite.py','hm80_inputs.py','hm80_refit_core.py','hh_preliminary_analysis.tex',str(BASE),'literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']
  subprocess.run(['git','add','-f','--',*files],check=True);rc=subprocess.run(['git','diff','--cached','--quiet','--',*files]).returncode
  if rc not in [0,1]:raise RuntimeError('git diff failed')
  if rc:subprocess.run(['git','commit','--only','-m','HM80 matched PM and NO2 refit suite;forward predictive comparison','--',*files],check=True)
  subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True);subprocess.run(['git','push','origin','main'],check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--draws',type=int,default=400);p.add_argument('--loss-draws',type=int,default=2000);p.add_argument('--apply',action='store_true');p.add_argument('--build',action='store_true');p.add_argument('--publish',action='store_true');a=p.parse_args()
 if min(a.draws,a.loss_draws)<100:raise ValueError('At least100draws')
 main(a)
