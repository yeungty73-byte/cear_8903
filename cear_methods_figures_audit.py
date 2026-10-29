"""Static CEAR source/history/figure audit. Does not execute repository modules or access the network."""
from pathlib import Path
import argparse,ast,csv,hashlib,json,re,subprocess
CODE={'.py','.r','.rmd','.ipynb'}
DENY=re.compile(r'(?i)(cs6999|cs_6999|isye6420|credentials|creds|secrets|tokens|\.env(?:/|$))')
EXT=re.compile(r'(?i)\.(?:csv|tsv|jsonl?|npz|npy|nc|parquet|gpkg|geojson|pdf|png|tex)$')
PATTERNS={
 'normal_critical_multiplier':r'\b1\.96\b',
 'least_squares_or_curve_fit':r'lstsq\(|curve_fit\(|OLS\(',
 'sandwich_covariance':r'CR1|Driscoll|cov_cluster|se_daycluster|se_DK',
 'bayesian_weight_candidate':r'dirichlet\(|exponential\(',
 'prior_candidate':r'log_prior|logprior|prior|halfcauchy',
 'sampling_candidate':r'pm\.sample|pymc|omega_update|Metropolis|FFBS|ffbs',
 'point_prediction_loss':r'RMSE|mean_squared_error|sqrt\(np\.mean',
 'global_preprocessing_candidate':r'groupby.*transform\(.mean.|Z - Z.mean\(\)',
 'hardcoded_interpretation_candidate':r'four weeks|S11|supported|FREIGHT.LINKED',
 'network_call_candidate':r'urlretrieve|requests\.|features_from_place|add_basemap',
 'silent_style_fallback':r'except ImportError',
 'score_or_diagnostic_candidate':r'coverage|rhat|ess|CRPS|crps|logpdf|elpd|PIT',
}

def git(root,*args):return subprocess.check_output(['git','-C',str(root),*args])
def candidate(p):return not DENY.search(p) and (Path(p).suffix.lower() in CODE or '.py.bak' in p or p.lower().endswith('.py.pre_countnight_v021.bak'))
def digest(b):return hashlib.sha256(b).hexdigest()
def text_bytes(p):
 if p.is_symlink():raise ValueError('Symlink not followed:'+str(p))
 if getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Online-only input not hydrated:'+str(p))
 return p.read_bytes()
def write_rows(path,rows,columns):
 with path.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=columns,extrasaction='ignore');w.writeheader();w.writerows(rows)

