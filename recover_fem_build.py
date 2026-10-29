"""Recover the known FEM caption-macro failure without refitting saved posteriors."""
from pathlib import Path
import argparse,ast,hashlib,itertools,json,re,shutil,sys,uuid,zipfile
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parent
ARCHIVE_SHA='95ff8c2c4bf35995cf3666382f135c33e93506ceeaf4fc251fbb7d6c54a535bd'

def sha(b):return hashlib.sha256(b).hexdigest()
def normal(b):return b.decode('utf-8-sig').replace('\r\n','\n')
def local(p):
 p=Path(p)
 if p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Input is not locally staged:'+str(p))
 return p.read_bytes()
def excerpt(s):
 lines=s.splitlines();hits=[i for i,x in enumerate(lines) if x.startswith('!') or re.search(r'\.tex:\d+:|Undefined control sequence|Fatal error|Emergency stop',x)]
 i=hits[0] if hits else max(0,len(lines)-20)
 return '\n'.join(lines[max(0,i-4):i+15]+['--- final compiler lines ---']+lines[-8:])

def verified_cache(dest,expected_draws):
 dest=Path(dest)
 if dest.resolve()!=(ROOT/'met/fem_reconcile_v2').resolve():raise ValueError('Unexpected cache directory')
 receipt=json.loads(local(dest/'execution.json'))
 if receipt.get('status')!='PAIRED_BAYESIAN_FUNCTIONALS_COMPUTED' or receipt.get('draws')!=expected_draws:raise ValueError('No matching completed calculation to reuse')
 expected={(ROOT/p).resolve() for p in ['hh_hourly_v2.csv','met/aqs_hourly/h_88101_2025.csv','met/aqs_hourly/h_88101_2026.csv']}
 actual={Path(x['path']).resolve() for x in receipt['inputs']}
 if actual!=expected:raise ValueError('Unexpected recorded input set')
 for item in receipt['inputs']:
  if sha(local(item['path']))!=item['sha256']:raise ValueError('Recorded input changed:'+item['path'])
 r=pd.read_csv(dest/'paired_bayes_v2.csv');keys=['receptor','basis','comparison','min_hours','block_days']
 cells=set(itertools.product(['og','hh','wv'],['pm25','pm25loc'],['post26_minus_ctrl25','post26_minus_pre26'],[1,18],[4,7]))
 if len(r)!=48 or r.duplicated(keys).any() or set(r[keys].itertuples(index=False,name=None))!=cells:raise ValueError('Unexpected cached cell matrix')
 if not set(r.status)<= {'INSUFFICIENT_SUPPORT','CONDITIONAL_BB_POSTERIOR_UNCALIBRATED'}:raise ValueError('Unknown cached status')
 expected_keys=set();estimated=r[r.status!='INSUFFICIENT_SUPPORT']
 with np.load(dest/'paired_draws_v2.npz',allow_pickle=False) as archive:
  for row in estimated.to_dict('records'):
   key=f"{row['receptor']}_{row['basis']}_{row['comparison'].removeprefix('post26_minus_')}_min{row['min_hours']}_block{row['block_days']}";expected_keys.add(key)
   if key not in archive:raise ValueError('Missing cached draws:'+key)
   x=archive[key]
   if x.shape!=(expected_draws,3) or not np.isfinite(x).all():raise ValueError('Invalid draw shape/values:'+key)
   if not np.allclose(x[:,2],x[:,0]-x[:,1],rtol=1e-11,atol=1e-11):raise ValueError('Paired identity fails:'+key)
   for j,prefix in enumerate(['sensor','fem','difference']):
    lo,med,hi=np.quantile(x[:,j],[.025,.5,.975]);computed=[med,lo,hi,float((x[:,j]<0).mean()),float((x[:,j]==0).mean())]
    reported=[row[prefix+'_'+field] for field in ['median','lo95','hi95','Pr_lt0','Pr_eq0']]
    if not np.allclose(computed,reported,rtol=1e-9,atol=1e-10):raise ValueError('Summary/draw mismatch:'+key+'/'+prefix)
  if set(archive.files)!=expected_keys:raise ValueError('Unexpected additional draw arrays')
 if len(estimated)!=receipt.get('estimable_rows'):raise ValueError('Receipt count differs from cached estimates')
 files=['execution.json','paired_bayes_v2.csv','paired_draws_v2.npz','support_v2.csv','paired_daily_v2.csv']
 hashes={p:sha(local(dest/p)) for p in files}
 print('CACHE VERIFIED:',len(estimated),'estimated rows;posterior draws reused,no refit.',flush=True)
 return dict(receipt,calculation_reused=True,recovery_cache_sha256=hashes)

