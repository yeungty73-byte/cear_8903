"""HM73: source-wide derivation interpretation and interval/closed-data correction."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys
import numpy as np
import pandas as pd
from scipy.stats import norm,t as student
import hm73_engine as E
BASE=Path('met/hm73_audit')
READING='\n## HM73 inference scope and operational proxies\n\nExamined text_lit/repo/literature/2004 How much should we trust differences-in-differences estimates.txt,extracted pp1-10 returned by the connector,especially pp1,3,8,10;serially dependent data can invalidate nominal intervals even with normal innovations. Examined giuliano2007_ab2650_excerpt.txt,pp1-8 as staged;appointments and regulation did not automatically reduce measured queues or transaction times. These sources limit the inferential and policy claims,not merely decorate the bibliography. Examined the authors HonestDiD README blob6f3f883bb93bf5daff3b7dfcb70554a6e69ba938:relative-magnitudes inference requires event-study coefficients and their joint covariance and accounts for estimated pre-trends. The manuscript scalar maximum and widened normal band are not that implementation.\n'
METHOD='\n## HM73 canonical source audit\n\nVerified HM72 canonical source,49derivation boxes,3missing explicit goals. Authored a distinct conclusion and stable label for each box;23section briefs contain72links reaching all49derivation targets. Explicit conclusions do not certify every model. The49interval-related lines of the earlier baseline were inventoried,not all empirically recalibrated.\n\nLegacy multiplier is1.96,not1.98. C1 contains conditional bootstrap-shape diagnostics;C2 and model-law diagnostics concern other random objects. C1 uses fixed nuisance projection and single-day resampling and does not establish joint coverage for the target and noisy maximum of placebo interactions. Retain numerical envelope as descriptive,move it into model checks,and withdraw the quarter-departure robustness inference. Do not replace it with a Student-t critical value or label bootstrap sign fractions as posterior probabilities by fiat. Three-site PIT non-rejection does not certify calibration.\n\nGPA R002587 is outside the current acquisition plan per author instruction;no inferred agency reason or new request. Historical request entries are preserved with an appended status. Existing road counts,monthly public turn times and vessel activity are scope-limited proxies,not interchangeable gate flows. Shared downstream total leaves a routing null direction. No new empirical causal fit.\n'
STATUS='\n## HM73 acquisition boundary\n\nAuthor instruction for the current manuscript:the GPA R002587 route is a dead end and is not a prospective data source. Earlier acknowledgements and forecast entries above remain historical records,not the current acquisition plan. No renewed request or follow-up is proposed. Public releases already obtained can provide dated aggregate context;they do not supply hourly gate counts,route shares or neighborhood exposure. No reason for the acquisition failure is inferred here.\n'
def call(args,name):
 with (BASE/name).open('w',encoding='utf-8') as f:return subprocess.run(args,stdout=f,stderr=subprocess.STDOUT).returncode

def analytics():
 rows=[]
 for design,d in [('calendar_month',-.66),('year_month',-.36)]:
  for c in [1.96,1.98]:
   for M in [0,.25,.5]:
    r=M*.54+c*.27;rows.append(dict(design=design,c=c,M=M,lower=d-r,upper=d+r,zero_crossing=max(0,(abs(d)-c*.27)/.54),status='DESCRIPTIVE_NO_COVERAGE_CLAIM'))
 pd.DataFrame(rows).to_csv(BASE/'legacy_arithmetic.csv',index=False)
 pd.DataFrame([dict(law='normal',coverage=norm.cdf(1.96)-norm.cdf(-1.96)),dict(law='variance1_Student_t3',coverage=student.cdf(1.96*np.sqrt(3),3)-student.cdf(-1.96*np.sqrt(3),3)),dict(law='variance1_three_point',coverage=.75)]).assign(scope='MATHEMATICAL_EXAMPLE_NOT_CEAR_VALIDATION').to_csv(BASE/'coverage_counterexample.csv',index=False)

def main(a):
 if not Path('.git').is_dir():raise ValueError('Use canonical repository')
 if a.publish and not a.build:raise ValueError('--publish requires --build')
 P=json.loads(Path('hm73_revision.json').read_text(encoding='utf-8'));f=Path('hh_preliminary_analysis.tex');s=f.read_text(encoding='utf-8');h=E.sha(s.encode())
 BASE.mkdir(parents=True,exist_ok=True);(BASE/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}',encoding='utf-8')
 if h==P['after_sha256']:
  new=s;report=dict(boxes=49,goals=49,explicit_conclusions=49,section_briefs=23,status='IDEMPOTENT')
 else:new,report=E.apply(s,P)
 if E.sha(new.encode())!=P['after_sha256']:raise ValueError('Native candidate mismatch')
 analytics()
 sources=[('text_lit/repo/literature/2004 How much should we trust differences-in-differences estimates.txt','serial correlation;standard error;confidence;bootstrap'),('text_lit/repo/literature/giuliano2007_ab2650_excerpt.txt','appointments;queuing;turn times;emissions')]
 for k,(source,seed) in enumerate(sources):
  for tool in ['graph','radius']:
   cmd=[sys.executable,'hh_reading_'+tool+'.py',source,'--root',str(BASE),'--tag','HM73','--seed',seed]
   cmd+=['--klocal','30','--maxdf','0.95','--top-edges','100000'] if tool=='graph' else ['--cover','1.0','--maxpar','12']
   if call(cmd,f'reading{k}_{tool}.log'):raise RuntimeError('Reading pipeline failed')
 plans=[]
 for path,note,marker in [('literature/READING_NOTES_v1.md',READING,'## HM73 '),('literature/METHOD_NOTES_v1.md',METHOD,'## HM73 '),('DATA_REQUESTS.md',STATUS,'## HM73 acquisition')]:
  p=Path(path);v=p.read_text(encoding='utf-8')
  if marker in v:
   if note.strip() not in v:raise ValueError('Append-only note collision')
  else:plans.append((p,note))
 if new!=s:
  backup=Path('.git/hm73_backup');backup.mkdir(exist_ok=True);b=backup/(E.sha(f.read_bytes())+'.tex')
  if not b.exists():b.write_bytes(f.read_bytes())
  f.write_bytes(new.encode())
  template=Path('hm71_policy_section.tex');a0=new.index('% HM71_BEGIN\n')+len('% HM71_BEGIN\n');a1=new.index('% HM71_END\n',a0);old=template.read_bytes();bt=backup/('section.'+E.sha(old)+'.tex')
  if not bt.exists():bt.write_bytes(old)
  template.write_bytes(new[a0:a1].encode())
 for p,note in plans:
  with p.open('a',encoding='utf-8',newline='\n') as stream:stream.write(note)
 rows=[]
 for p in E.panels(new):rows.append(dict(title=p['title'],line=new[:p['start']].count('\n')+1,goal=r'\dgoal{' in p['body'],conclusion=r'\dconclusion{' in p['body'],label=E.label(p['title'])))
 pd.DataFrame(rows).to_csv(BASE/'all_derivations.csv',index=False)
 receipt=dict(**report,source_sha256=P['after_sha256'],compiled=False,visual_QA=False,all_intervals_calibrated=False,mirror=False)
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if a.build:
  import hh_tex_hygiene as hygiene
  for i in [1,2]:
   if call([sys.executable,'hh_tex_hygiene.py','--dry'],f'hygiene{i}.txt'):raise RuntimeError('Hygiene failed')
   if hygiene.run(f.read_text(encoding='utf-8'))[0]!=new:raise ValueError('Additional hygiene edits require review')
   rc=call(['pdflatex','-halt-on-error','-interaction=nonstopmode',str(f)],f'compile{i}.txt');log=f.with_suffix('.log').read_text(encoding='utf-8',errors='replace');lines=new.splitlines();contexts=[]
   for m in re.finditer(r'(?m)^.*(?:Warning:|Overfull|Underfull|^!).*(?:\n[^\n]*){0,4}',log):
    block=m[0];contexts.append(block)
    for n in set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',block))):contexts.append('\n'.join(f'{j+1}: {lines[j]}' for j in range(max(0,n-3),min(len(lines),n+2))))
   (BASE/f'warning_context{i}.txt').write_text('\n\n'.join(contexts),encoding='utf-8')
   if rc:raise RuntimeError('Compilation failed;see logs')
  if re.search('undefined|multiply defined',log,re.I):raise ValueError('Reference resolution failed')
  pdf=f.with_suffix('.pdf')
  if not pdf.exists() or not pdf.stat().st_size:raise ValueError('No PDF')
  receipt.update(compiled=True,pdf_sha256=E.sha(pdf.read_bytes()),warning_review_pending=bool(contexts),status='COMPILED_VISUAL_QA_PENDING')
  (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(json.dumps(receipt,indent=2))
 if a.publish:
  paths=['hm73_apply.py','hm73_engine.py','hm73_revision.json','hh_preliminary_analysis.tex','hm71_policy_section.tex',str(BASE),'literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md','DATA_REQUESTS.md']
  subprocess.run(['git','add','-f','--',*paths],check=True);rc=subprocess.run(['git','diff','--cached','--quiet','--',*paths]).returncode
  if rc not in [0,1]:raise RuntimeError('git diff failed')
  if rc:subprocess.run(['git','commit','--only','-m','HM73 derivation conclusions,interval scope and closed-GPA manuscript revision','--',*paths],check=True)
  subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True);subprocess.run(['git','push','origin','main'],check=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--build',action='store_true');p.add_argument('--publish',action='store_true');main(p.parse_args())
