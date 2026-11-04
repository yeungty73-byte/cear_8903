from pathlib import Path
import argparse,collections,csv,difflib,hashlib,importlib.util,json,re,shutil,subprocess,sys
DOI='10.1007/s11869-023-01404-2'
TITLE='assessing air pollution exposure misclassification'
MARK='% >>> T39I_20261104T180551507073Z OBSERVATION CITATION'
def sha(b):return hashlib.sha256(b).hexdigest()
def active(s):
 out=[]
 for line in s.splitlines(keepends=True):
  for i,c in enumerate(line):
   if c=='%':
    j=i-1
    while j>=0 and line[j]=='\\':j-=1
    if (i-j-1)%2==0:
     tail=line[len(line.rstrip('\r\n')):];line=line[:i]+' '*(len(line)-i-len(tail))+tail;break
  out.append(line)
 return ''.join(out)
def collect(root,main):
 docs={}
 def visit(p):
  p=p.resolve()
  if not p.is_relative_to(root):raise ValueError('Input outside repository')
  if p in docs:return
  raw=p.read_text(encoding='utf-8');s=active(raw);docs[p]=raw
  if re.search(r'\\(?:bibliography|addbibresource|include)\b',s):raise ValueError('External bibliography backend or include command requires explicit review')
  if re.search(r'\\input\s+(?!\s*\{)[^\s{]',s):raise ValueError('Unbraced input requires explicit review')
  for m in re.finditer(r'\\input\s*\{([^}]+)\}',s):
   name=m.group(1)
   if '#' in name or '\\' in name:raise ValueError('Dynamic input requires review')
   q=Path(name);q=q if q.suffix else q.with_suffix('.tex')
   target=next((x.resolve() for x in [root/q,p.parent/q] if x.is_file()),None)
   if target is None:raise FileNotFoundError(name)
   visit(target)
 visit(main);return docs

