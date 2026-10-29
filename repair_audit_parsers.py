"""Repair existing structural auditors;do not run analytical or export code."""
from pathlib import Path
import argparse,ast,csv,difflib,hashlib,json,subprocess,sys
PINS={'hh_export.py':'6048cab4c8d57bad8e57ac652ae4031852e4f4aa6ebd8eb79bc55f5d240efaf1','hh_tex_orphan_audit.py':'785df4f8331e72cbf5e4a0c3d7f9509888311d4960d4b335a5d9c464342e45b6'}
PARSER='"""Structural figure/table audit. No analytical modules are imported or executed."""\nfrom pathlib import Path\nimport argparse,csv,re\n\ndef strip_comments(text):\n out=[]\n for line in text.splitlines(keepends=True):\n  cut=None\n  for i,ch in enumerate(line):\n   if ch!=\'%\':continue\n   j=i-1\n   while j>=0 and line[j]==\'\\\\\':j-=1\n   if (i-1-j)%2==0:cut=i;break\n  out.append(line if cut is None else line[:cut]+\'\'.join(\'\\n\' if c==\'\\n\' else \' \' for c in line[cut:]))\n return \'\'.join(out)\n\ndef balanced(text,start,left=\'{\',right=\'}\'):\n if start>=len(text) or text[start]!=left:raise ValueError(\'Expected delimiter\')\n depth=1;i=start+1\n while i<len(text):\n  if text[i]==\'\\\\\':i+=2;continue\n  if text[i]==left:depth+=1\n  elif text[i]==right:\n   depth-=1\n   if not depth:return text[start+1:i],i+1\n  i+=1\n raise ValueError(\'Unclosed \'+left)\n\ndef commands(text,name):\n for m in re.finditer(r\'\\\\\'+re.escape(name)+r\'(?![A-Za-z@])\\*?\',text):\n  pos=m.end()\n  while pos<len(text) and text[pos].isspace():pos+=1\n  options=[]\n  while pos<len(text) and text[pos]==\'[\':\n   arg,pos=balanced(text,pos,\'[\',\']\');options.append(arg)\n   while pos<len(text) and text[pos].isspace():pos+=1\n  if pos<len(text) and text[pos]==\'{\':\n   arg,end=balanced(text,pos);yield dict(start=m.start(),end=end,arg=arg,options=options)\n\ndef float_blocks(text):\n stack=[];blocks=[]\n for m in re.finditer(r\'\\\\(begin|end)\\{(figure\\*?|table\\*?)\\}\',text):\n  if m[1]==\'begin\':stack.append((m[2],m.start(),m.end()))\n  else:\n   if not stack or stack[-1][0]!=m[2]:raise ValueError(\'Mismatched float environment\')\n   kind,start,body_start=stack.pop();blocks.append(dict(kind=kind,start=start,end=m.end(),body=text[body_start:m.start()]))\n if stack:raise ValueError(\'Unclosed float environment\')\n return sorted(blocks,key=lambda x:x[\'start\'])\n\ndef scan_floats(path,text):\n t=strip_comments(text);blocks=float_blocks(t);labels=set(re.findall(r\'\\\\label\\{([^}]+)\\}\',t));references=[]\n for name in [\'ref\',\'autoref\',\'cref\',\'Cref\',\'figref\',\'tabref\',\'eqref\',\'secref\',\'nameref\']:\n  for q in commands(t,name):\n   for lab in q[\'arg\'].split(\',\'):references.append((lab.strip(),q[\'start\']))\n for m in re.finditer(r\'\\\\hyperref\\[([^\\]]+)\\]\',t):references.append((m[1],m.start()))\n def in_float(pos):return any(b[\'start\']<=pos<b[\'end\'] for b in blocks)\n rows=[]\n for b in blocks:\n  body=b[\'body\'];labs=re.findall(r\'\\\\label\\{([^}]+)\\}\',body);caps=list(commands(body,\'caption\'));caption=caps[0][\'arg\'] if caps else \'\';graphics=[];origins=[]\n  for q in commands(body,\'includegraphics\'):\n   arg=q[\'arg\'];det=re.fullmatch(r\'\\\\detokenize\\{(.*)\\}\',arg,re.S);arg=det[1] if det else arg\n   graphics.append(arg);origins.append(\'includegraphics_literal\' if \'\\\\\' not in arg and \'#\' not in arg else \'includegraphics_dynamic\')\n  for q in commands(body,\'figfile\'):\n   graphics.append(q[\'arg\']+\'.pdf\');origins.append(\'figfile_project_wrapper_expected_suffix_pdf\')\n  external=[(lab,pos) for lab,pos in references if lab in labs and not b[\'start\']<=pos<b[\'end\']]\n  nbody=sum(not in_float(pos) for lab,pos in external)\n  macro=bool(re.search(r\'\\\\judg(?:e)?ment(?![A-Za-z])\',caption));prose=bool(re.search(r\'\\bjudg(?:e)?ment\\b\',caption,re.I));back=bool(re.search(r\'\\\\(?:figback|tabback|hyperref|hyperlink)(?![A-Za-z])\',caption));problems=[]\n  if not labs:problems.append(\'NO_LABEL\')\n  if not caps:problems.append(\'NO_CAPTION\')\n  if not nbody:problems.append(\'NO_BODY_REFERENCE_DETECTED\')\n  if not back:problems.append(\'NO_RETURN_LINK_DETECTED\')\n  if b[\'kind\'].startswith(\'figure\') and not graphics:problems.append(\'NO_GRAPHIC_REFERENCE_DETECTED\')\n  rows.append(dict(tex=str(path),line=t.count(\'\\n\',0,b[\'start\'])+1,kind=b[\'kind\'],labels=\';\'.join(labs),graphics=\';\'.join(graphics),graphics_resolution=\';\'.join(origins),caption_present=bool(caps),judgment_present=macro,judgment_prose_present=prose,return_link_present=back,n_body_refs=nbody,n_external_refs=len(external),status=\';\'.join(problems) if problems else \'STRUCTURE_DETECTED_NOT_SCIENTIFIC_APPROVAL\',caption_prefix=caption[:180]))\n dangling=sorted({lab for lab,pos in references if lab.startswith((\'fig:\',\'tab:\')) and lab not in labels})\n return rows,dangling\n\ndef main():\n p=argparse.ArgumentParser();p.add_argument(\'tex\',nargs=\'?\',default=\'hh_preliminary_analysis.tex\');p.add_argument(\'--out\',default=\'met/tex_orphan_audit_v1.csv\');a=p.parse_args();source=Path(a.tex)\n if getattr(source.stat(),\'st_file_attributes\',0)&0x441000:raise ValueError(\'Source not staged\')\n rows,dangling=scan_floats(str(source),source.read_text(encoding=\'utf-8-sig\'))\n fields=[\'tex\',\'line\',\'kind\',\'labels\',\'graphics\',\'graphics_resolution\',\'caption_present\',\'judgment_present\',\'judgment_prose_present\',\'return_link_present\',\'n_body_refs\',\'n_external_refs\',\'status\',\'caption_prefix\']\n for lab in dangling:rows.append(dict(tex=a.tex,labels=lab,kind=\'reference\',status=\'DANGLING_REFERENCE\'))\n out=Path(a.out);out.parent.mkdir(parents=True,exist_ok=True)\n with out.open(\'w\',encoding=\'utf-8\',newline=\'\') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)\n figures=[r for r in rows if r[\'kind\'].startswith(\'figure\')]\n print(\'Floats\',len(rows)-len(dangling),\'figures\',len(figures),\'unresolved graphics\',sum(not r[\'graphics\'] for r in figures),\'dangling references\',len(dangling))\n print(\'Static project wrapper:figfile{stem}->stem.pdf;does not simulate TeX conditionals or certify rendering.\')\nif __name__==\'__main__\':main()\n'