def replace_function(t,name,new):
 found=[n for n in ast.parse(t).body if isinstance(n,ast.FunctionDef) and n.name==name]
 if len(found)!=1:raise ValueError('Expected one function:'+name)
 n=found[0];lines=t.splitlines(keepends=True)
 return ''.join(lines[:n.lineno-1])+new.rstrip()+'\n'+''.join(lines[n.end_lineno:])

LOGGED=r"""def run_logged(cmd,log):
 cmd=list(cmd)
 if Path(str(cmd[0])).name.lower() in ['pdflatex','pdflatex.exe'] and '-file-line-error' not in cmd:cmd.insert(1,'-file-line-error')
 print('RUN',' '.join(map(str,cmd)),flush=True)
 with Path(log).open('w',encoding='utf-8') as f:result=subprocess.run(cmd,cwd=ROOT,stdout=f,stderr=subprocess.STDOUT)
 if result.returncode:
  from recover_fem_build import excerpt
  detail=excerpt(Path(log).read_text(encoding='utf-8',errors='replace'))
  (ROOT/'met/fem_reconcile_v2/last_command_error.txt').write_text(detail,encoding='utf-8')
  print('ACTUAL COMMAND ERROR:',str(log),'\n'+detail,flush=True)
 return result.returncode
"""
def fixes(app,cmd):
 oldfig=r'\figback{sec:s84}{Receptor measurement and calibration}'
 oldtab=r'\tabback{sec:s84}{Receptor measurement and calibration}'
 new=r'\tabback{sec:s84}{8.4 Receptor measurement and calibration}'
 if app.count(oldfig)!=1 or app.count(oldtab)!=1:raise ValueError('Unexpected original caption template')
 app=app.replace(oldfig,new,1).replace(oldtab,new,1)
 anchor=" receipt=engine.run(ROOT/'hh_hourly_v2.csv',[ROOT/'met/aqs_hourly/h_88101_2025.csv',ROOT/'met/aqs_hourly/h_88101_2026.csv'],dest,a.draws)"
 if app.count(anchor)!=1:raise ValueError('Unexpected original calculation call')
 app=app.replace(anchor," from recover_fem_build import verified_cache\n receipt=verified_cache(dest,a.draws)",1)
 app=replace_function(app,'run_logged',LOGGED)
 lines=cmd.splitlines(keepends=True);matches=[i for i,x in enumerate(lines) if x.startswith('set "SOURCES=')]
 if len(matches)!=1:raise ValueError('Unexpected CMD source list')
 i=matches[0];lines[i]=lines[i].rstrip('\r\n').removesuffix('"')+' recover_fem_build.py"\n';cmd=''.join(lines)
 compile(app,'apply_fem_reconcile.py','exec')
 return app,cmd

def macro_defined(t,name):
 return bool(re.search(r'\\(?:DeclareRobustCommand|newcommand|renewcommand|providecommand)\*?\s*\{?\\'+re.escape(name)+r'(?![A-Za-z@])',t))