def inspect(p,txt):
 evidence=[];edges=[];modules=[]
 for i,line in enumerate(txt.splitlines(),1):
  for flag,pat in PATTERNS.items():
   if re.search(pat,line):evidence.append(dict(path=p,line=i,flag=flag,meaning='REVIEW_CLUE_NOT_METHOD_CLASSIFICATION'))
 if not (p.endswith('.py') or '.py.' in p):return evidence,edges,modules,'NON_PYTHON_MANUAL_REVIEW'
 import warnings
 caught=[]
 try:
  with warnings.catch_warnings(record=True) as caught:
   warnings.simplefilter('always',SyntaxWarning)
   tree=ast.parse(txt,filename=p)
 except SyntaxError as e:
  evidence.extend(dict(path=p,line=w.lineno,flag='python_syntax_warning',meaning=str(w.message)) for w in caught)
  evidence.append(dict(path=p,line=e.lineno,flag='python_syntax_error',meaning=e.msg))
  return evidence,edges,modules,'PARSE_ERROR:'+str(e.lineno)
 evidence.extend(dict(path=p,line=w.lineno,flag='python_syntax_warning',meaning=str(w.message)) for w in caught)
 parents={child:node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
 def owner(n):
  while n in parents:
   n=parents[n]
   if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):return n.name
  return '<module>'
 for node in ast.walk(tree):
  if isinstance(node,ast.Import):modules.extend(a.name for a in node.names)
  if isinstance(node,ast.ImportFrom) and node.module:modules.append(node.module)
  if not isinstance(node,ast.Call):continue
  fun=ast.unparse(node.func);leaf=fun.split('.')[-1]
  reading=leaf.startswith('read_') or leaf in {'load','loadtxt','genfromtxt','open','PdfReader'}
  writing=leaf.startswith('to_') or leaf in {'savefig','save','savez','savez_compressed','savetxt','write_text','write_bytes','save_checked'}
  if not(reading or writing):continue
  if writing:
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
  role='read_or_write_ambiguous' if reading and writing or leaf=='open' else 'input_candidate' if reading else 'output_candidate'
  found=False
  for arg in node.args:
   if isinstance(arg,ast.Constant) and isinstance(arg.value,str) and EXT.search(arg.value):
    edges.append(dict(path=p,function=owner(node),line=node.lineno,role=role,artifact=arg.value,certainty='literal_argument'));found=True
   elif leaf in {'save','save_checked'} and isinstance(arg,ast.Constant) and isinstance(arg.value,str) and arg.value.startswith('fig_'):
    edges.append(dict(path=p,function=owner(node),line=node.lineno,role=role,artifact=arg.value+'.pdf',certainty='figure_stem_convention'));found=True
   else:
    for lit in ast.walk(arg):
     if isinstance(lit,ast.Constant) and isinstance(lit.value,str) and EXT.search(lit.value):
      edges.append(dict(path=p,function=owner(node),line=node.lineno,role=role,artifact=lit.value,certainty='symbolic_fragment_requires_resolution'));found=True
  if not found:edges.append(dict(path=p,function=owner(node),line=node.lineno,role=role,artifact='',certainty='dynamic_path_unresolved'))
 return evidence,edges,modules,'PARSED'

def brace(s,start):
 if start>=len(s) or s[start]!='{':raise ValueError('Expected opening brace')
 depth=1;i=start+1
 while i<len(s):
  if s[i]=='\\':i+=2;continue
  if s[i]=='{':depth+=1
  if s[i]=='}':
   depth-=1
   if depth==0:return s[start+1:i],i+1
  i+=1
 raise ValueError('Unclosed brace')
def tex_floats(path,txt):
 from hh_tex_orphan_audit import scan_floats
 return scan_floats(path,txt)[0]

