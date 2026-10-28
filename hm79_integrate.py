"""HM79: execute staged sensor/route/geography integration;not another status-only edit."""
from pathlib import Path
import argparse,json,re,subprocess,sys
import numpy as np,pandas as pd
import hm79_core as C
BASE=Path('met/hm79_integration')
SOURCE='735bdc46ae5b442f4aa5ea1e09a8b46468345c64cb6c2896f4af102cb3d91237'

def body(S,report,event):
 t=r"""% HM79_BEGIN
\begin{derivation}{Recomputed sensor--route weights}\phantomsection\label{dr:integration79}
\dgoal{Use the staged boundaries,route lines and hourly meteorology to recompute spatial relationships and isolate the effect of replacing community-centroid receptor coordinates by instrument coordinates.}
\dlw{\textsc{Geographical update.} All nine municipal polygons enter sensor membership and route-proximity calculations.}{Polygon holes and multipart components are preserved. Route length inside each polygon and area within 100,300 and 1,000~m of the stored routes are descriptive infrastructure-proximity measures,not observed emissions or health effects.}
\dlw{\textsc{Physical update.} Recompute the existing line-source kernel at each of the three instrument locations and its corresponding stored centroid.}{Within each pair,the route,wind direction,speed,stability and numerical method are identical. The meander input $\sigma_v=0.5$~m\,s$^{-1}$ is held fixed to isolate coordinate sensitivity;it is not a newly measured turbulence input.}
\dlw{\textsc{Time support.} Use jointly available,nonsmoke PM$_{2.5}$ observation hours with finite wind and supported stability classes.}{The archived hourly meteorology is reused without a current-weather substitution. Missing or unsupported states are excluded and counted. Both coordinate variants use the same hours and the same rounding of wind states.}
\dlw{\textsc{Route overlap.} The two stored route lines share a segment.}{Their station-linked weights are reported separately. Summing them into a network dose requires reconciliation of source geometry and flow allocation to avoid double counting;the present calculation does not allocate truck flow to the shared segment.}
\dlw{\textsc{511GA context.} Previously collected event points are assigned to the municipal polygons and their distances to each stored route are calculated.}{A point is not an event footprint;reported or planned dates do not establish an actual closure duration. The captured records do not constitute a complete pre-opening event history.}
\dlw{\textsc{Interpretation.} The ratio below compares means of deterministic kernel weights over matched observed weather states.}{It is not a concentration ratio from fitted emissions,a causal effect,a Bayesian posterior or predictive validation. No measured pollutant level is changed.}
\dconclusion{Existing inputs support an executed correction to receptor coordinates and updated municipal sensor--route relationships. Whether the corrected weights improve prediction must be tested against held-out observations;the geometry calculation alone does not establish that improvement.}
\end{derivation}
\begin{table*}[tp]\centering\footnotesize
\caption{Sensor-coordinate versus stored-centroid dilution weights on the same observed hours. Object: the existing line-source kernel evaluated at two locations. Comparison: means under identical meteorology and route geometry;ratio is sensor mean divided by centroid mean. Rule: keep each route separate and do not interpret a kernel-weight change as a measured pollution reduction. The comparison quantifies coordinate sensitivity rather than predictive accuracy. \tabback{sec:s83}{Emission and dispersion field}}\label{tab:integration79}
\stripesmetx\begin{tabular}{@{}llrrrr@{}}\toprule
\headrow Route & Receptor & Paired hours & Sensor mean & Centroid mean & Ratio\\\midrule
"""
 for r in S.itertuples():t+=f'{r.station} & {r.receptor} & {r.paired_hours} & {r.sensor_mean:.3g} & {r.centroid_mean:.3g} & {r.ratio_of_means:.3f} '+r'\\'+'\n'
 t+=r'\bottomrule\end{tabular}\par\smallskip'+'\n'
 t+='The common meteorological screen admits '+str(report['eligible_met_hours'])+' hours across '+str(report['unique_met_states'])+r' rounded states before each sensor availability screen; unsupported stability or missing-class rows: '+str(report['unsupported_pg_rows'])+r'. Route IDs identify the stored station-linked lines,not disjoint freight streams. The available 511GA event table contains '+str(event['rows'])+r' captured records;it is used only for point context.\end{table*}'+'\n% HM79_END\n'
 return t
