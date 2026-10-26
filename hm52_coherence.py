"""HM52: guarded coherence edits. No refit or Dropbox release."""
from pathlib import Path
import argparse,difflib,hashlib,json,re,subprocess,sys
BASE=Path('met/hm52_coherence')
PIN='30d50732f971f5224c869df38df4f34954d45274'
EDITS=[
(r'wait for the files of \secref{sec:next}{\S9 Limitations} and are not asked for on the present evidence',r'lack the identifying evidence required for intervention-specific claims; \secref{sec:next}{\S9 Limitations} states those restrictions without presuming further data delivery'),
(r'The report is internally coherent for the statistician and the meteorologist; it is a specified-but-unfitted model for the transport analyst and a documented list of measures for the policy reader. The open items are all in \S9.',r'The listed checks address distinct estimands; their completion does not resolve sparse weather strata, correction uncertainty or route identification. Interpret each result under its stated conditions and the limitations of \S9.'),
(r'none local: prior sensitivity (\chkref{C10}), $\log$ and Student-$t$ refits (\chkref{C3}, \chkref{C2}, \S7.5) and placebo-in-time (\chkref{C4}) are run',r'Prior sensitivity (\chkref{C10}), likelihood refits (\chkref{C3}, \chkref{C2}, \S7.5) and placebo checks (\chkref{C4}) address the cited fits; weather-block exchangeability, sparse strata, correction uncertainty and route attribution remain unresolved')]
READING='\n## HM52 community knowledge and identification limits\n\nCorburn introduction repository reading aid, blob 9907348ad3296de1c24a80bd16a1a8ae450bfa18; selected paragraphs labelled pp.15,17-19. Original-page verification was not performed. Native graph and radius:28 nodes,44 PMI edges,radius1.894; adjoining pp.18-19 paragraphs selected,5/5 phrase coverage. This is a bounded revisit, not newly acquired literature. The aid distinguishes community involvement in problem framing from experts assigning communities only a values role, and cautions against unjustified generalization.\n\nImplemented consequence: absent connector-specific identification restricts an empirical claim; it does not require community priorities to await a discontinued data request. Existing policy citations remain. No demonstrated local intervention effect or new acquisition is asserted.\n'
METHOD='\n## HM52 coherence and build evidence\n\nThree exact replacements from HM51 coherence_context.txt remove assumed future file delivery, blanket statistical and meteorological adequacy, and none-local. All numerical tables and models remain untouched. Source:1e5234d9, manuscript blob30d50732f971f5224c869df38df4f34954d45274. Changed or ambiguous anchors stop before writes; repeat application is idempotent. Backups remain under .git.\n\nHM51 compile2.txt confirms66 pages and14612975 bytes. Its compiled:false manifest described the earlier patch phase, not the later build. HM52 records completion after two successful compiler calls and matching PDF byte count. Compilation is not visual QA. The microtype footnote warning remains unresolved: line208 is the execution location, not an established root cause. No package suppression or typography change. Native snippet fixtures do not establish full-manuscript layout.\n'
def norm(b):return b.decode('utf-8').replace('\r\n','\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(t):
 b=t.encode();return hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()
def patch(raw):
 text=norm(raw);states=[(text.count(a),text.count(b)) for a,b in EDITS]
 if states==[(0,1)]*len(EDITS):return raw
 if states!=[(1,0)]*len(EDITS):raise ValueError('Changed, partial or ambiguous anchors')
 for a,b in EDITS:text=text.replace(a,b,1)
 return text.replace('\n','\r\n' if b'\r\n' in raw else '\n').encode()
def note(raw,text):
 heading=text.strip().splitlines()[0]
 if heading in norm(raw):
  if text.strip() not in norm(raw):raise ValueError('HM52 note collision')
  return raw
 return raw+text.replace('\n','\r\n' if b'\r\n' in raw else '\n').encode()
def completion(log,size):
 m=re.search(r'Output written on hh_preliminary_analysis\.pdf \((\d+) pages?, (\d+) bytes\)',log)
 if not m or int(m[2])!=size:raise ValueError('Compiler output does not match PDF size')
 return int(m[1])
def main(apply,build):
 if build and not apply:raise ValueError('--build requires --apply')
 f=Path('hh_preliminary_analysis.tex');raw=f.read_bytes();new=patch(raw)
 if raw!=new and blob(norm(raw))!=PIN:raise ValueError('Manuscript changed since inspected commit')
 paths=[(Path('literature/READING_NOTES_v1.md'),READING),(Path('literature/METHOD_NOTES_v1.md'),METHOD)]
 plans=[(p,p.read_bytes(),note(p.read_bytes(),n)) for p,n in paths]
 BASE.mkdir(parents=True,exist_ok=True)
 (BASE/'coherence.patch').write_text(''.join(difflib.unified_diff(norm(raw).splitlines(True),norm(new).splitlines(True))),encoding='utf-8')
 if apply:
  if not Path('.git').is_dir():raise ValueError('Canonical Git working tree required')
  back=Path('.git/hm52_backup');back.mkdir(exist_ok=True)
  for p,old,candidate in [(f,raw,new)]+plans:
   if old!=candidate:
    b=back/(sha(old)+'.bak')
    if b.exists() and b.read_bytes()!=old:raise ValueError('Backup mismatch')
    if not b.exists():b.write_bytes(old)
    p.write_bytes(candidate)
    if p.read_bytes()!=candidate:raise IOError('Write verification failed')
 result={'applied':apply,'source_sha256':sha(f.read_bytes()),'compiled':False,'visual_QA':False,'mirror':False}
 (BASE/'execution.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
 if build:
  for i in [1,2]:
   for label,cmd in [('hygiene',[sys.executable,'hh_tex_hygiene.py']),('compile',['pdflatex','-halt-on-error','-interaction=nonstopmode',str(f)])]:
    with (BASE/f'{label}{i}.txt').open('w',encoding='utf-8') as stream:subprocess.run(cmd,stdout=stream,stderr=subprocess.STDOUT,check=True)
  pdf=Path('hh_preliminary_analysis.pdf');log=(BASE/'compile2.txt').read_text(encoding='utf-8',errors='replace');pages=completion(log,pdf.stat().st_size)
  full=Path('hh_preliminary_analysis.log').read_text(encoding='utf-8',errors='replace').splitlines();src=f.read_text(encoding='utf-8').splitlines();contexts=[]
  for i,line in enumerate(full):
   if re.search(r'Warning:|Overfull|Underfull|^!',line):
    text='\n'.join(full[max(0,i-1):i+5]);contexts.append(text)
    for n in re.findall(r'(?:input line|at lines?)\s+(\d+)',text):
     n=int(n);contexts.append('\n'.join(f'{j+1}: {src[j]}' for j in range(max(0,n-3),min(len(src),n+2))))
  (BASE/'warning_context.txt').write_text('\n\n'.join(contexts) or 'No matched warnings.',encoding='utf-8')
  result.update(compiled=True,pages=pages,pdf_bytes=pdf.stat().st_size,pdf_sha256=sha(pdf.read_bytes()),source_sha256=sha(f.read_bytes()),warning_review_pending=bool(contexts))
 (BASE/'execution.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
def selftest():
 raw=('prefix\r\n'+'\r\n'.join(a for a,b in EDITS)+'\r\nsuffix').encode();new=patch(raw)
 assert patch(new)==new and b'\n' not in new.replace(b'\r\n',b'')
 for bad in [b'none',raw+EDITS[0][0].encode(),raw.replace(EDITS[0][0].encode(),EDITS[0][1].encode())]:
  try:patch(bad)
  except ValueError:pass
  else:raise AssertionError('Bad anchors accepted')
 assert note(note(b'base\n',READING),READING)==note(b'base\n',READING)
 assert completion('Output written on hh_preliminary_analysis.pdf (66 pages, 14612975 bytes).',14612975)==66
 try:completion('Output written on hh_preliminary_analysis.pdf (66 pages, 14612975 bytes).',1)
 except ValueError:pass
 else:raise AssertionError('Wrong PDF accepted')
 print('PASS exact edits, repeat application, CRLF, missing/duplicate/partial refusal, note deduplication, compiler-size match and mismatch. Snippet fixtures only.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');p.add_argument('--apply',action='store_true');p.add_argument('--build',action='store_true');a=p.parse_args()
 if a.selftest:selftest()
 else:main(a.apply,a.build)
