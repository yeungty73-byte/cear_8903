"""HM77: outcome-free municipal polygon versus legacy-circle overlay."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys
import pandas as pd
import hm77_overlay_core as G
BASE=Path('met/hm77_overlay')
SOURCE='f590b2c7421220eb02964b0f2e17cd0288e5d3b946333bdb2ae3ffdf3e94aa86'
PINS={'open_data/sagis/savannah_neighborhoods.geojson':'55c658bc5addc2a0983ff5c11f7b1ae3ee843e97','met/receptor_polygon_geometry_v1.csv':'5b8dbbd8f229affc481a6c1a23bf753d8d2f90aa'}
OLD=r'\dlw{\textsc{Group approximation.} The TEMPO between-group path uses centroid circles of radius $\sqrt{A_j/\pi}+0.5$~km for HH membership.}{Their areas are approximately 2.06--5.32 times the respective reported polygon areas. This is not a computed misclassification rate: overlapping circles and irregular polygon shapes require an explicit overlay comparison.}'

def sha(b):return hashlib.sha256(b).hexdigest()
def read_input(name,pin):
 p=Path(name)
 if getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Online-only input;no download authorized:'+name)
 raw=p.read_bytes();b=raw.decode('utf-8').replace('\r\n','\n').encode()
 if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!=pin:raise ValueError('Staged input changed:'+name)
 return b,sha(raw)

def replacement(rows,union):
 u=union.iloc[0]
 lines=[r'\dlw{\textsc{Group approximation.} The legacy TEMPO group uses a circle around each stored centroid, with radius $\sqrt{\frac{A_j^{\rm metadata}}{\pi}}+0.5$~km.}{The proxy radius retains the original metadata area; the municipal geometry is not replaced by that area-equivalent circle.}',r'\dlw{\textsc{Overlay.} Let $P$ be the union of the nine municipal polygons and $C$ the union of the nine proxy circles. Define $J=\frac{|P\cap C|}{|P\cup C|}$.}{Intersections and differences preserve polygon holes and multipart components. Group summaries use unions, not sums of overlapping areas.}',r'\dlw{\textsc{Descriptive result.} '+f'For the nine-area unions, $J={u.jaccard:.3f}$; {100*u.extra_fraction_of_circle:.2f}'+r'\% of the proxy union lies outside the municipal union, and '+f'{100*u.omitted_fraction_of_polygon:.2f}'+r'\% of the municipal union is omitted by the proxy.}{These are area discrepancies under two geographical definitions, not proportions of misclassified residents, pollution observations or exposure. \tabref{tab:overlay77} retains the individual comparisons.}']
 table=r"""% HM77_TABLE_BEGIN
\begin{table*}[tp]\centering\footnotesize
\caption{Municipal polygons versus the retained centroid-circle definition. Object: fixed geographical supports, without pollutant outcomes. Comparison: overlap $J$, proxy area outside the corresponding municipal polygon, and municipal area omitted by the proxy. Rule: preserve holes and multipart features; use unions for the combined row. The discrepancies quantify a change of spatial support, not an improvement in dispersion prediction or a population exposure error. \tabback{sec:s83}{Emission and dispersion field}}\label{tab:overlay77}
\stripesmetx\begin{tabular}{@{}p{.43\linewidth}rrr@{}}\toprule
\headrow Municipal area & $J$ & Proxy-only (\%) & Omitted polygon (\%)\\\midrule
"""
 for r in rows.itertuples():
  name=r.polygon.replace('&',r'\&').replace('/','--')
  table+=f'{name} & {r.jaccard:.3f} & {100*r.extra_fraction_of_circle:.2f} & {100*r.omitted_fraction_of_polygon:.2f} '+r'\\'+'\n'
 table+=r'\midrule All nine, union & '+f'{u.jaccard:.3f} & {100*u.extra_fraction_of_circle:.2f} & {100*u.omitted_fraction_of_polygon:.2f} '+r'\\'+'\n'
 table+=r"""\bottomrule\end{tabular}\par\smallskip
