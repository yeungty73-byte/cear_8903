"""Structural figure/table audit. No analytical modules are imported or executed."""
from pathlib import Path
import argparse,csv,re

def strip_comments(text):
 out=[]
 for line in text.splitlines(keepends=True):
  cut=None
  for i,ch in enumerate(line):
   if ch!='%':continue
   j=i-1
   while j>=0 and line[j]=='\\':j-=1
   if (i-1-j)%2==0:cut=i;break
  out.append(line if cut is None else line[:cut]+''.join('\n' if c=='\n' else ' ' for c in line[cut:]))
 return ''.join(out)

def balanced(text,start,left='{',right='}'):
 if start>=len(text) or text[start]!=left:raise ValueError('Expected delimiter')
 depth=1;i=start+1
 while i<len(text):
  if text[i]=='\\':i+=2;continue
  if text[i]==left:depth+=1
  elif text[i]==right:
   depth-=1
   if not depth:return text[start+1:i],i+1
  i+=1
 raise ValueError('Unclosed '+left)

def commands(text,name):
 for m in re.finditer(r'\\'+re.escape(name)+r'(?![A-Za-z@])\*?',text):
  pos=m.end()
  while pos<len(text) and text[pos].isspace():pos+=1
  options=[]
  while pos<len(text) and text[pos]=='[':
   arg,pos=balanced(text,pos,'[',']');options.append(arg)
   while pos<len(text) and text[pos].isspace():pos+=1
  if pos<len(text) and text[pos]=='{':
   arg,end=balanced(text,pos);yield dict(start=m.start(),end=end,arg=arg,options=options)

def float_blocks(text):
 stack=[];blocks=[]
 for m in re.finditer(r'\\(begin|end)\{(figure\*?|table\*?)\}',text):
  if m[1]=='begin':stack.append((m[2],m.start(),m.end()))
  else:
   if not stack or stack[-1][0]!=m[2]:raise ValueError('Mismatched float environment')
   kind,start,body_start=stack.pop();blocks.append(dict(kind=kind,start=start,end=m.end(),body=text[body_start:m.start()]))
 if stack:raise ValueError('Unclosed float environment')
 return sorted(blocks,key=lambda x:x['start'])

def scan_floats(path,text):
 t=strip_comments(text);blocks=float_blocks(t);labels=set(re.findall(r'\\label\{([^}]+)\}',t));references=[]
 for name in ['ref','autoref','cref','Cref','figref','tabref','eqref','secref','nameref']:
  for q in commands(t,name):
   for lab in q['arg'].split(','):references.append((lab.strip(),q['start']))
 for m in re.finditer(r'\\hyperref\[([^\]]+)\]',t):references.append((m[1],m.start()))
 def in_float(pos):return any(b['start']<=pos<b['end'] for b in blocks)
 rows=[]
 for b in blocks:
  body=b['body'];labs=re.findall(r'\\label\{([^}]+)\}',body);caps=list(commands(body,'caption'));caption=caps[0]['arg'] if caps else '';graphics=[];origins=[]
  for q in commands(body,'includegraphics'):
   arg=q['arg'];det=re.fullmatch(r'\\detokenize\{(.*)\}',arg,re.S);arg=det[1] if det else arg
   graphics.append(arg);origins.append('includegraphics_literal' if '\\' not in arg and '#' not in arg else 'includegraphics_dynamic')
  for q in commands(body,'figfile'):
   graphics.append(q['arg']+'.pdf');origins.append('figfile_project_wrapper_expected_suffix_pdf')
  external=[(lab,pos) for lab,pos in references if lab in labs and not b['start']<=pos<b['end']]
  nbody=sum(not in_float(pos) for lab,pos in external)
  macro=bool(re.search(r'\\judg(?:e)?ment(?![A-Za-z])',caption));prose=bool(re.search(r'\bjudg(?:e)?ment\b',caption,re.I));back=bool(re.search(r'\\(?:figback|tabback|hyperref|hyperlink)(?![A-Za-z])',caption));problems=[]
  if not labs:problems.append('NO_LABEL')
  if not caps:problems.append('NO_CAPTION')
  if not nbody:problems.append('NO_BODY_REFERENCE_DETECTED')
  if not back:problems.append('NO_RETURN_LINK_DETECTED')
  if b['kind'].startswith('figure') and not graphics:problems.append('NO_GRAPHIC_REFERENCE_DETECTED')
  rows.append(dict(tex=str(path),line=t.count('\n',0,b['start'])+1,kind=b['kind'],labels=';'.join(labs),graphics=';'.join(graphics),graphics_resolution=';'.join(origins),caption_present=bool(caps),judgment_present=macro,judgment_prose_present=prose,return_link_present=back,n_body_refs=nbody,n_external_refs=len(external),status=';'.join(problems) if problems else 'STRUCTURE_DETECTED_NOT_SCIENTIFIC_APPROVAL',caption_prefix=caption[:180]))
 dangling=sorted({lab for lab,pos in references if lab.startswith(('fig:','tab:')) and lab not in labels})
 return rows,dangling

def main():
 p=argparse.ArgumentParser();p.add_argument('tex',nargs='?',default='hh_preliminary_analysis.tex');p.add_argument('--out',default='met/tex_orphan_audit_v1.csv');a=p.parse_args();source=Path(a.tex)
 if getattr(source.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Source not staged')
 rows,dangling=scan_floats(str(source),source.read_text(encoding='utf-8-sig'))
 fields=['tex','line','kind','labels','graphics','graphics_resolution','caption_present','judgment_present','judgment_prose_present','return_link_present','n_body_refs','n_external_refs','status','caption_prefix']
 for lab in dangling:rows.append(dict(tex=a.tex,labels=lab,kind='reference',status='DANGLING_REFERENCE'))
 out=Path(a.out);out.parent.mkdir(parents=True,exist_ok=True)
 with out.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
 figures=[r for r in rows if r['kind'].startswith('figure')]
 print('Floats',len(rows)-len(dangling),'figures',len(figures),'unresolved graphics',sum(not r['graphics'] for r in figures),'dangling references',len(dangling))
 print('Static project wrapper:figfile{stem}->stem.pdf;does not simulate TeX conditionals or certify rendering.')
if __name__=='__main__':main()