READING='\n## HM79 existing collection paths and physical integration\n\nExamined ga511_poll.py:511GA event/messagesign endpoints,point coordinates,reported/polled timestamps and message-derived travel times. They are not municipal polygons or historical truck trajectories. Examined ksav_pull.py:IEM GA_ASOS SAV METAR/ASOS observations,year caches and UTC processing;do not substitute a new meteorological period for the study record. Both collectors have obsolete home-directory defaults,so this run consumes only pinned canonical inputs rather than invoking those defaults. SAGIS supplies existing municipal boundaries. Examined route-line and point-kernel implementations. Attempts to retrieve two physical text_lit files returned binary responses,not readable text;no new full-text reading of them is claimed. The staged Noelke reading pipeline is repeated locally for observation-support interpretation.\n'
METHOD='\n## HM79 executed geometry and hourly kernel update\n\nUse exact nine municipal polygons,verified instrument coordinates from the literal SITES definition,and the two stored station-linked polylines. Compute sensor membership,route intersection length,polygon distance and polygon area within0.1,0.3,1km of each route;buffer areas use the established local-plane metric. Compute overlap of the route lines before any aggregation. Native route check:shared length0.639364km;Woodville sensor distance to5101290.599925km,centroid0.196053km. Native fixed neutral weather grid12directions x3speeds gives sensor/centroid ratio of grid means0.316945 for that pair;this is not observed-weather weighting.\n\nThe local run uses recorded hourly meteorology and the existing hh_linesource_weight.py total-weight calculation for six receptor-position pairs across two routes. Hold sigma_v0.5m/s and every other kernel choice fixed;round wind identically to the legacy routine. Keep finite,nonsmoke PM availability and supported PG1-6;unsupported classes and missing states counted,not silently mapped to neutral. Write paired hourly weights,state cache,mean differences and source fingerprints. New sensor_weights_hourly.csv retains a downstream-compatible schema but MUST NOT be summed into a network dose before overlap/flow accounting is resolved. No raw data changes,new API requests,population-wide exposure or causal claims.\n'

def command(args,name):
 with (BASE/name).open('w',encoding='utf-8') as f:return subprocess.run(args,stdout=f,stderr=subprocess.STDOUT).returncode