def items(docs):
 result=[]
 for p,raw in docs.items():
  s=active(raw);starts=list(re.finditer(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',s))
  for k,m in enumerate(starts):
   end=starts[k+1].start() if k+1<len(starts) else len(s)
   close=s.find(r'\end{thebibliography}',m.end())
   if close>=0:end=min(end,close)
   result.append(dict(path=p,key=m.group(1),text=s[m.end():end]))
 return result
def is_lu(x):return DOI in x['text'] or TITLE in re.sub(r'\s+',' ',x['text'].lower())
def citations(docs,key):
 return sum(key in [x.strip() for x in m.group(1).split(',')] for s in docs.values() for m in re.finditer(r'\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}',active(s)))
def prepare(docs,main,panel):
 if MARK in docs[main]:raise ValueError('Already integrated; no duplicate insertion')
 found=[x for x in items(docs) if is_lu(x)]
 if len(found)>1:raise ValueError('Multiple active Lu entries; deduplication requires review')
 changed=dict(docs);action='reused'
 if found:key=found[0]['key']
 else:
  key='lu2023exposure'
  if any(x['key']==key for x in items(docs)):raise ValueError('Key occupied by a different source')
  ends=[(p,m.start()) for p,s in docs.items() for m in re.finditer(re.escape(r'\end{thebibliography}'),active(s))]
  if len(ends)!=1:raise ValueError('Expected one active bibliography endpoint')
  p,i=ends[0]
  entry=r'\bibitem{lu2023exposure} Lu, Y. (2023). Assessing air pollution exposure misclassification using high-resolution PM$_{2.5}$ concentration model and human mobility data. \emph{Air Quality, Atmosphere \& Health}, \emph{16}, 2225--2238. \url{https://doi.org/10.1007/s11869-023-01404-2}.'+'\n'
  changed[p]=changed[p][:i]+entry+changed[p][i:];action='added'
 anchor=r'\label{sec:s86}';s=active(changed[main])
 if s.count(anchor)!=1:raise ValueError('Section 8.6 anchor absent or ambiguous')
 i=s.index(anchor)+len(anchor);panel=panel.replace('@@KEY@@',key)
 changed[main]=changed[main][:i]+'\n'+MARK+'\n'+panel+'\n% <<< T39I_20261104T180551507073Z OBSERVATION CITATION\n'+changed[main][i:]
 if len([x for x in items(changed) if is_lu(x)])!=1:raise AssertionError('Source identity failed')
 return changed,dict(key=key,bibliography_action=action,prior_citations=citations(docs,key),candidate_citations=citations(changed,key))
def selftest():
 p=Path('/fixture/main.tex');q=Path('/fixture/refs.tex');panel=r'Exposure \cite{@@KEY@@}.'
 body=r'\label{sec:s86} Body.\begin{thebibliography}{9}\end{thebibliography}'
 D,A=prepare({p:body},p,panel);assert A['bibliography_action']=='added' and A['candidate_citations']==1
 B=body.replace(r'\end{thebibliography}',r'\bibitem{existingLu} Lu. '+DOI+r'\end{thebibliography}')
 _,A=prepare({p:B},p,panel);assert A['key']=='existingLu' and A['bibliography_action']=='reused'
 X,A=prepare({p:r'\label{sec:s86}\input{refs}',q:r'\begin{thebibliography}{9}\end{thebibliography}'},p,panel);assert DOI in X[q]
 assert len(active('x%comment\ny'))==len('x%comment\ny')
 for source in [D,{p:body.replace(r'\end{thebibliography}',r'\bibitem{a} '+DOI+r'\bibitem{b} '+DOI+r'\end{thebibliography}')}]:
  try:prepare(source,p,panel);raise AssertionError('Duplicate accepted')
  except ValueError:pass
 return dict(status='PASS',tests=['add missing reference','reuse existing key','external TeX bibliography','comment positions','block duplicate panel','block duplicate source'])
def run(root,apply):
 root=Path(root).resolve();main=root/'hh_preliminary_analysis.tex';out=root/'met/T39I_20261104T180551507073Z';out.mkdir(parents=True,exist_ok=True)
 for kind in ['READING','METHOD']:
  if (root/f'literature/{kind}_NOTES_v1_add_T39I_20261104T180551507073Z.md').exists():raise ValueError('Notes identifier already used')
 inv=root/'inventory/inventory_3roots.csv'
 if not inv.exists():inv=root/'inventory_3roots.csv'
 with inv.open(encoding='utf-8-sig',newline='') as f:list(csv.DictReader(f))
 docs=collect(root,main);before={p:p.read_bytes() for p in docs}
 P=json.loads((root/'met/T39F/selection_posterior.json').read_text())
 results={r['mask']:r for r in P['results'] if r['block_hours']==168 and r['status']=='CONDITIONAL_BB_COMPUTED'}
 labels=[('pm_all','All PM hours'),('pm_joint_dates','Shared dates'),('pm_no2_any','Any NO$_2$'),('pm_no2_all','All NO$_2$'),('pm_solar_positive','Daylight')]
 if not all(k in results for k,_ in labels):raise ValueError('Required results absent')
 rows=[label+' & '+str(results[k]['common_hours'])+' & '+format(results[k]['Pr_reference_isolation'],'.4f')+r' \\' for k,label in labels]
 panel=r'''\begin{tcolorbox}[breakable,title={Observation support and exposure},colback=pale,colframe=bbnavy]
\textbf{Objects.} Residence concentration and activity-weighted exposure are distinct quantities\cite{@@KEY@@}. Response connectivity is a separate CEAR estimand.
\[
E_i=\frac{1}{T}\sum_{t=1}^{T}\sum_n p_{int}C_{nt},
\]
\[
\sum_n p_{int}=1,\qquad D_{st}(A)=1-\rho_A(C_s,C_t).
\]
\textbf{Premise.} In the seven-day conditional block model, the estimated probability of Tybee remaining isolated until mainland connection varies with the observation mask:
\begin{center}\small\begin{tabular}{@{}lrr@{}}\toprule
Support & Hours & Probability\\\midrule
'''+ '\n'.join(rows)+r'''
\bottomrule\end{tabular}\end{center}
\textbf{Rule.} These are conditional observation-selection contrasts; neither a causal selection mechanism nor population representativeness is identified. Zero or one describes sampled draws, not certainty. For this filtration, block exchangeability remains unverified; inferential grades remain withheld.
\par\textbf{Implication.} Positive solar elevation alone does not reproduce the low isolation probability on shared dates. Calendar-restricted composition therefore requires examination before a stable regional reference is assumed.
\par\textbf{Exposure limit.} Activity-duration weights enter the mobility-based exposure formulation\cite{@@KEY@@}. Those weights and individual health outcomes are absent from this filtration. No personal-dose or freight-attributable health-effect estimate follows.
\end{tcolorbox}'''
 changed,audit=prepare(docs,main,panel);paths=[p for p in docs if changed[p]!=docs[p]]
 audit['changed_paths']=[str(p.relative_to(root)) for p in paths];audit['base_sha256']={str(p.relative_to(root)):sha(before[p]) for p in paths}
 (out/'reference_audit.json').write_text(json.dumps(audit,indent=2))
 with (out/'citation_inventory.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f);w.writerow(['source_file','key','citation_count_before','citation_count_candidate','lu_identity_match'])
  for item in items(changed):w.writerow([str(item['path'].relative_to(root)),item['key'],citations(docs,item['key']),citations(changed,item['key']),is_lu(item)])
 for p in paths:
  b=out/'backup'/p.relative_to(root);b.parent.mkdir(parents=True,exist_ok=True)
  if b.exists() and b.read_bytes()!=before[p]:raise ValueError('Backup mismatch')
  b.write_bytes(before[p])
 (out/'canonical.patch').write_text(''.join(''.join(difflib.unified_diff(docs[p].splitlines(True),changed[p].splitlines(True),fromfile=str(p.relative_to(root)),tofile=str(p.relative_to(root)))) for p in paths),encoding='utf-8')
 source=root/'text_lit/repo/literature/2023 Assessing air pollution exposure misclassification using high-resolution PM2.5 concentration model and human mobility data.txt';reading=[]
 for cmd in [[sys.executable,str(root/'met/T39C/hh_reading_graph_seedguard.py'),str(source),'--root',str(out),'--tag','T39I_20261104T180551507073Z','--seed','static exposure;dynamic exposure;hourly','--maxdf','1','--top-edges','10000'],[sys.executable,str(root/'hh_reading_radius.py'),str(source),'--root',str(out),'--tag','T39I_20261104T180551507073Z','--seed','static exposure;dynamic exposure;hourly','--cover','1']]:
  p=subprocess.run(cmd,capture_output=True,text=True);reading.append(dict(command=cmd,stdout=p.stdout,stderr=p.stderr,returncode=p.returncode))
  if p.returncode:raise RuntimeError(p.stdout+p.stderr)
 (out/'reading_execution.json').write_text(json.dumps(reading,indent=2))
 spec=importlib.util.spec_from_file_location('hygiene',root/'hh_tex_hygiene.py');h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
 if h.residual(panel.replace('@@KEY@@',audit['key'])):raise RuntimeError('Private speech in new panel')
 engine=shutil.which('xelatex')
 if not engine:raise RuntimeError('XeLaTeX absent; patch retained; canonical source unchanged')
 def build(name,contents):
  folder=out/name;tree=folder/'tree';tree.mkdir(parents=True,exist_ok=True)
  for p,raw in contents.items():
   target=tree/p.relative_to(root);target.parent.mkdir(parents=True,exist_ok=True);s=raw
   for m in reversed(list(re.finditer(r'\\input\s*\{([^}]+)\}',active(raw)))):
    q=Path(m.group(1));q=q if q.suffix else q.with_suffix('.tex')
    resolved=next((x.resolve() for x in [root/q,p.parent/q] if x.is_file()),None)
    if resolved not in docs:raise ValueError('Input graph changed')
    s=s[:m.start()]+r'\input{'+(tree/resolved.relative_to(root)).as_posix()+'}'+s[m.end():]
   target.write_text(s,encoding='utf-8')
  entry=tree/main.relative_to(root)
  for k in [1,2,3]:
   _,a,b,c,res=h.run(contents[main]);(folder/f'hygiene_{k}.json').write_text(json.dumps(dict(proposed_pointer_edits=a,proposed_label_edits=b,proposed_guide_edits=c,legacy_residuals=res),indent=2))
   p=subprocess.run([engine,'-interaction=nonstopmode','-halt-on-error','-jobname=review','-output-directory='+str(folder),str(entry)],cwd=root,capture_output=True,text=True)
   (folder/f'compile_{k}.txt').write_text(p.stdout+p.stderr,encoding='utf-8')
   if p.returncode:raise RuntimeError('Compile failed in '+str(folder)+'; canonical source unchanged')
  log=(folder/'review.log').read_text(encoding='utf-8',errors='replace')
  (folder/'warning_context.md').write_text(h.warn_context(entry.read_text(),str(folder/'review.log')),encoding='utf-8')
  norm=lambda x:re.sub(r'(?:input line \d+|lines \d+--\d+|on page \d+)','[position]',x)
  return folder,collections.Counter(norm(x) for x in log.splitlines() if re.search(r'Warning|Overfull|Underfull',x))
 base,bw=build('baseline',docs);candidate,cw=build('candidate',changed)
 new=list((cw-bw).elements());(out/'warning_delta.json').write_text(json.dumps(dict(new=new,baseline=dict(bw),candidate=dict(cw)),indent=2))
 if new:raise RuntimeError('New compile warnings; canonical source unchanged; inspect warning_delta.json')
 aux=(candidate/'review.aux').read_text(encoding='utf-8',errors='replace')
 if r'\bibcite{'+audit['key']+'}' not in aux:raise RuntimeError('Lu citation unresolved')
 for p in paths:
  if p.read_bytes()!=before[p]:raise RuntimeError('Concurrent source edit; no promotion')
 if apply:
  for p in paths:
   if subprocess.check_output(['git','-C',str(root),'status','--porcelain','--',str(p.relative_to(root))]).strip():raise RuntimeError('Existing local source changes; no promotion')
  for p in paths:
   raw=changed[p].replace('\r\n','\n');p.write_bytes(raw.replace('\n','\r\n').encode() if b'\r\n' in before[p] else raw.encode())
 status=dict(canonical_tex_changed=apply,compiled=True,new_compile_warnings=0,legacy_warning_count=sum(bw.values()),visual_QA=False,bibliography=audit,canonical_pdf_changed=False)
 (out/'execution.json').write_text(json.dumps(status,indent=2))
 notes={'READING':'Existing Lu (2023) revisited for citation integration, not newly acquired. Graph and radius executed. Residence concentration, activity-weighted exposure and correlation geometry remain distinct. Citation key '+audit['key']+'.','METHOD':'Active braced-input TeX closure audited. Lu entry '+audit['bibliography_action']+'. Section sec:s86 receives an additive source-cited panel. Baseline and candidate compiled after hygiene inspection; new-warning and citation-resolution gates passed. Legacy hygiene proposals reported, not silently applied. Canonical PDF and visual QA unchanged.'}
 for k,body in notes.items():(root/f'literature/{k}_NOTES_v1_add_T39I_20261104T180551507073Z.md').write_text('# T39I_20261104T180551507073Z\nPrivate research history.\n'+body+'\n',encoding='utf-8')
 artifacts=[p for p in out.rglob('*') if p.is_file()]+[root/f'literature/{k}_NOTES_v1_add_T39I_20261104T180551507073Z.md' for k in notes]
 with (root/'inventory/inventory_delta_T39I_20261104T180551507073Z.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f);w.writerow(['path','bytes','sha256'])
  for p in artifacts:w.writerow([str(p.relative_to(root)),p.stat().st_size,sha(p.read_bytes())])
 print(json.dumps(status,indent=2))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--root',default='.');ap.add_argument('--selftest',action='store_true');ap.add_argument('--apply',action='store_true');a=ap.parse_args()
 if a.selftest:print(json.dumps(selftest(),indent=2))
 else:run(a.root,a.apply)
