from pathlib import Path
import re,json,hashlib,os,tempfile,ast
OLD='721c69f1a8a51c04b0c77a860229e76e850a09b6630004a078e4d1964433d5df';NEW='cc2f3b26d81b9e7ac7f51d51f54ac2af2c3ccde04f4453ffd88875de8516f7b9'
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def write(p,s):
 p=Path(p);fd,tmp=tempfile.mkstemp(dir=p.parent,suffix='.tmp')
 with os.fdopen(fd,'wb') as f:f.write(s.encode('utf-8'))
 os.replace(tmp,p)
p=Path('hh_preliminary_analysis.tex');s=p.read_text(encoding='utf-8');replacement=Path('hh_preliminary_analysis.abstract.tex').read_text(encoding='utf-8')
assert sha(s) in (OLD,NEW),'Source changed; nothing overwritten'
assert sha(replacement)==NEW,'Replacement differs'
r=Path('finish_cear_release.py');rt=r.read_text(encoding='utf-8');m=re.search(r"EXPECTED='([a-f0-9]+)'",rt);assert m and m[1] in (OLD,NEW)
notes=json.loads(Path('abstract_notes.json').read_text(encoding='utf-8'))
for f in ['READING_NOTES_v1.md','METHOD_NOTES_v1.md']:assert (Path('literature')/f).is_file()
rt=rt[:m.start(1)]+NEW+rt[m.end(1):]
extra="    selected.update(['apply_abstract_revision.py','guide_abstract.tex','abstract_notes.json','abstract_checks.json','abstract_observation_audit.csv','break_prior_normalization_check.csv'])\n"
anchor='    selected=sorted(selected);';assert rt.count(anchor)==1
if extra not in rt:rt=rt.replace(anchor,extra+anchor)
ast.parse(rt)
write(p,replacement)
for name,key in [('READING_NOTES_v1.md','reading'),('METHOD_NOTES_v1.md','method')]:
 f=Path('literature')/name;t=f.read_text(encoding='utf-8')
 if '## ABSTRACT_20261110' not in t:write(f,t+notes[key])
write(r,rt)
print('UPDATED root TeX, abstract/conclusion, SO2 evidence scope, principal notes and release hash. Rebuild and inspect before publishing.')
