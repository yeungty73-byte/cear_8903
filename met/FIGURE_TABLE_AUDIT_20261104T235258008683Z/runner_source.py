from pathlib import Path
import argparse,ast,csv,datetime,hashlib,importlib.util,json,logging,re,subprocess,sys
import pandas as pd
REVIEW='met/MANUSCRIPT_RECONNECT_V2_20261104T224855784512Z'
EXCLUDE={'ISYE6420_bayesian','CS6999','.git','.venv','venv','__pycache__'}

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def git(root,*args):
 p=subprocess.run(['git','-C',str(root),*args],capture_output=True,text=True,encoding='utf-8',errors='replace')
 if p.returncode:raise RuntimeError(p.stdout+p.stderr)
 return p.stdout

def active(s):
 out=[]
 for l in s.splitlines(keepends=True):
  for i,c in enumerate(l):
   if c=='%':
    j=i-1
    while j>=0 and l[j]==chr(92):j-=1
    if (i-j-1)%2==0:l=l[:i]+'\n';break
  out.append(l)
 return ''.join(out)

def floats(s):
 s=active(s);rows=[]
 for m in re.finditer(r'\\begin\{(figure\*?|table\*?)\}(.*?)\\end\{\1\}',s,re.S):
  b=m.group(2);images=re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',b)+[x+'.pdf' for x in re.findall(r'\\figfile\{([^}]+)\}',b)]
  rows.append(dict(environment=m.group(1),line=s.count('\n',0,m.start())+1,labels=';'.join(re.findall(r'\\label\{([^}]+)\}',b)),graphics=json.dumps(images),text=b))
 return rows

def source_audit(p):
 s=p.read_text(encoding='utf-8-sig',errors='replace');tree=ast.parse(s);calls=[];inputs=set();outputs=set()
 for n in ast.walk(tree):
  if isinstance(n,ast.Call):
   name=ast.unparse(n.func)
   if any(x in name for x in ['savefig','save_checked','read_csv','read_file','glob','set_ylim','set_xlim']):calls.append(dict(line=n.lineno,call=ast.get_source_segment(s,n)[:1800]))
  if isinstance(n,ast.Constant) and isinstance(n.value,str):
   if n.value.lower().endswith(('.csv','.json','.jsonl','.gpkg','.geojson')):inputs.add(n.value)
   if n.value.lower().endswith(('.pdf','.png')):outputs.add(n.value)
 return dict(sha256=sha(p),inputs=sorted(inputs),possible_outputs=sorted(outputs),calls=calls,shared_style_reference='hh_style' in s,notes='Static references only; dynamic paths and actual execution require validation')

def selftest():
 s=r'\begin{figure*}\figfile{fig_map}\caption{C}\label{fig:map}\end{figure*}'
 r=floats(s);assert len(r)==1 and json.loads(r[0]['graphics'])==['fig_map.pdf']
 assert not floats('% '+s)
 assert active(r'Value \% retained % removed').strip()==r'Value \% retained'
 return dict(status='PASS',tests=['figure macro resolved','commented figure excluded','escaped percent preserved'],figure_regeneration=False)

