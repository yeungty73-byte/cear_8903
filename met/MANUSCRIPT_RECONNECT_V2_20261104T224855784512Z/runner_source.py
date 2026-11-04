from pathlib import Path
import argparse,collections,csv,datetime,difflib,hashlib,importlib.util,json,re,shutil,subprocess,sys,types
REG='met/UNIFIED02_20261104T215444344476Z'
T39G='met/CEAR_UNIFIED_INTAKE_20261104T160253683995Z/source/run_T39G.py'

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def module(p,n):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def execute(cmd,cwd=None):
 p=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True,encoding='utf-8',errors='replace')
 return p

def git(root,*args):
 p=execute(['git','-C',str(root),*args])
 if p.returncode:raise RuntimeError(p.stdout+p.stderr)
 return p.stdout

def insert_at(s,key,body,active):
 needle=r'\label{'+key+'}';a=active(s)
 if a.count(needle)!=1:raise ValueError('Section anchor absent or ambiguous: '+key)
 i=a.index(needle)+len(needle)
 return s[:i]+'\n'+body+'\n'+s[i:]

def panel(title,body):
 return r'\begin{tcolorbox}[breakable,title={'+title+r'},colback=pale,colframe=bbnavy]'+'\n'+body+'\n'+r'\end{tcolorbox}'


def update_l1_guide(text):
 lines=text.splitlines(keepends=True)
 hits=[i for i,l in enumerate(lines) if re.match(r'^\s*\\lnk\{(?:L1|1)\}',l)]
 if len(hits)!=1:raise ValueError('Expected exactly one L1 guide row')
 i=hits[0];line=lines[i];positions=[];depth=0;j=0
 while j<len(line):
  ch=line[j]
  if ch=='\\':
   j+=2;continue
  if ch=='{':depth+=1
  elif ch=='}':depth-=1
  elif ch=='&' and depth==0:positions.append(j)
  if depth<0:raise ValueError('Unbalanced guide row')
  j+=1
 if depth!=0 or len(positions)!=3:raise ValueError('Expected four top-level guide cells')
 last=line[positions[-1]+1:]
 ending=re.search(r'\\\\(?:\[[^\]]*\])?\s*(?:%[^\r\n]*)?(?:\r?\n)?$',last)
 if ending is None:raise ValueError('Guide row terminator not found')
 conclusion=' Conditional class-specific associations remain; observation selection changes connectivity. Neither result validates a universal reference or identifies a freight source. The all-source model remains unfitted. '
 updated=line[:positions[-1]+1]+conclusion+last[ending.start():]
 assert updated[:positions[-1]+1]==line[:positions[-1]+1]
 lines[i]=updated
 return ''.join(lines),True

def native_tests():
 f=lambda x:re.sub(r'(?m)^%[^\n]*','',x)
 s=r'\label{sec:model}Original'
 assert 'INSERT' in insert_at(s,'sec:model','INSERT',f)
 for bad in ['',s+s]:
  try:insert_at(bad,'sec:model','INSERT',f);raise AssertionError('Ambiguous anchor accepted')
  except ValueError:pass
 row=r'\lnk{1} & Question with \& & \hyperref[x]{Route} & Old standing.\\'+'\n'
 updated,ok=update_l1_guide(row)
 assert ok and updated.rsplit('&',1)[0]==row.rsplit('&',1)[0]
 for bad in [r'\lnk{1} & Question & Third cell.\\',row+row]:
  try:update_l1_guide(bad);raise AssertionError('Malformed guide accepted')
  except ValueError:pass
 return dict(status='PASS',tests=['unique section insertion','missing/duplicate anchors rejected','four-column guide','escaped ampersand','question and route preserved','wrong column count rejected','duplicate guide rejected'],compile_executed=False)

def publish(root,paths,message):
 git(root,'diff','--cached','--quiet');git(root,'add','-f','--',*paths)
 staged=git(root,'diff','--cached','--name-only','-z').split(chr(0));dirs=[p for p in paths if (root/p).is_dir()]
 if any(p and not(p in paths or any(p.startswith(d+'/') for d in dirs)) for p in staged):raise RuntimeError('Unrelated staged paths')
 git(root,'commit','-m',message);head=git(root,'rev-parse','HEAD').strip();git(root,'push','origin',head+':refs/heads/main')
 if git(root,'ls-remote','origin','refs/heads/main').split()[0]!=head:raise RuntimeError('Remote advanced; inspect publication')
 print('VERIFIED_REMOTE_HEAD='+head,flush=True)

