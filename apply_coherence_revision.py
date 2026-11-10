from pathlib import Path
import hashlib,json,re,os,tempfile
OLD='c3daaa73b8b2c9c3bd86b0cf5f4f5f87e73e4fe1cf57bba9b8440a62ddcef32c';NEW='c53fa71efd752e888d0c29ce100fecf05786fcaea956d5c86269a21caf58b973'
def digest(t):return hashlib.sha256(t.encode()).hexdigest()
p=Path('hh_preliminary_analysis.tex');raw=p.read_bytes();current=p.read_text(encoding='utf-8')
replacement=Path('hh_preliminary_analysis.revised.tex').read_text(encoding='utf-8')
assert digest(replacement)==NEW,'Replacement changed'
assert digest(current) in (OLD,NEW),'Current TeX differs; nothing overwritten'
notes=json.loads(Path('coherence_notes.json').read_text())
pending=[]
if digest(current)==OLD:pending.append((p,raw,replacement))
for name,key in [('READING_NOTES_v1.md','reading'),('METHOD_NOTES_v1.md','method')]:
 f=Path('literature')/name;r=f.read_bytes();t=f.read_text(encoding='utf-8')
 if '## COHERENCE_REVIEW_20261109' not in t:pending.append((f,r,t+notes[key]))
r=Path('finish_cear_release.py');rb=r.read_bytes();rt=r.read_text(encoding='utf-8')
assert '# REMOTE_IDENTITY_FIX_V1' in rt,'Use the already repaired release runner'
match=re.search(r"EXPECTED='([a-f0-9]+)'",rt);assert match and match[1] in (OLD,NEW),'Unexpected release input hash'
rt=rt[:match.start(1)]+NEW+rt[match.end(1):]
extra="    selected.update(['coherence_notes.json','apply_coherence_revision.py','tensor_response_operators.py','tensor_operator_checks.json','float_argument_audit.json'])\n"
anchor='    selected=sorted(selected);'
assert rt.count(anchor)==1
if extra not in rt:rt=rt.replace(anchor,extra+anchor)
import ast
ast.parse(rt)
if rt!=r.read_text(encoding='utf-8'):pending.append((r,rb,rt))
for f,b,t in pending:assert f.read_bytes()==b,'Concurrent change: '+str(f)
for f,b,t in pending:
 nl='\r\n' if b'\r\n' in b else '\n'
 fd,tmp=tempfile.mkstemp(dir=f.parent,suffix='.tmp')
 with os.fdopen(fd,'wb') as h:h.write(t.replace('\r\n','\n').replace('\n',nl).encode('utf-8'))
 os.replace(tmp,f);print('UPDATED',f,flush=True)
print('Ready for finish_cear_release.py: rebuild, inspect, then publish; no QA gate disabled.')