def once(t,a,b):
 if t.count(a)!=1:raise ValueError('Source anchor changed:'+a[:80])
 return t.replace(a,b,1)
def replace_function(t,name,new):
 nodes=[n for n in ast.parse(t).body if isinstance(n,ast.FunctionDef) and n.name==name]
 if len(nodes)!=1:raise ValueError('Expected one '+name)
 n=nodes[0];lines=t.splitlines(keepends=True);return ''.join(lines[:n.lineno-1])+new.rstrip()+'\n'+''.join(lines[n.end_lineno:])
def fix_scanner(t):
 old=" try:tree=ast.parse(txt)\n except SyntaxError as e:return evidence,edges,modules,'PARSE_ERROR:'+str(e.lineno)"
 new=""" import warnings
 caught=[]
 try:
  with warnings.catch_warnings(record=True) as caught:
   warnings.simplefilter('always',SyntaxWarning)
   tree=ast.parse(txt,filename=p)
 except SyntaxError as e:
  evidence.extend(dict(path=p,line=w.lineno,flag='python_syntax_warning',meaning=str(w.message)) for w in caught)
  evidence.append(dict(path=p,line=e.lineno,flag='python_syntax_error',meaning=e.msg))
  return evidence,edges,modules,'PARSE_ERROR:'+str(e.lineno)
 evidence.extend(dict(path=p,line=w.lineno,flag='python_syntax_warning',meaning=str(w.message)) for w in caught)"""
 t=once(t,old,new)
 insertion="""  if writing:
   for argument in node.args:
    if not isinstance(argument,ast.Name):continue
    scope=node
    while scope in parents and not isinstance(scope,(ast.FunctionDef,ast.AsyncFunctionDef)):scope=parents[scope]
    if not isinstance(scope,(ast.FunctionDef,ast.AsyncFunctionDef)):continue
    aa=scope.args;positional=aa.posonlyargs+aa.args
    pairs=list(zip(positional[-len(aa.defaults):],aa.defaults)) if aa.defaults else []
    pairs+=list(zip(aa.kwonlyargs,aa.kw_defaults))
    for parameter,value in pairs:
     if parameter.arg==argument.id and isinstance(value,ast.Constant) and isinstance(value.value,str) and value.value.endswith(('.pdf','.png')):
      edges.append(dict(path=p,function=owner(node),line=node.lineno,role='output_candidate',artifact=value.value,certainty='function_default_candidate_may_be_overridden'))
"""
 t=once(t,'  if not(reading or writing):continue\n','  if not(reading or writing):continue\n'+insertion)
 t=replace_function(t,'tex_floats',"def tex_floats(path,txt):\n from hh_tex_orphan_audit import scan_floats\n return scan_floats(path,txt)[0]\n")
 anchor=" shallow=git(root,'rev-parse','--is-shallow-repository').decode().strip()=='true'"
 addition=" warnings_rows=[dict(scope='current',**x) for x in flags if x['flag'].startswith('python_syntax_')]+[dict(scope='historical',**x) for x in hist_flags if x['flag'].startswith('python_syntax_')]\n write_rows(dest/'syntax_diagnostics.csv',warnings_rows,['scope','path','blob','line','flag','meaning'])\n"
 t=once(t,anchor,addition+anchor)
 t=once(t,'repository_modules_executed=False','repository_modules_executed=True,structural_parser_only=True,analytical_modules_executed=False')
 compile(t,'cear_methods_figures_audit.py','exec');return t

