from pathlib import Path
import json,re,hashlib,os,tempfile,subprocess,sys,ast,csv
OLD='7a8a027cf374054cae9fa812b711fa8047550762b68b4e5247ba3d8b37a0ebba';NEW='721c69f1a8a51c04b0c77a860229e76e850a09b6630004a078e4d1964433d5df';TAG='SECTION10_20261110'
def sha(t):return hashlib.sha256(t.encode()).hexdigest()
def write(p,t):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);fd,tmp=tempfile.mkstemp(dir=p.parent,suffix='.tmp')
 with os.fdopen(fd,'wb') as f:f.write(t.encode('utf-8'))
 os.replace(tmp,p)
p=Path('hh_preliminary_analysis.tex');old=p.read_text(encoding='utf-8');replacement=Path('hh_preliminary_analysis.section10.tex').read_text(encoding='utf-8')
assert sha(old) in (OLD,NEW),'Source changed; preserve it for comparison'
assert sha(replacement)==NEW,'Replacement hash differs'
r=Path('finish_cear_release.py');rt=r.read_text(encoding='utf-8');m=re.search(r"EXPECTED='([a-f0-9]+)'",rt);assert m and m[1] in (OLD,NEW)
h=Path('hh_tex_hygiene.py');ht=h.read_text(encoding='utf-8')
start=r'        if "\\textsc{Kernel.}" in l: on = True'
end=r'        if on and "\\lead{Finding.}" in l: on = False'
marker='# SECTION10 comment-preserving hygiene'
if marker not in ht:
 assert ht.count(start)==1 and ht.count(end)==1,'Hygiene source changed; no blind replacement'
 ht=ht.replace(start,'        '+marker+'\n        if l.lstrip().startswith("%"): continue\n'+start)
 ht=ht.replace(end,r'        if on and ("\\lead{Finding.}" in l or "\\lead{Implication.}" in l): on = False')
ast.parse(ht)
for name in ['READING_NOTES_v1.md','METHOD_NOTES_v1.md']:assert (Path('literature')/name).is_file()
for name in ['hh_reading_graph.py','hh_reading_radius.py']:assert Path(name).is_file()
text=Path('text_lit/repo/Stan_identification_section10.txt');excerpt=Path('stan_identification_reading.txt').read_text(encoding='utf-8')
if text.exists():assert text.read_text(encoding='utf-8')==excerpt,'Different existing reading excerpt'
else:write(text,excerpt)
logdir=Path('tex_staged');logdir.mkdir(exist_ok=True)
commands=[['hh_reading_graph.py',str(text),'--seed','prior;identifiability;posterior;inference','--tag',TAG,'--maxdf','1'],['hh_reading_radius.py',str(text),'--seed','prior;identifiability;posterior;inference','--tag',TAG,'--cover','1','--maxpar','12'],['four_site_cycle_audit.py']]
for i,cmd in enumerate(commands):
 log=logdir/(TAG+'_run_'+str(i)+'.txt')
 with log.open('w',encoding='utf-8') as f:code=subprocess.run([sys.executable,'-B',*cmd],stdout=f,stderr=subprocess.STDOUT).returncode
 if code:raise SystemExit('STOP: '+cmd[0]+'; inspect '+str(log))
notes=json.loads(Path('section10_notes.json').read_text(encoding='utf-8'))
write(p,replacement);write(h,ht)
for name,key in [('READING_NOTES_v1.md','reading'),('METHOD_NOTES_v1.md','method')]:
 f=Path('literature')/name;t=f.read_text(encoding='utf-8')
 if '## '+TAG not in t:write(f,t+notes[key]+'\nActual repository graph/radius CLI runs completed at installation; output logs: tex_staged/'+TAG+'_run_*.txt.\n')
rt=rt[:m.start(1)]+NEW+rt[m.end(1):]
rt=rt.replace("run(sys.executable,'-B','hh_tex_hygiene.py','--dry')","run(sys.executable,'-B','hh_tex_hygiene.py')")
extra="    selected.update(['hh_tex_hygiene.py','apply_section10_revision.py','section10_notes.json','section10_conclusion.tex','section10_checks.json','four_site_cycle_audit.py','four_site_cycle_sensitivity.csv','four_site_cycle_checks.json','identification_functional_check.json','text_lit/repo/Stan_identification_section10.txt','inventory/SECTION10_20261110.csv'])\n    selected.update(p.as_posix() for p in Path('text_lit/graph').glob('*SECTION10_20261110*'))\n    selected.update(p.as_posix() for p in Path('tex_staged').glob('SECTION10_20261110_run_*.txt'))\n"
anchor='    selected=sorted(selected);';assert rt.count(anchor)==1
if extra not in rt:rt=rt.replace(anchor,extra+anchor)
ast.parse(rt);write(r,rt)
files=[text,Path('four_site_cycle_audit.py'),Path('four_site_cycle_sensitivity.csv'),Path('four_site_cycle_checks.json'),Path('section10_conclusion.tex')]+list(Path('text_lit/graph').glob('*'+TAG+'*'))
inv=Path('inventory')/(TAG+'.csv');inv.parent.mkdir(exist_ok=True)
with inv.open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['root','path','bytes','sha256','scope'])
 for x in files:w.writerow(['repo',x.as_posix(),x.stat().st_size,hashlib.sha256(x.read_bytes()).hexdigest(),'conclusion synthesis / deterministic sensitivity / reading'])
print('UPDATED root TeX, principal notes, hygiene scope, inventory, and release expected hash.',flush=True)
print('Run finish_cear_release.py; no PDF has been rebuilt or pushed by this installer.',flush=True)
