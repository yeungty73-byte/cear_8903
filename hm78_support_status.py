"""HM78: integrate verified support limits;no new fitting or boundary selection."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys
import numpy as np,pandas as pd
BASE=Path('met/hm78_support')
SOURCE='9f57fda22ce965b25c2c20d6487fac20602dddcefd64cbf13bcc0ff3e5d70f44'
PINS={'met/hm77_overlay/union_overlay.csv':'962069c191c608f941ed73139d3a997537d5585f','met/between_within_pw_no2field_v1.csv':'6c3c6d2c531da7e808fb048792ebfbcafe02704b'}
OLD=r'\dconclusion{The polygon work establishes geographic and population context and changes some grouping and coordinate choices. It does not yet demonstrate that dispersion predictions became more accurate across the four target communities,the wider HH constituency or other HOLC grades.}'
NEW=r'\dconclusion{The circles primarily broaden the geographical comparison: they retain almost all of the municipal union while including substantial additional area. The stored coarse TEMPO field comparison fails its support and spatial checks and cannot substantiate a population-weighted HH-versus-A-and-B disparity. This does not decide the separate fixed-2010 grade-fragment contrasts, and no improvement in dispersion accuracy is established.}'
def sha(b):return hashlib.sha256(b).hexdigest()
def analyse(U,T):
 if len(U)!=1 or len(T)!=12 or not (T.verdict=='TOO-THIN').all() or not (T.flag=='SPATIAL').all():raise ValueError('Recorded evidence status changed')
 a=T[T.contrast=='PWM HHEJ-AB']
 if len(a)!=2 or set(a.form)!=set(['adjusted','unadjusted']) or not (a.n_a==6).all() or not (a.n_b==1).all() or not (T.weights=='unweighted (no population column)').all():raise ValueError('Recorded comparison support changed')
 u=U.iloc[0]
 if not np.isclose(u.intersection_km2+u.circle_only_km2,u.circle_area_km2) or not np.isclose(u.intersection_km2+u.polygon_only_km2,u.polygon_area_km2):raise ValueError('Area identity failed')
 return dict(municipal_area_retained_percent=100*u.intersection_km2/u.polygon_area_km2,proxy_area_outside_percent=100*u.circle_only_km2/u.circle_area_km2,proxy_to_municipal_area_ratio=u.circle_area_km2/u.polygon_area_km2,stored_field_contrasts=len(T),all_too_thin=True,all_spatial_flagged=True,HH_cells=6,AB_cells=1,population_weights_applied_in_stored_run=False,dispersion_accuracy_demonstrated=False)
def fragment(r):
 return r'\dlw{\textsc{Asymmetry.} The proxy union retains '+f"{r['municipal_area_retained_percent']:.2f}"+r'\% of the municipal union, but '+f"{r['proxy_area_outside_percent']:.2f}"+r'\% of the proxy union lies outside it.}{The dominant discrepancy is additional geographical area, not loss of the named municipal areas. These are not percentages of residents or satellite observations.}'+'\n'+r'\dlw{\textsc{Stored satellite comparison.} The archived no2field analysis contains six HH cells and one A-and-B reference cell, uses equal rather than population weights, and flags every reported contrast as too thin and spatially dependent.}{The field summaries supply levels, not a weekday signature. Large posterior sign mass does not override those failed checks; this run does not establish a population-weighted HH-versus-A-and-B disparity. \repofile{met/between_within_pw_no2field_v1.csv}}'+'\n'+NEW

def patch(t,body,r):
 block='% HM78_BEGIN\n'+fragment(r)+'\n% HM78_END'
 if '% HM78_BEGIN' in t:
  if block not in t or body not in t:raise ValueError('HM78 collision')
  return t,body
 if sha(t.encode())!=SOURCE or t.count(body)!=1 or body.count(OLD)!=1:raise ValueError('Canonical source or template changed')
 newbody=body.replace(OLD,block,1)
 return t.replace(body,newbody,1),newbody
READING='\n## HM78 area support and recorded satellite evidence\n\nExamined HM77 noelke2022 radius output,especially extraction pp4 and6:overlap fractions,mixed classifications,unrated areas and exclusion of water change interpretation. Read bwpw_field_stdout.txt and met/between_within_pw_no2field_v1.csv:6HHcells,1AB,1D,1E,388NG;field summaries have no weekday signature. All12contrasts are TOO-THIN and SPATIAL;population weights fell back to equal weights. Do not conflate this archived field run with the distinct2010grade-fragment analysis or every other TEMPO model.\n'
METHOD='\n## HM78 no gate relaxation or new fit\n\nReused pinned completed results. Municipal-area retention99.4215percent;proxy-only share56.0025percent;proxy union2.25971times municipal union. Their denominators differ. Neither is a population or pixel error rate. The stored field contrast fails its declared support and spatial checks despite large sign probabilities. Do not lower the gate or enlarge the support post hoc to obtain a preferred contrast. New native work verifies area identities and recorded eligibility;no pollutant refit,no changed group assignments,no updated causal effect,no dispersion-accuracy claim.\n'
def call(args,name):
 with (BASE/name).open('w',encoding='utf-8') as f:return subprocess.run(args,stdout=f,stderr=subprocess.STDOUT).returncode

def main(a):
 if not Path('.git').is_dir():raise ValueError('Use canonical repository')
 if a.publish and not a.build:raise ValueError('--publish requires --build')
 for name,pin in PINS.items():
  b=Path(name).read_text(encoding='utf-8').encode()
  if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!=pin:raise ValueError('Input changed:'+name)
 U=pd.read_csv('met/hm77_overlay/union_overlay.csv');T=pd.read_csv('met/between_within_pw_no2field_v1.csv');r=analyse(U,T)
 BASE.mkdir(parents=True,exist_ok=True);pd.DataFrame([r]).to_csv(BASE/'support_status.csv',index=False)
 f=Path('hh_preliminary_analysis.tex');raw=f.read_bytes();t=raw.decode('utf-8').replace('\r\n','\n');p=Path('hm76_geometry_section.tex');body=p.read_text(encoding='utf-8');new,newbody=patch(t,body,r)
 plans=[]
 for kind,n in [('READING',READING),('METHOD',METHOD)]:
  q=Path('literature')/(kind+'_NOTES_v1.md');s=q.read_text(encoding='utf-8')
  if '## HM78 ' in s:
   if n.strip() not in s:raise ValueError('Note collision')
  else:plans.append((q,n))
 backup=Path('.git/hm78_backup');backup.mkdir(exist_ok=True)
 for q,text in [(f,new),(p,newbody)]:
  old=q.read_bytes();b=backup/(q.name+'.'+sha(old))
  if not b.exists():b.write_bytes(old)
  q.write_bytes(text.encode())
 for q,n in plans:
  with q.open('a',encoding='utf-8',newline='\n') as stream:stream.write(n)
 receipt=dict(**r,source_sha256=sha(new.encode()),new_fit=False,compiled=False,visual_QA=False,mirror=False)
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if a.build:
  import hh_tex_hygiene as hygiene
  for i in [1,2]:
   if call([sys.executable,'hh_tex_hygiene.py','--dry'],f'hygiene{i}.txt'):raise RuntimeError('Hygiene failed')
   if hygiene.run(new)[0]!=new:raise ValueError('Additional hygiene edits require review')
   rc=call(['pdflatex','-halt-on-error','-interaction=nonstopmode',str(f)],f'compile{i}.txt');log=f.with_suffix('.log').read_text(encoding='utf-8',errors='replace');lines=new.splitlines();warnings=[]
   for m in re.finditer(r'(?m)^.*(?:Warning:|Overfull|Underfull|^!).*(?:\n[^\n]*){0,4}',log):
    s=m[0];warnings.append(s)
    for n in set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',s))):warnings.append('\n'.join(f'{j+1}: {lines[j]}' for j in range(max(0,n-3),min(len(lines),n+2))))
   (BASE/f'warning_context{i}.txt').write_text('\n\n'.join(warnings),encoding='utf-8')
   if rc:raise RuntimeError('Compile failed')
  if re.search('undefined|multiply defined',log,re.I):raise ValueError('Unresolved references')
  pdf=f.with_suffix('.pdf')
  if not pdf.exists() or not pdf.stat().st_size:raise ValueError('No PDF')
  receipt.update(compiled=True,pdf_sha256=sha(pdf.read_bytes()),warning_review_pending=bool(warnings));(BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(json.dumps(receipt,indent=2))
 if a.publish:
  files=['hm78_support_status.py','hh_preliminary_analysis.tex','hm76_geometry_section.tex',str(BASE),'literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']
  subprocess.run(['git','add','-f','--',*files],check=True);rc=subprocess.run(['git','diff','--cached','--quiet','--',*files]).returncode
  if rc not in [0,1]:raise RuntimeError('git diff failed')
  if rc:subprocess.run(['git','commit','--only','-m','HM78 distinguish area overlap from eligible satellite disparity evidence','--',*files],check=True)
  subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True);subprocess.run(['git','push','origin','main'],check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--build',action='store_true');p.add_argument('--publish',action='store_true');main(p.parse_args())
