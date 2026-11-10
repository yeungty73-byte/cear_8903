import json,re,hashlib,os,tempfile
from pathlib import Path
p=Path('hh_preliminary_analysis.tex');raw=p.read_bytes();s=raw.decode('utf-8').replace('\r\n','\n')
payload=json.loads(Path(__file__).with_name('support_synthesis_payload.json').read_text(encoding='utf-8'))
marker='% BEGIN BASELINE_SUPPORT_SYNTHESIS_20261109'
if marker in s: raise SystemExit('Already integrated; no overwrite performed.')
anchor=r'\label{dr:clock_source_results}'
if s.count(anchor)!=1: raise SystemExit('Expected clock-source derivation absent or duplicated; nothing written.')
a=s.index(anchor);b=s.index(r'\end{derivation}',a)+len(r'\end{derivation}')
new=s[:b]+'\n'+payload['tex']+s[b:]
bibkey='sahu2022support'
if r'\bibitem{'+bibkey+'}' not in new:
    target=r'\end{thebibliography}'
    assert new.count(target)==1
    new=new.replace(target,payload['bib']+'\n'+target)
oldlabels=re.findall(r'\\label\{([^}]+)\}',s);labels=re.findall(r'\\label\{([^}]+)\}',new)
assert len(labels)==len(set(labels)) and set(oldlabels)<=set(labels)
for ref in ['sec:s852','dr:grade']:assert ref in new
pending=[(p,raw,new)]
for name,key in [('READING_NOTES_v1.md','reading'),('METHOD_NOTES_v1.md','method')]:
    f=Path('literature')/name
    if not f.is_file():raise SystemExit('Principal note missing: '+str(f)+'; nothing written.')
    r=f.read_bytes();t=r.decode('utf-8')
    if '## BASELINE_SUPPORT_SYNTHESIS_20261109' not in t:pending.append((f,r,t+payload[key]))
for f,r,t in pending:assert f.read_bytes()==r,'Concurrent edit: '+str(f)
for f,r,t in pending:
    nl='\r\n' if b'\r\n' in r else '\n'
    data=t.replace('\r\n','\n').replace('\n',nl).encode('utf-8')
    fd,tmp=tempfile.mkstemp(dir=f.parent,suffix='.tmp')
    with os.fdopen(fd,'wb') as h:h.write(data)
    os.replace(tmp,f)
    print('OVERWROTE',f,'sha256',hashlib.sha256(data).hexdigest(),flush=True)
print('TeX and principal notes updated; PDF NOT rebuilt; GitHub NOT changed.',flush=True)