def main(a):
 if not Path('.git').is_dir():raise ValueError('Run inside canonical repository')
 if a.build and not a.apply:raise ValueError('--build requires --apply')
 if a.publish and not a.build:raise ValueError('--publish requires --build')
 f=Path('hh_preliminary_analysis.tex')
 if a.apply and C.sha(f.read_text(encoding='utf-8').encode())!=SOURCE:raise ValueError('Source changed;do not rerun the HM79 insertion blindly')
 texts,hashes=C.verify_inputs();BASE.mkdir(parents=True,exist_ok=True);(BASE/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}',encoding='utf-8')
 meta,sites,routes,polys,lines=C.geometries(texts,BASE);event=C.event_context(polys,lines,BASE);S,report=C.recalculate(meta,sites,routes,BASE)
 C.verify_inputs()
 if C.sha(C.local_bytes('hh_hourly_v2.csv'))!=C.HOUR_HASH:raise ValueError('Hourly source changed during run')
 source='text_lit/extracts/HM67/noelke2022.txt'
 for tool in ['graph','radius']:
  cmd=[sys.executable,'hh_reading_'+tool+'.py',source,'--root',str(BASE),'--tag','HM79','--seed','centroid;area covered;classification;predictive validity']
  cmd+=['--klocal','25','--maxdf','0.95','--top-edges','100000'] if tool=='graph' else ['--cover','1.0','--maxpar','12']
  if command(cmd,tool+'.log'):raise RuntimeError('Reading pipeline failed')
 receipt=dict(status='GEOMETRY_AND_HOURLY_KERNEL_RECOMPUTED',inputs=hashes,meteorology=report,ga511=event,new_kernel_evaluations=True,network_dose_aggregated=False,predictive_accuracy_validated=False,applied=False,compiled=False,visual_QA=False,mirror=False)
 if a.apply:
  raw=f.read_bytes();t=raw.decode('utf-8').replace('\r\n','\n')
  if C.sha(t.encode())!=SOURCE:raise ValueError('Source changed during computation')
  anchor='% HM76_END'
  if t.count(anchor)!=1:raise ValueError('Geometry section end not unique')
  fragment=body(S,report,event);new=t.replace(anchor,anchor+'\n'+fragment,1)
  new=new.replace(r'\label{sec:s83}',r'\label{sec:s83}'+'\n'+r'\noindent The \hyperref[dr:integration79]{recomputed sensor--route comparison} now uses the archived geometry and meteorology directly,without treating a kernel-weight change as validation of a pollution effect.\par'+'\n',1)
  if new.count(r'\label{dr:integration79}')!=1 or new.count(r'\label{tab:integration79}')!=1:raise ValueError('New label collision')
  plans=[]
  for kind,note in [('READING',READING),('METHOD',METHOD)]:
   p=Path('literature')/(kind+'_NOTES_v1.md');old=p.read_text(encoding='utf-8')
   if '## HM79 ' in old:raise ValueError('Notes collision')
   plans.append((p,note))
  backup=Path('.git/hm79_backup');backup.mkdir(exist_ok=True);b=backup/(C.sha(raw)+'.tex')
  if not b.exists():b.write_bytes(raw)
  f.write_bytes(new.encode())
  for p,note in plans:
   with p.open('a',encoding='utf-8',newline='\n') as stream:stream.write(note)
  receipt.update(applied=True,source_sha256=C.sha(new.encode()))
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if a.build:
  import hh_tex_hygiene as hygiene
  for i in [1,2]:
   if command([sys.executable,'hh_tex_hygiene.py','--dry'],f'hygiene{i}.txt'):raise RuntimeError('Hygiene failed')
   if hygiene.run(new)[0]!=new:raise ValueError('Further hygiene changes require review')
   rc=command(['pdflatex','-halt-on-error','-interaction=nonstopmode',str(f)],f'compile{i}.txt');log=f.with_suffix('.log').read_text(encoding='utf-8',errors='replace');lines=new.splitlines();warnings=[]
   for m in re.finditer(r'(?m)^.*(?:Warning:|Overfull|Underfull|^!).*(?:\n[^\n]*){0,4}',log):
    block=m[0];warnings.append(block)
    for n in set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',block))):warnings.append('\n'.join(f'{j+1}: {lines[j]}' for j in range(max(0,n-3),min(len(lines),n+2))))
   (BASE/f'warning_context{i}.txt').write_text('\n\n'.join(warnings),encoding='utf-8')
   if rc:raise RuntimeError('Compilation failed;outputs retained')
  if re.search('undefined|multiply defined',log,re.I):raise ValueError('Unresolved references')
  pdf=f.with_suffix('.pdf')
  if not pdf.exists() or not pdf.stat().st_size:raise ValueError('No PDF')
  receipt.update(compiled=True,pdf_sha256=C.sha(pdf.read_bytes()),warning_review_pending=bool(warnings));(BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(S.to_string(index=False));print(json.dumps(receipt,indent=2))
 if a.publish:
  files=['hm79_integrate.py','hm79_core.py','hh_preliminary_analysis.tex',str(BASE),'literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']
  subprocess.run(['git','add','-f','--',*files],check=True);rc=subprocess.run(['git','diff','--cached','--quiet','--',*files]).returncode
  if rc not in [0,1]:raise RuntimeError('git diff failed')
  if rc:subprocess.run(['git','commit','--only','-m','HM79 execute sensor-route geography and matched-weather kernel recalculation','--',*files],check=True)
  subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True);subprocess.run(['git','push','origin','main'],check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--apply',action='store_true');p.add_argument('--build',action='store_true');p.add_argument('--publish',action='store_true');main(p.parse_args())