def main():
 if not (ROOT/'.git').is_dir():raise ValueError('Place this file at the canonical repository root')
 dest=ROOT/'met/fem_reconcile_v2';comp=dest/'compile1.txt';log=ROOT/'met/fem_reconcile_build/hh_preliminary_analysis.log'
 logs=local(comp).decode('utf-8',errors='replace')
 if log.exists():logs+='\n'+local(log).decode('utf-8',errors='replace')
 detail=excerpt(logs);print(detail);(dest/'recovery_error_context.txt').write_text(detail,encoding='utf-8')
 archive=local(ROOT/'CEAR_FEM_reconcile_v2.zip')
 if sha(archive)!=ARCHIVE_SHA:raise ValueError('Unexpected package version;no source changes made')
 with zipfile.ZipFile(__import__('io').BytesIO(archive)) as z:
  app=normal(z.read('apply_fem_reconcile.py'));cmd=normal(z.read('run_fem_reconcile.cmd'));payload=z.read('fem_reconcile_payload.json')
 if normal(local(ROOT/'fem_reconcile_payload.json'))!=normal(payload):raise ValueError('Numerical/figure payload differs from tested package')
 newapp,newcmd=fixes(app,cmd)
 for name,old,new in [('apply_fem_reconcile.py',app,newapp),('run_fem_reconcile.cmd',cmd,newcmd)]:
  if normal(local(ROOT/name)) not in [old,new]:raise ValueError('Unexpected local edit:'+name)
 integration=json.loads(local(dest/'integration.json'))
 if integration.get('source_applied') and integration.get('compiled') and normal(local(ROOT/'apply_fem_reconcile.py'))==newapp:
  print('Recovery already integrated;the CMD can continue publication.');return
 if integration.get('status')!='INTEGRATION_ROLLED_BACK':raise ValueError('Expected rolled-back integration;inspect before continuing')
 if 'Undefined control sequence' not in logs or r'\figback' not in logs:
  raise ValueError('Compiler did not identify the known figback failure. Actual context is above;no repair or refit attempted.')
 tex=normal(local(ROOT/'hh_preliminary_analysis.tex'))
 if macro_defined(tex,'figback') or not macro_defined(tex,'tabback'):raise ValueError('Current manuscript macro definitions differ;no guessed repair')
 if sha(tex.encode())!='066c3b128f6298bbd45c7b1fabf96a485a52a2b7efae0408700485b6b410f93c':raise ValueError('Manuscript differs from rolled-back source')
 receipt=json.loads(local(dest/'execution.json'));cached=verified_cache(dest,receipt['draws'])
 backup=ROOT/'.git/fem_build_recovery'/uuid.uuid4().hex;backup.mkdir(parents=True)
 for name in ['apply_fem_reconcile.py','run_fem_reconcile.cmd']:(backup/name).write_bytes(local(ROOT/name))
 (backup/'compile1.txt').write_bytes(local(comp))
 if log.exists():(backup/'hh_preliminary_analysis.log').write_bytes(local(log))
 aux=ROOT/'met/fem_reconcile_build';saved=[]
 for suffix in ['aux','out','toc','lof','lot']:
  p=aux/('hh_preliminary_analysis.'+suffix)
  if p.exists():shutil.move(str(p),str(backup/p.name));saved.append(p.name)
 (ROOT/'apply_fem_reconcile.py').write_text(newapp,encoding='utf-8')
 (ROOT/'run_fem_reconcile.cmd').write_bytes(newcmd.replace('\n','\r\n').encode())
 report=dict(status='VERIFIED_FIGBACK_REPAIR_READY',error='undefined figback',replacement='existing tabback macro with section8.4 label',posterior_refit=False,cache_sha256=cached['recovery_cache_sha256'],backup=str(backup),quarantined_build_aux=saved,numerical_payload_changed=False)
 (dest/'build_recovery.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))
if __name__=='__main__':
 try:main()
 except Exception as e:print(type(e).__name__+': '+str(e));sys.exit(1)