def run(root,review,publish):
 root=Path(root).resolve();review=(root/review).resolve()
 if not review.is_relative_to(root):raise ValueError('Review outside repository')
 if publish:
  if Path(git(root,'rev-parse','--show-toplevel').strip()).resolve()!=root or git(root,'branch','--show-current').strip()!='main':raise ValueError('Expected repository root on main')
  git(root,'diff','--cached','--quiet')
 inv=root/'inventory/inventory_3roots.csv'
 if not inv.exists():inv=root/'inventory_3roots.csv'
 pd.read_csv(inv,low_memory=False)
 manifest=json.loads((review/'manifest.json').read_text())
 if not manifest['compiled'] or manifest['new_warning_lines'] or not manifest['guide_updated']:raise ValueError('Candidate compile/guide gates not passed')
 pdf=review/'candidate/review.pdf'
 if sha(pdf)!=manifest['pdf_sha256']:raise ValueError('Candidate PDF hash mismatch')
 for rel,h in manifest['candidate_hashes'].items():
  if sha(review/'canonical_candidate'/rel)!=h:raise ValueError('Candidate TeX hash mismatch')
 tag='FIGURE_TABLE_AUDIT_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ');dest=root/'met'/tag;dest.mkdir(parents=True,exist_ok=False);(dest/'runner_source.py').write_bytes(Path(__file__).read_bytes())
 tracked=[root/p for p in git(root,'ls-files','-z').split(chr(0)) if p]
 tracked=[p for p in tracked if not EXCLUDE.intersection(p.relative_to(root).parts) and p.is_file() and not p.is_symlink()]
 selected=[p for p in tracked if not (getattr(p.stat(),'st_file_attributes',0)&0x441000) and p.suffix=='.py' and ('fig' in p.name.lower() or p.name.startswith('hh_style') or p.name=='hh_map.py')]
 source_rows=[];source_details={}
 for p in selected:
  rel=p.relative_to(root).as_posix()
  try:a=source_audit(p);source_details[rel]=a;source_rows.append(dict(path=rel,status='STATICALLY_INSPECTED',sha256=a['sha256'],shared_style=a['shared_style_reference'],scope='ROOT_PRODUCER' if p.parent==root else 'SUBDIRECTORY_OR_HISTORY_REVIEW_REQUIRED'))
  except Exception as e:source_rows.append(dict(path=rel,status='PARSE_FAILED',error=repr(e)))
 pd.DataFrame(source_rows).to_csv(dest/'producer_inventory.csv',index=False);(dest/'producer_details.json').write_text(json.dumps(source_details,indent=2))
 rows=[]
 for rel in manifest['candidate_hashes']:
  for r in floats((review/'canonical_candidate'/rel).read_text(encoding='utf-8')):r['source_file']=rel;rows.append(r)
 pd.DataFrame(rows).to_csv(dest/'float_inventory.csv',index=False)
 spec=importlib.util.spec_from_file_location('paper_shared_style',root/'hh_style.py');style=importlib.util.module_from_spec(spec);spec.loader.exec_module(style)
 referenced=set()
 for r in rows:
  for value in json.loads(r['graphics']):
   if not any(x in value for x in ['#',chr(92)]):
    q=root/value
    if not q.suffix:q=q.with_suffix('.pdf')
    referenced.add(q)
 automatic=[];errors=[]
 for q in sorted(referenced):
  if not q.exists() or q.suffix.lower()!='.pdf':errors.append(dict(path=str(q),status='MISSING_OR_NONPDF'));continue
  if q.is_symlink() or not q.resolve().is_relative_to(root) or getattr(q.stat(),'st_file_attributes',0)&0x441000:errors.append(dict(path=str(q),status='NOT_STAGED'));continue
  print('FIGURE_AUDIT',q.relative_to(root),flush=True)
  try:
   result=style.audit([str(q)],verbose=False)
   for r in result:r['automatic_flag']=style.flagged(r);r['source_sha256']=sha(q);automatic.append(r)
  except Exception as e:errors.append(dict(path=str(q),status='AUDIT_ERROR',error=repr(e)))
  pd.DataFrame(automatic).to_csv(dest/'standalone_figure_checks.csv',index=False)
 pd.DataFrame(errors).to_csv(dest/'missing_or_failed_figures.csv',index=False)
 import pdfplumber
 logging.getLogger('pdfminer').setLevel(logging.ERROR)
 page_rows=[]
 with pdfplumber.open(pdf) as doc:
  for number,page in enumerate(doc.pages,1):
   chars=[c for c in page.chars if c.get('upright',True) and re.search('[A-Za-z]',c.get('text',''))]
   chart=[c for c in chars if 'DejaVu' in c.get('fontname','')]
   small=[c for c in chart if c['size']<style.MIN_PT-.1]
   page_rows.append(dict(page=number,chart_font_chars=len(chart),chart_min_size=min((c['size'] for c in chart),default=None),small_chart_chars=len(small),fraction_small_chart_chars=len(small)/len(chart) if chart else None,off_page_characters=sum(c['x0']<-.5 or c['x1']>page.width+.5 or c['top']<-.5 or c['bottom']>page.height+.5 for c in chars),scope='Glyph/font screen; math scripts and font identity require visual adjudication'))
   if number%10==0:print('MANUSCRIPT_PAGE',number,'of',len(doc.pages),flush=True)
 pd.DataFrame(page_rows).to_csv(dest/'printed_page_checks.csv',index=False)
 contrast=[]
 for name in ['NAVY','RUST','SAGE','ORCHID','TEAL','GREY','AMBER']:
  c=getattr(style,name);v=style.contrast(c,style.WHITE);contrast.append(dict(role=name,colour=c,white_background_contrast=v,small_text_4p5=v>=4.5))
 pd.DataFrame(contrast).to_csv(dest/'palette_contrast.csv',index=False)
 source=root/'text_lit/repo/literature/2018 Bayesian Inference on Dynamic Linear Models of Day-to-Day origin-destination flows in transportation networks.txt';reading=[]
 for command in [[sys.executable,str(root/'met/T39C/hh_reading_graph_seedguard.py'),str(source),'--root',str(dest/'reading'),'--tag','FIGURE_AUDIT','--seed','posterior;covariance;observational model','--maxdf','1','--top-edges','10000'],[sys.executable,str(root/'hh_reading_radius.py'),str(source),'--root',str(dest/'reading'),'--tag','FIGURE_AUDIT','--seed','posterior;covariance;observational model','--cover','1']]:
  p=subprocess.run(command,capture_output=True,text=True,encoding='utf-8',errors='replace');reading.append(dict(command=command,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr))
  if p.returncode:break
 (dest/'reading_execution.json').write_text(json.dumps(reading,indent=2))
 rn=root/'literature'/('READING_NOTES_v1_add_'+tag+'.md');mn=root/'literature'/('METHOD_NOTES_v1_add_'+tag+'.md')
 rn.write_text('# Figure uncertainty source examination\nPrivate research history.\nPitombeira-Neto et al. (2018), Urban Science 2,117, DOI 10.3390/urbansci2040117. Observation, latent-state and predictive distributions are distinct; graphical bands must identify the functional and law represented. Source graph/radius return codes: '+str([x['returncode'] for x in reading])+'. No new empirical attribution result.\n')
 mn.write_text('# Integrated figure and table audit\nPrivate research history.\nProducer inventory covers tracked figure-name Python files, hh_style variants and hh_map, excluding sealed course folders. Static inputs, outputs and save/QC calls are recorded; this does not establish that every generator was executed. Referenced PDFs receive existing hh_style automated checks, while the compiled manuscript receives a separate actual-size glyph screen. Automatic flags require visual adjudication.\nInspected hh_figures_v3.mdm_path concatenates root and recursive globs, which can visit top-level files twice. Native fixture reproduced double visitation; impact on current model outputs is not yet established. Do not blindly regenerate MDM figures until source file selection and observation deduplication are repaired.\nNo figure regenerated, no numerical claim promoted, no canonical TeX/PDF replacement. Common-source topology findings remain observation-support results, not causal freight attribution.\n')
 status=dict(status='FIGURE_TABLE_AUDIT_EXECUTED',review_pdf_sha256=sha(pdf),producer_files=len(selected),floats=len(rows),standalone_checks=len(automatic),figure_audit_errors=len(errors),visual_QA=False,all_figures_semantically_verified=False,figures_regenerated=False,canonical_promoted=False)
 (dest/'execution.json').write_text(json.dumps(status,indent=2));(dest/'selftest.json').write_text(json.dumps(selftest(),indent=2))
 paths=[dest.relative_to(root).as_posix(),rn.relative_to(root).as_posix(),mn.relative_to(root).as_posix()]
 idx=root/'inventory'/('inventory_delta_'+tag+'.csv');files=[p for p in dest.rglob('*') if p.is_file() and '__pycache__' not in p.parts]+[rn,mn]
 pd.DataFrame([dict(path=p.relative_to(root).as_posix(),bytes=p.stat().st_size,sha256=sha(p)) for p in files]).to_csv(idx,index=False);paths.append(idx.relative_to(root).as_posix())
 print(json.dumps(status,indent=2),flush=True);print('OUTPUT='+paths[0],flush=True)
 if publish:
  if sha(pdf)!=manifest['pdf_sha256']:raise ValueError('Review PDF changed during audit')
  for rel,a in source_details.items():
   if sha(root/rel)!=a['sha256']:raise ValueError('Producer source changed during audit')
  git(root,'diff','--cached','--quiet');git(root,'add','-f','--',*paths)
  staged=git(root,'diff','--cached','--name-only','-z').split(chr(0))
  if any(p and not(p in paths[1:] or p.startswith(paths[0]+'/')) for p in staged):raise ValueError('Unrelated staged path')
  git(root,'commit','-m','Audit figure producers, table claims, palette and actual-size manuscript graphics')
  head=git(root,'rev-parse','HEAD').strip();git(root,'push','origin',head+':refs/heads/main')
  if git(root,'ls-remote','origin','refs/heads/main').split()[0]!=head:raise RuntimeError('Remote advanced')
  print('VERIFIED_REMOTE_HEAD='+head,flush=True)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--review',default=REVIEW);p.add_argument('--selftest',action='store_true');p.add_argument('--publish',action='store_true');a=p.parse_args()
 if a.selftest:print(json.dumps(selftest(),indent=2))
 else:run(a.root,a.review,a.publish)
