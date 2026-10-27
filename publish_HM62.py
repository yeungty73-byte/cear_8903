"""Publish only the reviewed HM60 PDF and matching source; no refit or compile."""
from pathlib import Path
import hashlib,json,os,shutil,tempfile
BASE=Path('met/hm62_release')
DEST=Path(r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR")
PDF='df65efb1eb2f603ec86fa7d45cdb470e3e94d5fcb276df60716ba1041e05f776'
TEX='78a2db20b5ac17aaf3e07a0162bc70ef06f5233e1763a815b91b2848aebe713d'
OLDPDF='e080cbea6d080d84d65072b6d27f6074780b29f6039d5dfd505c3b283ff0400d'
OLDTEX='e432380391c6af86bb07be007bab837d9fc872fb1d04f846d8c2a3cfd6902844'
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(b,istext):return sha(b.decode('utf-8').replace('\r\n','\n').encode() if istext else b)
def prepare(root,dest,spec):
 plan=[]
 for src,name,new,old,istext in spec:
  a=root/src;b=dest/name
  if not a.is_file() or not b.is_file():raise ValueError('Expected existing source and target: '+str(b))
  if any(getattr(p.stat(),'st_file_attributes',0)&0x441000 for p in [a,b]):raise ValueError('Online-only file; no hydration authorized')
  data=a.read_bytes();prior=b.read_bytes()
  if digest(data,istext)!=new:raise ValueError('Source changed: '+str(a))
  if digest(prior,istext) not in [old,new]:raise ValueError('Destination changed independently: '+str(b))
  plan.append((b,data,prior))
 return plan
def publish(plan,backup):
 backup.mkdir(parents=True,exist_ok=True);changed=[]
 for p,data,prior in plan:
  if data!=prior:(backup/(sha(prior)+'_'+p.name)).write_bytes(prior)
 try:
  for p,data,prior in plan:
   if data==prior:continue
   fd,tmp=tempfile.mkstemp(prefix='.hm62_',suffix='.tmp',dir=p.parent)
   try:
    with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
    os.replace(tmp,p);changed.append((p,prior))
   finally:
    if Path(tmp).exists():Path(tmp).unlink()
  for p,data,_ in plan:
   if sha(p.read_bytes())!=sha(data):raise ValueError('Destination verification failed')
 except Exception:
  for p,prior in reversed(changed):p.write_bytes(prior)
  raise
 return len(changed)
def main():
 if not Path('.git').is_dir() or not DEST.is_dir():raise ValueError('Run in canonical repository with existing Dropbox destination')
 review=json.loads((BASE/'review.json').read_text(encoding='utf-8'))
 if review['pdf_sha256']!=PDF or review['source_sha256']!=TEX or review['verdict']!='READY_FOR_PRELIMINARY_MILESTONE_AT_STATED_SCOPE':raise ValueError('Review record mismatch')
 spec=[('hh_preliminary_analysis.pdf','cear_8903_prelim.pdf',PDF,OLDPDF,False),('hh_preliminary_analysis.tex','hh_preliminary_analysis.tex',TEX,OLDTEX,True)]
 plan=prepare(Path('.'),DEST,spec)
 note='\n## HM62 reviewed preliminary-report milestone\n\nHM60 PDF hash'+PDF+';source hash'+TEX+'. All68 pages rendered;no text-empty pages,no detected outside-media text rectangles,no outer-edge ink.1517 named links resolved;all16 table rows match source;section8.4.7 is on page58,tables63-64 on59. Scope:rendering and programmatic geometry plus focused text and numeric review;not an exhaustive human typographic or scientific certification. Keep the unused-footnote microtype warning documented. Replace preceding table with an explicit Table63 reference at next source revision. Native reading graph on rendered pages58-59:27 nodes,88 PMI edges,radius1.671;one of22 paragraphs covers four phrases,so full focused pages were inspected beyond the selected paragraph. No new model or external literature claim. Local publication is byte-verified;cloud synchronization is checked separately.\n'
 notes=[]
 for name in ['READING_NOTES_v1.md','METHOD_NOTES_v1.md']:
  p=Path('literature')/name;s=p.read_text(encoding='utf-8')
  if '## HM62 ' in s:
   if note.strip() not in s:raise ValueError('Note identifier collision')
  else:notes.append((p,note))
 changed=publish(plan,Path('.git/hm62_backup'))
 for p,n in notes:
  with p.open('a',encoding='utf-8') as f:f.write(n)
 result=dict(status='LOCAL_BYTES_VERIFIED_CLOUD_CHECK_SEPARATE',changed=changed,files=[dict(destination=str(p),bytes=len(data),sha256=sha(data)) for p,data,_ in plan],review_scope=review['review_scope'],refit=False,compiled=False)
 (BASE/'publication.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
