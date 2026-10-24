from pathlib import Path
import re
p=Path('hh_preliminary_analysis.tex')
s=p.read_bytes().decode('utf-8')
anchor=r'\begin{derivation}{Siting on, not siting of: the redlining--route test}'
if s.count(anchor)!=1: raise SystemExit('Expected exactly one siting panel; source unchanged')
a=s.index(anchor); b=s.index(r'\end{derivation}',a)
lines=s[a:b].splitlines(True)
hits=[i for i,l in enumerate(lines) if l.lstrip().startswith(r'\dl{\textsc{Status.}')]
if len(hits)!=1: raise SystemExit('Expected one single-line Status macro; source unchanged')
i=hits[0]; line=lines[i]; core=line.rstrip('\r\n'); eol=line[len(core):]
balance=lambda x:sum(1 if c=='{' else -1 for c in re.findall(r'(?<!\\)[{}]',x))
if balance(core)==0:
    print('Siting Status already balanced; no edit')
else:
    if balance(core)!=-1 or not core.endswith('}'): raise SystemExit('Unexpected brace structure; source unchanged')
    fixed=core[:-1]
    if balance(fixed)!=0: raise SystemExit('Repair did not balance the Status macro')
    backup=Path('tex_staged/hh_preliminary_analysis_before_HM38.tex')
    if backup.exists(): raise SystemExit('HM38 backup already exists; source unchanged')
    backup.parent.mkdir(parents=True,exist_ok=True)
    backup.write_bytes(s.encode('utf-8')); lines[i]=fixed+eol
    p.write_bytes((s[:a]+''.join(lines)+s[b:]).encode('utf-8'))
    print('Removed one surplus closing brace from siting Status; backup retained')