def main(a):
 if not Path('.git').exists():raise ValueError('Run from canonical CEAR checkout')
 names=list(PINS)+['cear_methods_figures_audit.py'];raw={}
 for name in names:
  p=Path(name)
  if p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Source not locally staged:'+name)
  raw[name]=p.read_bytes()
 for name,pin in PINS.items():
  if hashlib.sha256(raw[name]).hexdigest()!=pin:raise ValueError('Source changed since supplied audit:'+name)
 old={p:b.decode('utf-8-sig').replace('\r\n','\n') for p,b in raw.items()};new=dict(old)
 if not old['hh_export.py'].startswith('"""'):raise ValueError('Unexpected exporter docstring')
 new['hh_export.py']='r'+old['hh_export.py']
 new['hh_tex_orphan_audit.py']=PARSER
 new['cear_methods_figures_audit.py']=fix_scanner(old['cear_methods_figures_audit.py'])
 for name,t in new.items():compile(t,name,'exec')
 dest=Path('met/method_figure_audit');dest.mkdir(parents=True,exist_ok=True)
 diff=''.join(''.join(difflib.unified_diff(old[n].splitlines(True),new[n].splitlines(True),fromfile='a/'+n,tofile='b/'+n)) for n in names)
 (dest/'parser_repair.diff').write_text(diff,encoding='utf-8')
 if a.apply:
  backup=Path('.git/method_figure_backups');backup.mkdir(exist_ok=True)
  for name,b in raw.items():
   if Path(name).read_bytes()!=b:raise ValueError('Concurrent edit:'+name)
  written=[]
  try:
   for name,b in raw.items():
    p=backup/(hashlib.sha256(b).hexdigest()+'_'+name)
    if not p.exists():p.write_bytes(b)
    Path(name).write_bytes(new[name].encode());written.append(name)
  except BaseException:
   for name in written:Path(name).write_bytes(raw[name])
   raise
 receipt=dict(status='PARSER_REPAIR_APPLIED' if a.apply else 'PREVIEW_ONLY',changed_files=names,models_refitted=False,figures_rendered=False,manuscript_changed=False,export_executed=False,published=False,historical_rescan=False)
 (dest/'parser_repair_execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if a.apply:
  subprocess.run([sys.executable,'hh_tex_orphan_audit.py','hh_preliminary_analysis.tex','--out',str(dest/'current_float_links_repaired.csv')],check=True)
 print(json.dumps(receipt,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--apply',action='store_true');main(p.parse_args())