The local-planar metric reproduces the legacy distance rule. Circles use 1,024 segments; agreement with 512 segments is checked. No water mask is applied, so the reported areas are not land-only. Unlike the land-area classification construction of Noelke et al., this is a comparison of the staged municipal footprint and the legacy proxy \cite{noelke2022}. No confidence interval is attached to these deterministic calculations conditional on the supplied geometries.
\end{table*}
% HM77_TABLE_END
"""
 return '% HM77_BEGIN\n'+'\n'.join(lines)+'\n% HM77_END',table

def patch(t,body,rows,union):
 rep,table=replacement(rows,union)
 if '% HM77_BEGIN' in t:
  if rep not in t or table not in t or body not in t:raise ValueError('Existing overlay differs')
  return t,body
 if sha(t.encode())!=SOURCE or t.count(body)!=1 or body.count(OLD)!=1:raise ValueError('Canonical source or geometry template changed')
 if body.count('% HM76_END')!=1:raise ValueError('Geometry end marker ambiguous')
 newbody=body.replace(OLD,rep,1).replace('% HM76_END',table+'% HM76_END',1)
 return t.replace(body,newbody,1),newbody
READING='\n## HM77 geographical support without outcome selection\n\nExamined text_lit/extracts/HM67/noelke2022.txt,particularly pp2-8. Historical grades and present tracts overlap rather than nest;classification rules and unrated portions change the question. The published construction excludes water. HM77 instead compares the full staged municipal footprint with the legacy HH circle proxy and explicitly reports no water mask. Do not call either definition the true HH constituency or report area differences as exposure errors.\n'
METHOD='\n## HM77 polygon-circle overlay\n\nInputs pinned before computation. Nine names matched uniquely to NAME in the staged municipal GeoJSON. Preserve all exterior/interior rings and multipart components;invalid features or ambiguous matches stop,without automatic repair. Reproduce the legacy local metric using111.32*cos(32.07deg)km/longitude degree and110.57km/latitude degree. Circle radii use stored metadata areas and centroids,not recomputed polygon areas. Compare1,024-segment circles with512-segment circles;maximum fraction change must be below1e-4. Verify area conservation. Compute individual intersections,differences and Jaccard ratios,and group summaries from unions. No population,land-only mask,pollutant outcomes,new fit or accuracy claim. Native fixtures cover identity,disjoint supports,enclosure,holes,multipart geometry,invalid geometry,name failure and complete pipeline. Canonical overlay results require the local staged input;none are inferred from fixtures.\n'
def call(cmd,name):
 with (BASE/name).open('w',encoding='utf-8') as f:return subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode

def main(a):
 if not Path('.git').is_dir():raise ValueError('Run in canonical repository')
 if a.build and not a.apply:raise ValueError('--build requires --apply')
 if a.publish and not a.build:raise ValueError('--publish requires --build')
 BASE.mkdir(parents=True,exist_ok=True);(BASE/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}',encoding='utf-8')
 contents={};hashes={}
 for name,pin in PINS.items():contents[name],hashes[name]=read_input(name,pin)
 import io
 meta=pd.read_csv(io.BytesIO(contents['met/receptor_polygon_geometry_v1.csv']))
 if len(meta)!=9:raise ValueError('Expected nine geometry entries')
 try:rows,union,validation=G.analyse(json.loads(contents['open_data/sagis/savannah_neighborhoods.geojson']),meta)
 except Exception as e:
  (BASE/'failure.json').write_text(json.dumps(dict(status='GEOMETRY_CHECK_FAILED',error=str(e),source_modified=False),indent=2),encoding='utf-8');raise
 for name,d in [('polygon_overlay',rows),('union_overlay',union),('geometry_validation',validation)]:d.to_csv(BASE/(name+'.csv'),index=False)
 source='text_lit/extracts/HM67/noelke2022.txt'
 for tool in ['graph','radius']:
  cmd=[sys.executable,'hh_reading_'+tool+'.py',source,'--root',str(BASE),'--tag','HM77','--seed','area covered;unrated;classification;water;overlap']
  cmd+=['--klocal','25','--maxdf','0.95','--top-edges','100000'] if tool=='graph' else ['--cover','1.0','--maxpar','12']
  if call(cmd,tool+'.log'):raise RuntimeError('Reading failed')
 receipt=dict(status='OVERLAY_COMPLETED',input_sha256=hashes,municipal_overlay_run=True,applied=False,compiled=False,visual_QA=False,pollution_outcomes_used=False,water_mask_applied=False,dispersion_accuracy_demonstrated=False,mirror=False)
 if a.apply:
  f=Path('hh_preliminary_analysis.tex');raw=f.read_bytes();t=raw.decode('utf-8').replace('\r\n','\n');bp=Path('hm76_geometry_section.tex');oldbody=bp.read_text(encoding='utf-8');new,newbody=patch(t,oldbody,rows,union)
  plans=[]
  for kind,note in [('READING',READING),('METHOD',METHOD)]:
   p=Path('literature')/(kind+'_NOTES_v1.md');v=p.read_text(encoding='utf-8')
   if '## HM77 ' in v:
    if note.strip() not in v:raise ValueError('Note collision')
   else:plans.append((p,note))
  keys=set(re.findall(r'\\bibitem\{([^}]+)\}',new));used={k.strip() for g in re.findall(r'\\cite(?:\[[^\]]*\])*\{([^}]+)\}',new) for k in g.split(',')};labels=re.findall(r'\\label\{([^}]+)\}',new)
  if used-keys or len(labels)!=len(set(labels)):raise ValueError('Citation/label audit failed')
  backup=Path('.git/hm77_backup');backup.mkdir(exist_ok=True)
  for p,text in [(f,new),(bp,newbody)]:
   old=p.read_bytes();b=backup/(p.name+'.'+sha(old))
   if not b.exists():b.write_bytes(old)
   p.write_bytes(text.encode())
  for p,note in plans:
   with p.open('a',encoding='utf-8',newline='\n') as stream:stream.write(note)
  receipt.update(applied=True,source_sha256=sha(new.encode()))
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
 print(rows.to_string(index=False));print(union.to_string(index=False));print(json.dumps(receipt,indent=2))
 if a.publish:
  files=['hm77_overlay.py','hm77_overlay_core.py','hh_preliminary_analysis.tex','hm76_geometry_section.tex',str(BASE),'literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']
  subprocess.run(['git','add','-f','--',*files],check=True);rc=subprocess.run(['git','diff','--cached','--quiet','--',*files]).returncode
  if rc not in [0,1]:raise RuntimeError('git diff failed')
  if rc:subprocess.run(['git','commit','--only','-m','HM77 municipal-polygon versus legacy-circle support;outcome-free overlay','--',*files],check=True)
  subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True);subprocess.run(['git','push','origin','main'],check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--apply',action='store_true');p.add_argument('--build',action='store_true');p.add_argument('--publish',action='store_true');main(p.parse_args())
