"""HM76: geometry/resampling provenance correction;no new dispersion fit."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys
import numpy as np,pandas as pd
BASE=Path('met/hm76_geometry')
SOURCE='9215c57836371084703684554b3867dbde4f8456301d531e3e856ac84b571986'
PINS={'met/receptor_polygon_geometry_v1.csv':'5b8dbbd8f229affc481a6c1a23bf753d8d2f90aa','met/polygon_population_v1.csv':'a0aa927d57f260633675a15e26cee60a306ad91d','met/hh_linesource_weight_summary_v2.csv':'2346e0367d3724160419c4dfb2c120e45edca6b6','hh_network_shift.py':'31bc99573be9b5be893ce09931ce8f5447d24930','hh_linesource_weight.py':'beba27818e25571c7fedf5ba7593aa46516bdb8a','hh_l1_joint.py':'edb7fa678eddc690f14b8cf120f10fece8f8e6f2','hh_between_within.py':'f6f5ca6fa4b1ba5cdfe237e865f676853708c7c7','hh_traffic_bridge_bayes.py':'0a5ea2148c570b957b37e9ede41e4737f0ad1cb6','met/aersurface_z0_nlcd_v2.csv':'089085a17631cea59068f76f0d6ffd3267fbc63d'}
OLD='Receptors are the nine SAGIS neighbourhood polygons rather than three points (\\repofile{met/receptor_polygon_geometry_v1.csv}; all nine lie within a 32$^\\circ$ arc of the terminal at 3.6--8.3~km), and surface roughness enters by 30$^\\circ$ upwind sector from \\repofile{met/aersurface_z0_nlcd_v2.csv}, the AERSURFACE Table~6-6 values \\cite{aersurface2020}.'
NEW='Nine SAGIS neighbourhood geometries define reporting domains, but the inspected implementations do not evaluate nine area-integrated receptors. The original Bayesian bridge uses three sensor points and fixed $z_0=0.3$~m; the later line-source output contains four target receptor codes evaluated as points. The NLCD file is a class-and-season roughness lookup, not itself a site-specific 30$^\\circ$ sector aggregation \\cite{aersurface2020}. \\hyperref[dr:geometry76]{Geographical support and transport prediction} distinguishes those implementations from the intended areal estimand.'
def sha(b):return hashlib.sha256(b).hexdigest()
def verify():
 for name,pin in PINS.items():
  b=Path(name).read_text(encoding='utf-8').encode()
  if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!=pin:raise ValueError('Audited source changed:'+name)
def analytics():
 g=pd.read_csv('met/receptor_polygon_geometry_v1.csv');p=pd.read_csv('met/polygon_population_v1.csv');g=g.merge(p[['polygon','pop_areaweighted']],on='polygon',validate='one_to_one')
 inside=g.sensor_inside.astype(str).str.lower().map({'true':True,'false':False})
 if inside.isna().any() or len(g)!=9:raise ValueError('Unexpected geometry support')
 g['circle_radius_km']=np.sqrt(g.area_km2/np.pi)+.5;g['circle_area_ratio']=np.pi*g.circle_radius_km**2/g.area_km2;g.to_csv(BASE/'geometry_support.csv',index=False)
 coords={'og':(32.058014,-81.12940),'hh':(32.090885,-81.12134),'wv':(32.088720,-81.14223)};rows=[]
 for r in g[inside].itertuples():
  lat,lon=coords[r.nearest_sensor];distance=1000*np.hypot((r.centroid_lat-lat)*110.57,(r.centroid_lon-lon)*111.32*np.cos(np.radians((lat+r.centroid_lat)/2)));rows.append(dict(polygon=r.polygon,sensor=r.nearest_sensor,offset_m=distance))
 pd.DataFrame(rows).to_csv(BASE/'centroid_offsets.csv',index=False)
 report=dict(polygons=len(g),sensor_containing_polygons=int(inside.sum()),population_weight_share=float(g.loc[inside,'pop_areaweighted'].sum()/g.pop_areaweighted.sum()),circle_area_ratio_min=float(g.circle_area_ratio.min()),circle_area_ratio_max=float(g.circle_area_ratio.max()),dispersion_accuracy_demonstrated=False)
 if not np.isclose(report['population_weight_share'],.18629203840446265):raise ValueError('Native result differs')
 return report

def patch(t,body):
 if '% HM76_BEGIN' in t:
  if body not in t or NEW not in t:raise ValueError('HM76 collision')
  return t
 if sha(t.encode())!=SOURCE or t.count(OLD)!=1:raise ValueError('Manuscript changed')
 a=r'\mappedsubsection{8.3\ \ Emission and dispersion field}{8.3 --- Emission and dispersion field}\label{sec:s83}'
 if t.count(a)!=1:raise ValueError('Section anchor changed')
 t=t.replace(OLD,NEW,1).replace(a,a+'\n'+body,1)
 t=t.replace('That roughness enters through','In the surface-layer formulation, roughness enters through',1)
 a=r'so $u_\ast$ is exact on overcast, windy hours and biased in the two regimes the port signal lives in, the stable night (log-linear profile) and the convective midday (radix profile);'
 b='so the neutral-profile approximation must be checked against the surface and stability regime; stable nights and convective afternoons need their corresponding profile treatment;'
 if t.count(a)!=1:raise ValueError('Roughness qualifier anchor changed')
 return t.replace(a,b,1)
READING='\n## HM76 temporal methods and spatial support\n\nVerified sb_var in hh_network_shift.py:geometric circular blocks with mean3weeks feed scalar sampling variances to Bayesian pooling. This is not the same algorithm as Dirichlet fixed-week regression in hh_l1_bb.py,and neither was tested by HM74. The hierarchy takes scalar SEs rather than a full cross-station covariance. Examined text_lit/repo/literature/lane2022_redlining_excerpt_b.txt,pp345-348:historical grades,within-grade disparities and population-weighted intraurban comparisons do not define physical diffusion coefficients. Existing municipal GeoJSON is staged;old waiting-for-boundaries language cannot be inferred from the comparison code comments.\n'
METHOD='\n## HM76 geometry contribution and limits\n\nNine inventory polygons;three contain the selected west-side sensors,18.629percent of allocated population. This is not monitoring coverage. Expanded-circle areas range2.058to5.321times individual polygon areas;not a union area or measured classification error. Sensor-centroid offsets445,156,154m. Line-source output contains4target receptor codes for2roads;loader uses points. Original bridge uses3sensor points andfixedz0.3m. NLCD file is a class-season lookup,not a sector aggregation. No claim of demonstrated dispersion improvement. A future geometry comparison must preserve the observation operator and separate population-exposure estimands from point prediction accuracy. Existing2010grade-fragment calculations are not the TEMPO-circle analysis. No GPA acquisition or new fit.\n'
def command(args,name):
 with (BASE/name).open('w',encoding='utf-8') as f:return subprocess.run(args,stdout=f,stderr=subprocess.STDOUT).returncode

def main(a):
 if not Path('.git').is_dir():raise ValueError('Use canonical repository')
 if a.publish and not a.build:raise ValueError('--publish requires --build')
 verify();BASE.mkdir(parents=True,exist_ok=True);report=analytics();f=Path('hh_preliminary_analysis.tex');raw=f.read_bytes();t=raw.decode('utf-8').replace('\r\n','\n');body=Path('hm76_geometry_section.tex').read_text(encoding='utf-8');new=patch(t,body)
 source='text_lit/repo/literature/lane2022_redlining_excerpt_b.txt'
 for tool in ['graph','radius']:
  cmd=[sys.executable,'hh_reading_'+tool+'.py',source,'--root',str(BASE),'--tag','HM76','--seed','population-weighted;intraurban;infrastructure;within grade;spatial']
  cmd+=['--klocal','20','--maxdf','1.0','--top-edges','100000'] if tool=='graph' else ['--cover','1.0','--maxpar','12']
  if command(cmd,tool+'.log'):raise RuntimeError('Reading failed')
 plans=[]
 for kind,n in [('READING',READING),('METHOD',METHOD)]:
  p=Path('literature')/(kind+'_NOTES_v1.md');s=p.read_text(encoding='utf-8')
  if '## HM76 ' in s:
   if n.strip() not in s:raise ValueError('Note collision')
  else:plans.append((p,n))
 backup=Path('.git/hm76_backup');backup.mkdir(exist_ok=True);b=backup/(sha(raw)+'.tex')
 if not b.exists():b.write_bytes(raw)
 f.write_bytes(new.encode())
 for p,n in plans:
  with p.open('a',encoding='utf-8',newline='\n') as stream:stream.write(n)
 receipt=dict(**report,source_sha256=sha(new.encode()),compiled=False,visual_QA=False,new_dispersion_fit=False,mirror=False)
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if a.build:
  import hh_tex_hygiene as hygiene
  for i in [1,2]:
   if command([sys.executable,'hh_tex_hygiene.py','--dry'],f'hygiene{i}.txt'):raise RuntimeError('Hygiene failed')
   if hygiene.run(new)[0]!=new:raise ValueError('Additional hygiene edits require review')
   rc=command(['pdflatex','-halt-on-error','-interaction=nonstopmode',str(f)],f'compile{i}.txt');log=f.with_suffix('.log').read_text(encoding='utf-8',errors='replace');lines=new.splitlines();contexts=[]
   for m in re.finditer(r'(?m)^.*(?:Warning:|Overfull|Underfull|^!).*(?:\n[^\n]*){0,4}',log):
    block=m[0];contexts.append(block)
    for n in set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',block))):contexts.append('\n'.join(f'{j+1}: {lines[j]}' for j in range(max(0,n-3),min(len(lines),n+2))))
   (BASE/f'warning_context{i}.txt').write_text('\n\n'.join(contexts),encoding='utf-8')
   if rc:raise RuntimeError('Compilation failed')
  if re.search('undefined|multiply defined',log,re.I):raise ValueError('References unresolved')
  pdf=f.with_suffix('.pdf')
  if not pdf.exists() or not pdf.stat().st_size:raise ValueError('No PDF')
  receipt.update(compiled=True,pdf_sha256=sha(pdf.read_bytes()),warning_review_pending=bool(contexts));(BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(json.dumps(receipt,indent=2))
 if a.publish:
  files=['hm76_geometry_scope.py','hm76_geometry_section.tex','hh_preliminary_analysis.tex',str(BASE),'literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']
  subprocess.run(['git','add','-f','--',*files],check=True);rc=subprocess.run(['git','diff','--cached','--quiet','--',*files]).returncode
  if rc not in [0,1]:raise RuntimeError('git diff failed')
  if rc:subprocess.run(['git','commit','--only','-m','HM76 distinguish resampling,polygon support and dispersion accuracy','--',*files],check=True)
  subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True);subprocess.run(['git','push','origin','main'],check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--build',action='store_true');p.add_argument('--publish',action='store_true');main(p.parse_args())