def review(root,pub):
 root=Path(root).resolve()
 if Path(git(root,'rev-parse','--show-toplevel').strip()).resolve()!=root:raise ValueError('Run at repository root')
 if pub:
  if git(root,'branch','--show-current').strip()!='main':raise ValueError('Expected main')
  git(root,'diff','--cached','--quiet')
 inv=root/'inventory/inventory_3roots.csv'
 if not inv.exists():inv=root/'inventory_3roots.csv'
 with inv.open(encoding='utf-8-sig',newline='') as f:list(csv.DictReader(f))
 import pandas as pd
 ep=root/'met/T39E/posterior.json';fp=root/'met/T39F/selection_posterior.json'
 E=json.loads(ep.read_text());F=json.loads(fp.read_text())
 if E.get('joint_hours')!=256:raise ValueError('Published joint-hour support changed; revise manuscript numbers')
 pairs={x['block_hours']:x for x in E.get('paired_contrasts',[])}
 if 168 not in pairs or round(pairs[168]['q05'],4)!=0.2011 or round(pairs[168]['q95'],4)!=0.4082:raise ValueError('Published paired contrast changed')
 frows={r['mask']:r for r in F['results'] if r['block_hours']==168 and r['status']=='CONDITIONAL_BB_COMPUTED'}
 for k,n,p in [('pm_all',5712,1.0),('pm_joint_dates',1161,0.0),('pm_no2_all',256,0.1275)]:
  if k not in frows or frows[k]['common_hours']!=n or abs(frows[k]['Pr_reference_isolation']-p)>1e-9:raise ValueError('Published mask result changed: '+k)
 if frows.get('pm_solar_positive',{}).get('common_hours')!=2767 or round(frows['pm_solar_positive']['Pr_reference_isolation'],3)!=0.998:raise ValueError('Daylight support changed')
 if abs(pairs[168]['Pr_NO2_mainland_scale_gt_PM25']-1.0)>1e-9:raise ValueError('Paired contrast probability changed')
 registry=pd.read_csv(root/REG/'series_registry.csv');traffic=registry[registry.source_family.eq('tada_daily')]
 evidence=dict(total_series=len(registry),numeric_series=int((registry.numeric_rows>0).sum()),traffic_numeric_rows=int(traffic.numeric_rows.sum()),traffic_repeated_series_date_rows=int(traffic.repeated_numeric_date_rows.sum()))
 tag='MANUSCRIPT_RECONNECT_V2_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ');out=root/'met'/tag;out.mkdir(parents=True,exist_ok=False)
 (out/'runner_source.py').write_bytes(Path(__file__).read_bytes())
 g=module(root/T39G,'integration_helpers');i=module(root/'run_T39I.py','engine_adapter');h=i.load_helper(root);hyg=module(root/'hh_tex_hygiene.py','hygiene')
 main=root/'hh_preliminary_analysis.tex';docs=g.collect(root,main);original={p:p.read_bytes() for p in docs};base=dict(docs);base[main]=h.fix_preamble(base[main])
 obs=panel('Observation geometry and personal exposure',r'\textbf{Premise.} On 256 jointly observed hours, the seven-day conditional block comparison gave a positive mainland-threshold contrast between NO$_2$ and PM$_{2.5}$ in all 400 sampled draws, with a 90\% interval of $[0.2011,0.4082]$. This is a contrast of rank-based connectivity, not pollutant mass.\par '+r'\textbf{Boundary.} Residence concentration, activity-weighted personal exposure and source attribution are different estimands\cite{@@KEY@@}. None is recovered merely from persistent components. The block model and selection mechanism require separate assessment.\par '+r'\textbf{Decision consequence.} Resident, driver and carrier benefits require their own outcome and intervention models; the present topology results do not establish a joint benefit.')
 candidate,audit=g.prepare(base,main,obs)
 contract=panel('Scope of the combined observation system',r'\textbf{Objects.} Each source $j$ has observations $y_j$, support $\mathcal O_j$, instrument state and measurement units. The modeling domain is $\mathcal O=\bigcup_j\mathcal O_j$, not an all-source complete-case intersection.\par '+r'\textbf{Rule.} Source identity, quality flags, sampling duration and product lineage remain attached to observations. A satellite column is not a ground concentration; a traffic count is not emission mass; a modeled air-quality field is not an independent monitor by default.\par '+r'\textbf{Status.} Topology has informed support diagnostics. An all-source, topology-informed meteorological and logistical posterior has not yet been fitted. Earlier source-specific fits remain comparators, not marginals of a demonstrated unified fit.')
 candidate[main]=insert_at(candidate[main],'sec:setup',contract,g.active)
 model=panel('Coupled dynamics and observation operators',r'\textbf{Formulation.} The proposed common state satisfies\[\begin{aligned}z_{t+1}&=\mathcal T_\theta(z_t;m_t,g)\\&\quad+\mathcal E_\theta(q_t)+\eta_t,\\y_j&=H_jz+b_j+\epsilon_j.\end{aligned}\] Here the source-activity vector is \[q_t=(q_t^{\mathrm{road}},q_t^{\mathrm{vessel}},q_t^{\mathrm{other}}).\] '+r'\textbf{Interpretation.} Meteorology and terrain constrain transport; road and vessel activity inform source terms; $H_j$ represents each instrument or product support. Learned tensor and shape representations belong inside protected training partitions, with absolute scale, clock and geography retained unless an explicit estimand justifies an invariance.\par '+r'\textbf{Gate.} A valid marginal kernel does not establish a valid joint covariance. Calibration, temporal dependence, source transfer and held-out prediction must be checked for this formulation. The equation is a model specification, not an executed fit.\par '+r'\textbf{Connection.} The exposure distinction is developed in \hyperref[sec:s86]{the environmental-justice decision analysis}.')
 candidate[main]=insert_at(candidate[main],'sec:model',model,g.active)
 result=panel('Current analytical standing across sources',r'\textbf{Observed support.} The seven-day PM$_{2.5}$ isolation probability was 1.000 on 5712 available hours but 0.1275 on the 256 joint hours. Positive solar elevation alone gave approximately 0.998 on 2767 hours, whereas restricting to the dates represented in the joint sample gave zero successes among 400 isolation-event draws on 1161 hours. These summaries are conditional on their respective masks and block models.\par '+r'\textbf{Input lineage.} The observation registry contains '+str(evidence['total_series'])+' entries, '+str(evidence['numeric_series'])+' with numeric records. Its traffic component has '+str(evidence['traffic_repeated_series_date_rows'])+r' repeated station--direction--quantity--date rows. Partial text extracts and whole-file extracts occur together; value-level duplicate and conflict resolution is required before fitting.\par '+r'\textbf{Consequence.} The 2023 AIS series overlaps historical reference observations but not the 2024--2026 canonical panel. Historical-to-contemporary transfer therefore requires assumptions that must be tested, not a calendar relabeling.\par '+r'\textbf{Judgement.} Support-sensitive connectivity and a typed registry strengthen the observation model; they do not independently establish a freight-source effect or a neighborhood-wide intervention benefit. These conditions qualify the model in \hyperref[sec:model]{the model section}.')
 candidate[main]=insert_at(candidate[main],'sec:next',result,g.active)
 candidate[main],guide_updated=update_l1_guide(candidate[main])
 for p,s in candidate.items():
  q=out/'canonical_candidate'/p.relative_to(root);q.parent.mkdir(parents=True,exist_ok=True);q.write_text(s,encoding='utf-8')
 patch=''.join(''.join(difflib.unified_diff(docs[p].splitlines(True),candidate[p].splitlines(True),fromfile=str(p.relative_to(root)),tofile=str(p.relative_to(root)))) for p in docs)
 (out/'canonical.patch').write_text(patch,encoding='utf-8')
 source=root/'text_lit/repo/literature/2022 Fully nonseparable Gneiting covariance functions for multivariate space–time data.txt';logs=[]
 for command in [[sys.executable,str(root/'met/T39C/hh_reading_graph_seedguard.py'),str(source),'--root',str(out/'reading'),'--tag','MANUSCRIPT','--seed','covariance;temporal;variables','--maxdf','1','--top-edges','10000'],[sys.executable,str(root/'hh_reading_radius.py'),str(source),'--root',str(out/'reading'),'--tag','MANUSCRIPT','--seed','covariance;temporal;variables','--cover','1']]:
  p=execute(command);logs.append(dict(command=command,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr))
  if p.returncode:break
 (out/'reading_execution.json').write_text(json.dumps(logs,indent=2),encoding='utf-8')
 def build(label,contents):
  folder=out/label;tree=folder/'tree';tree.mkdir(parents=True)
  for p,raw in contents.items():
   s=raw
   for m in reversed(list(re.finditer(r'\\input\s*\{([^}]+)\}',g.active(raw)))):
    q=Path(m.group(1));q=q if q.suffix else q.with_suffix('.tex');resolved=next((x.resolve() for x in [root/q,p.parent/q] if x.is_file()),None)
    if resolved not in docs:raise ValueError('Input closure changed')
    s=s[:m.start()]+r'\input{'+(tree/resolved.relative_to(root)).as_posix()+'}'+s[m.end():]
   target=tree/p.relative_to(root);target.parent.mkdir(parents=True,exist_ok=True);target.write_text(s,encoding='utf-8')
  engine=shutil.which('xelatex')
  if not engine:raise RuntimeError('XeLaTeX not found')
  entry=tree/main.relative_to(root)
  for n in [1,2,3]:
   _,a,b,c,res=hyg.run(contents[main]);(folder/f'hygiene_{n}.json').write_text(json.dumps(dict(proposed_pointer_edits=a,proposed_label_edits=b,proposed_guide_edits=c,legacy_residuals=res),indent=2))
   p=execute([engine,'-recorder','-file-line-error','-interaction=nonstopmode','-halt-on-error','-jobname=review','-output-directory='+str(folder),str(entry)],cwd=root)
   (folder/f'compile_{n}.txt').write_text(p.stdout+p.stderr,encoding='utf-8')
   (folder/f'warning_context_{n}.md').write_text(hyg.warn_context(entry.read_text(),str(folder/'review.log')),encoding='utf-8')
   if p.returncode:
    lines=(p.stdout+p.stderr).splitlines();k=next((k for k,l in enumerate(lines) if l.lstrip().startswith('!') or re.search(r'\.tex:\d+:',l)),max(0,len(lines)-80))
    (folder/'first_fatal.txt').write_text('\n'.join(lines[max(0,k-5):k+60]),encoding='utf-8');raise RuntimeError(label+' compilation failed')
  text=(folder/'review.log').read_text(encoding='utf-8',errors='replace');norm=lambda x:re.sub(r'(?:input line \d+|lines \d+--\d+|detected at line \d+|on page \d+)','[position]',x)
  return collections.Counter(norm(l) for l in text.splitlines() if re.search(r'Warning|Overfull|Underfull',l))
 error=None;new=[];bw={};cw={};compiled=False
 try:
  bw=build('baseline',base);cw=build('candidate',candidate);new=list((cw-bw).elements());compiled=True
  shutil.copy2(out/'candidate/review.pdf',out/'cear_8903_prelim_REVIEW.pdf')
 except Exception as e:error=repr(e)
 for p,raw in original.items():
  if p.read_bytes()!=raw:raise RuntimeError('Canonical source changed during review; no promotion')
 changed=[p for p in docs if candidate[p]!=docs[p]]
 manifest=dict(compiled=compiled,error=error,new_warning_lines=new,legacy_warning_count=sum(bw.values()),candidate_warning_count=sum(cw.values()),visual_QA=False,guide_updated=guide_updated,evidence_hashes={str(p.relative_to(root)):sha(p) for p in [ep,fp,root/REG/'series_registry.csv']},model_fitted=False,canonical_promoted=False,base_hashes={str(p.relative_to(root)):hashlib.sha256(b).hexdigest() for p,b in original.items()},candidate_hashes={str(p.relative_to(root)):sha(out/'canonical_candidate'/p.relative_to(root)) for p in docs},changed_paths=[str(p.relative_to(root)) for p in changed],pdf_sha256=sha(out/'candidate/review.pdf') if compiled else None,reference=audit,registry_evidence=evidence,reading_completed=(len(logs)==2 and all(x['returncode']==0 for x in logs)),whole_argument_revision_complete=False)
 (out/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
 notes={'READING':'Allard et al. (2022) source graph/radius status is recorded in reading_execution.json; success must be verified rather than inferred from process initiation. Dryden-Mardia p.221 examined natively as a repository quotation; mean-shape tests do not establish transfer across temporal regimes. No new full-book reading or empirical fit is claimed.','METHOD':'Four-column reader-guide parser repaired; first three cells preserved. Coupled-state display split into aligned lines with an explicitly defined source vector, without font scaling. Canonical TeX-to-PDF workflow restored as a full-source candidate with coordinated changes at setup, model, main analysis and decision sections. Registry repetition and observation-selection findings explicitly limit the interpretation. Source-specific historical fits remain comparators. Candidate compiled='+str(compiled)+'; no canonical promotion or visual QA yet. No all-source posterior claimed.'}
 paths=[out.relative_to(root).as_posix()]
 for kind,body in notes.items():
  p=root/'literature'/(kind+'_NOTES_v1_add_'+tag+'.md');p.write_text('# Manuscript reconciliation\nPrivate research history.\n'+body+'\n',encoding='utf-8');paths.append(p.relative_to(root).as_posix())
 index=root/'inventory'/('inventory_delta_'+tag+'.csv');files=[p for p in out.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
 pd.DataFrame([dict(path=p.relative_to(root).as_posix(),bytes=p.stat().st_size,sha256=sha(p)) for p in files]).to_csv(index,index=False);paths.append(index.relative_to(root).as_posix())
 print('REVIEW_DIRECTORY='+out.relative_to(root).as_posix(),flush=True);print(json.dumps({k:manifest[k] for k in ['compiled','error','new_warning_lines','legacy_warning_count','guide_updated','canonical_promoted']},indent=2),flush=True)
 if pub:publish(root,paths,'Reconcile manuscript setup, model, analytical standing and decision interpretation')
 if error:raise RuntimeError('Review failed; evidence preserved and publication attempted: '+str(out))

def promote(root,review_dir,qa_reviewed,pub):
 root=Path(root).resolve();folder=(root/review_dir).resolve()
 if not folder.is_relative_to(root):raise ValueError('Review outside repository')
 if not qa_reviewed:raise ValueError('Use --qa-reviewed only after inspecting the full candidate PDF and warning reports')
 M=json.loads((folder/'manifest.json').read_text())
 if not M['compiled'] or M['error'] or M['new_warning_lines']:raise ValueError('Compile/new-warning gate not passed')
 if not M.get('reading_completed') or not M.get('guide_updated'):raise ValueError('Reading or reader-guide update incomplete; do not promote')
 for rel,h in M.get('evidence_hashes',{}).items():
  if sha(root/rel)!=h:raise ValueError('Analytical evidence changed: '+rel)
 if pub and git(root,'branch','--show-current').strip()!='main':raise ValueError('Expected main')
 git(root,'diff','--cached','--quiet')
 for rel,h in M['base_hashes'].items():
  if sha(root/rel)!=h:raise ValueError('Canonical source changed: '+rel)
 for rel,h in M['candidate_hashes'].items():
  if sha(folder/'canonical_candidate'/rel)!=h:raise ValueError('Candidate source changed')
 pdf=folder/'candidate/review.pdf'
 if sha(pdf)!=M['pdf_sha256']:raise ValueError('Candidate PDF changed')
 targets=M['changed_paths']+['hh_preliminary_analysis.pdf','cear_8903_prelim.pdf']
 backup=folder/'promotion_backup';backup.mkdir(exist_ok=False)
 for rel in targets:
  p=root/rel
  if p.exists():q=backup/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
 for rel in M['changed_paths']:shutil.copy2(folder/'canonical_candidate'/rel,root/rel)
 for rel in ['hh_preliminary_analysis.pdf','cear_8903_prelim.pdf']:shutil.copy2(pdf,root/rel)
 receipt=folder/'promotion.json';receipt.write_text(json.dumps(dict(canonical_promoted=True,visual_QA='User attested via --qa-reviewed',new_compile_warnings=0,legacy_warnings_user_reviewed=True,pdf_sha256=sha(pdf),model_fitted=False),indent=2))
 print('CANONICAL_SOURCE_AND_BOTH_PDFS_UPDATED',flush=True)
 if pub:publish(root,targets+[str(receipt.relative_to(root)),str(backup.relative_to(root))],'Promote reviewed coherent manuscript source and synchronized preliminary PDFs')

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--selftest',action='store_true');p.add_argument('--publish',action='store_true');p.add_argument('--promote');p.add_argument('--qa-reviewed',action='store_true');a=p.parse_args()
 if a.selftest:print(json.dumps(native_tests(),indent=2))
 elif a.promote:promote(a.root,a.promote,a.qa_reviewed,a.publish)
 else:review(a.root,a.publish)