def main(a):
 root=Path(a.root).resolve();dest=Path(a.out).resolve();dest.mkdir(parents=True,exist_ok=True)
 head=git(root,'rev-parse','HEAD').decode().strip();tracked=[x.decode('utf-8') for x in git(root,'ls-files','-z').split(b'\0') if x];code=sorted(p for p in tracked if candidate(p));inv=[];flags=[];edges=[];imports=[]
 for p in code:
  f=root/p
  if not f.exists():inv.append(dict(path=p,status='TRACKED_BUT_MISSING'));continue
  try:raw=text_bytes(f);txt=raw.decode('utf-8-sig')
  except (UnicodeError,ValueError) as e:inv.append(dict(path=p,status=type(e).__name__));continue
  ev,ed,im,status=inspect(p,txt);inv.append(dict(path=p,sha256=digest(raw),bytes=len(raw),status=status));flags.extend(ev);edges.extend(ed);imports.extend(dict(path=p,module=x) for x in sorted(set(im)))
 untracked=[p.decode() for p in git(root,'ls-files','--others','--exclude-standard','-z').split(b'\0') if p and candidate(p.decode())]
 history=[];hist_paths=set();hist_flags=[]
 if a.history:
  for line in git(root,'rev-list','--objects','--all').decode('utf-8').splitlines():
   sha,sep,p=line.partition(' ')
   if sep and candidate(p):history.append(dict(blob=sha,path=p,scope='reachable_git_object_path_not_proof_of_execution'));hist_paths.add(p)
  changed=git(root,'log','--all','--format=','--name-only','-z').decode('utf-8').split('\0')
  hist_paths.update(p.strip('\n') for p in changed if candidate(p.strip('\n')))
  if a.history_contents:
   proc=subprocess.Popen(['git','-C',str(root),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
   try:
    for row in history:
     proc.stdin.write((row['blob']+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().decode().split()
     if len(header)!=3 or header[1]!='blob':raise ValueError('Unexpected git object')
     size=int(header[2]);raw=proc.stdout.read(size);proc.stdout.read(1)
     if len(raw)!=size:raise ValueError('Short git object')
     row['bytes']=size;row['sha256']=digest(raw)
     try:txt=raw.decode('utf-8-sig')
     except UnicodeError:row['scan_status']='NON_UTF8';continue
     ev,_,_,status=inspect(row['path'],txt);row['scan_status']=status
     hist_flags.extend(dict(blob=row['blob'],**x) for x in ev)
   finally:proc.stdin.close();proc.stdout.close();proc.wait()
 floats=[]
 for p in tracked:
  if p.endswith('.tex') and not DENY.search(p):
   try:floats.extend(tex_floats(p,text_bytes(root/p).decode('utf-8-sig')))
   except (ValueError,UnicodeError,FileNotFoundError):floats.append(dict(tex=p,status='TEX_PARSE_OR_STAGING_FAILURE'))
 write_rows(dest/'current_code.csv',inv,['path','sha256','bytes','status']);write_rows(dest/'method_review_clues.csv',flags,['path','line','flag','meaning']);write_rows(dest/'artifact_edges.csv',edges,['path','function','line','role','artifact','certainty']);write_rows(dest/'imports.csv',imports,['path','module']);write_rows(dest/'floats.csv',floats,['tex','line','kind','labels','graphics','caption_present','judgment_present','return_link_present','status'])
 write_rows(dest/'historical_code_objects.csv',history,['blob','path','scope','bytes','sha256','scan_status']);write_rows(dest/'historical_method_clues.csv',hist_flags,['blob','path','line','flag','meaning'])
 write_rows(dest/'historical_paths.csv',[dict(path=p,present_now=p in tracked) for p in sorted(hist_paths)],['path','present_now'])
 producers={}
 for e in edges:
  if e['role']=='output_candidate' and e['artifact'].endswith('.pdf') and e['certainty']!='symbolic_fragment_requires_resolution':producers.setdefault(Path(e['artifact']).name,set()).add(e['path']+'::'+e['function'])
 collisions=[dict(artifact=k,producer_candidates=';'.join(sorted(v)),status='OWNERSHIP_REVIEW_REQUIRED') for k,v in producers.items() if len(v)>1]
 write_rows(dest/'figure_writer_collisions.csv',collisions,['artifact','producer_candidates','status'])
 warnings_rows=[dict(scope='current',**x) for x in flags if x['flag'].startswith('python_syntax_')]+[dict(scope='historical',**x) for x in hist_flags if x['flag'].startswith('python_syntax_')]
 write_rows(dest/'syntax_diagnostics.csv',warnings_rows,['scope','path','blob','line','flag','meaning'])
 shallow=git(root,'rev-parse','--is-shallow-repository').decode().strip()=='true'
 receipt=dict(head=head,tracked_code_candidates=len(code),untracked_code_candidates=untracked,current_scanned=len([r for r in inv if r.get('sha256')]),historical_objects=len(history),history_content_scan=bool(a.history_contents),shallow_repository=shallow,history_scope='locally reachable refs only;no claim about never-committed files or unavailable remotes',all_methods_semantically_audited=False,all_figures_updated=False,network_access=False,repository_modules_executed=True,structural_parser_only=True,analytical_modules_executed=False,source_changed=False)
 (dest/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8');print(json.dumps(receipt,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--out',default='met/method_figure_audit');p.add_argument('--history',action='store_true');p.add_argument('--history-contents',action='store_true');a=p.parse_args()
 if a.history_contents:a.history=True
 main(a)
