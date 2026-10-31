"""REDO_R02: canonical hh_reading CLIs followed by full-data metric analytics."""
from pathlib import Path
import argparse,hashlib,json,os,re,subprocess,sys
import numpy as np,pandas as pd
try:
 from pypdf import PdfReader
except ImportError:
 PdfReader=None
from scipy.spatial.distance import pdist,squareform
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import minimum_spanning_tree,maximum_bipartite_matching
TAG='REDO_R02'
BLOBS={'hh_reading_graph.py':'3abbb86e5686f40af465ea46779cd5137f4479bd','hh_reading_radius.py':'d790e30c1a22968a7d16c5792cfdd4dc1df0ba00'}
SPECS=[('persistencestabilityforgeometriccomplexes','chazal2014_full','correspondence;distortion;bottleneck'),('bayesianframeworkforpersistenthomology','maroulas2020_full','intensity;independent;likelihood')]
STRIP=['scrd','scrn','scrh','bbbw','prime','sigma','lambda','alpha','upsilon','cdot']
FEATURES=['bg','logwind','rh','temperature','X_sensor','XL_sensor']
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def staged(p):
 p=Path(p)
 if not p.is_file() or p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged: '+str(p))
 return p

def run_reading(pdfs,out):
 out=Path(out);(out/'reading/terms').mkdir(parents=True,exist_ok=True);(out/'private_text').mkdir(exist_ok=True)
 checks={};commands=[];sources=[];env=dict(os.environ,PYTHONHASHSEED='0')
 for tool,expected in BLOBS.items():
  p=staged(tool);b=p.read_bytes().replace(b'\r\n',b'\n');blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
  if blob!=expected:raise ValueError('Canonical CLI changed: '+tool)
  checks[tool]=dict(git_blob=blob,raw_sha256=sha(p))
  r=subprocess.run([sys.executable,tool,'--selftest'],capture_output=True,text=True,env=env)
  (out/(tool+'.selftest.log')).write_text(r.stdout+r.stderr,encoding='utf-8')
  if r.returncode:raise RuntimeError('Canonical selftest failed')
 pd.DataFrame({'phrase':STRIP,'reason':['PDF math-control-token candidates; formulas retained']*len(STRIP)}).to_csv(out/'reading/terms/strip_v1.csv',index=False)
 for pdf,(_,slug,seeds) in zip(pdfs,SPECS):
  pdf=staged(pdf)
  if PdfReader is not None:
   pages=[p.extract_text() or '' for p in PdfReader(pdf).pages];engine='pypdf'
  else:
   import fitz
   with fitz.open(pdf) as document:pages=[p.get_text('text') for p in document]
   engine='PyMuPDF'
  raw='\n'.join(f'=== p.{i+1} ===\n'+t for i,t in enumerate(pages))
  text='\n'.join(l for l in raw.splitlines() if not l.lstrip().startswith('Downloaded '))+'\n'
  tp=out/'private_text'/(slug+'.txt');tp.write_text(text,encoding='utf-8')
  sources.append(dict(pdf=str(pdf),pdf_sha256=sha(pdf),pages=len(pages),extractor=engine,text_sha256=sha(tp),text=str(tp)))
  for stage in ['graph','radius']:
   cmd=[sys.executable,'hh_reading_'+stage+'.py',str(tp),'--root',str(out/'reading'),'--tag',TAG,'--seed',seeds]
   cmd+=['--klocal','40','--twin','1.01','--maxdf','.85','--top-edges','100000'] if stage=='graph' else ['--cover','1','--maxpar','12']
   r=subprocess.run(cmd,capture_output=True,text=True,env=env)
   lp=out/'reading'/(slug+'_'+stage+'.log');lp.write_text(r.stdout+r.stderr,encoding='utf-8')
   commands.append(dict(argv=cmd,returncode=r.returncode,log=str(lp)))
   if r.returncode:raise RuntimeError('Reading pipeline failed: '+str(lp))
  nodes=pd.read_csv(out/'reading/graph'/(slug+'__'+TAG+'_nodes_v4.csv'))
  if not set(seeds.split(';')).issubset(set(nodes.phrase)):raise ValueError('Requested seed absent after graph construction')
 receipt=dict(status='CANONICAL_READING_EXECUTED',scripts=checks,sources=sources,commands=commands,twin_merging='explicitly disabled by threshold1.01',footer_removal='download-notice lines only',canonical_code_modified=False)
 (out/'reading_receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8');return receipt

def bottleneck(A,B):
 A=np.asarray(A,float).reshape(-1,2);B=np.asarray(B,float).reshape(-1,2);n,m=len(A),len(B)
 if not n and not m:return 0.
 C=np.full((n+m,n+m),np.inf)
 if n and m:C[:n,:m]=abs(A[:,None]-B[None,:]).max(2)
 for i in range(n):C[i,m+i]=(A[i,1]-A[i,0])/2
 for j in range(m):C[n+j,j]=(B[j,1]-B[j,0])/2
 C[n:,m:]=0;v=np.unique(C[np.isfinite(C)]);lo,hi=0,len(v)-1
 while lo<hi:
  mid=(lo+hi)//2
  if (maximum_bipartite_matching(csr_matrix((C<=v[mid]).astype(np.int8)),perm_type='column')>=0).all():hi=mid
  else:lo=mid+1
 return float(v[lo])

def selftest():
 assert bottleneck([],[])==0 and bottleneck([[0,2]],[])==1
 assert bottleneck([[0,10]],[[1,11]])==1
 assert bottleneck([[0,2],[0,3]],[[0,3],[0,2]])==0
 return dict(empty=True,diagonal=True,translation=True,permutation=True)

def analyze(paths,out,expected=None):
 rows=[];margins=[];bars=[];hashes={}
 for p in paths:
  p=staged(p);hashes[str(p)]=sha(p)
  if expected is not None and expected.get(p.name)!=hashes[str(p)]:raise ValueError('Input changed since T08')
  d=pd.read_csv(p);d['day']=pd.to_datetime(d.day,errors='raise');d=d.sort_values('day').reset_index(drop=True)
  if d.day.isna().any() or d.day.duplicated().any():raise ValueError('Invalid dates')
  X=d[FEATURES].to_numpy(float);C=d[['bg','logwind','rh','temperature','X_centroid','XL_centroid']].to_numpy(float)
  if not np.isfinite(X).all() or not np.isfinite(C).all():raise ValueError('Nonfinite predictors')
  mu=np.median(X,0);scale=np.quantile(X,.75,axis=0)-np.quantile(X,.25,axis=0)
  if (scale<=0).any():raise ValueError('Constant predictor')
  ds=squareform(pdist((X-mu)/scale));dc=squareform(pdist((C-mu)/scale));dg={}
  for name,D in [('sensor',ds),('centroid',dc)]:
   if D[np.triu_indices(len(d),1)].min()<=1e-8:raise ValueError('MST near-zero-distance handling requires explicit contraction')
   values=np.sort(minimum_spanning_tree(D).data)
   if len(values)!=len(d)-1:raise ValueError('MST edge count')
   dg[name]=np.column_stack([np.zeros(len(values)),values])
   bars.extend(dict(source=p.name,geometry=name,birth=0.,death=float(v)) for v in values)
  db=bottleneck(dg['sensor'],dg['centroid']);delta=float(abs(ds-dc).max())
  if db>delta+1e-10:raise AssertionError('Identity-correspondence stability bound failed')
  days=(d.day-pd.Timestamp('1970-01-01')).dt.days.to_numpy();ok=abs(days[:,None]-days[None,:])>=28;np.fill_diagonal(ok,False)
  if (ok.sum(1)<13).any():raise ValueError('Too few eligible neighbors')
  ns=np.argsort(np.where(ok,ds,np.inf),axis=1,kind='stable');nc=np.argsort(np.where(ok,dc,np.inf),axis=1,kind='stable')
  gap=ds[np.arange(len(d)),ns[:,12]]-ds[np.arange(len(d)),ns[:,11]];eps=np.where(ok,abs(ds-dc),0).max(1);cert=gap>2*eps+1e-12
  changed=np.array([set(a[:12])!=set(b[:12]) for a,b in zip(ns,nc)])
  if (cert&changed).any():raise AssertionError('Neighbor stability certificate failed')
  rows.append(dict(source=p.name,n=len(d),H0_bottleneck_full_data=db,identity_correspondence_distortion=delta,sensor_max_H0_death=float(dg['sensor'][:,1].max()),centroid_max_H0_death=float(dg['centroid'][:,1].max()),changed_outgoing_neighbor_sets=int(changed.sum()),certified_stable_outgoing_sets=int(cert.sum()),k=12,gap_days=28))
  margins.extend(dict(source=p.name,day=str(d.day.iloc[i].date()),k_neighbor_gap=float(gap[i]),eligible_row_metric_perturbation=float(eps[i]),stable_certificate=bool(cert[i]),neighbors_changed=bool(changed[i])) for i in range(len(d)))
 for p,h in hashes.items():
  if sha(p)!=h:raise ValueError('Input changed during computation')
 out=Path(out)
 for n,data in [('full_metric_comparison',rows),('neighbor_margin',margins),('full_H0_intervals',bars)]:pd.DataFrame(data).to_csv(out/(n+'.csv'),index=False)
 print(pd.DataFrame(rows).to_string(index=False));return hashes

def main(a):
 if not Path('.git').exists():raise ValueError('Run from repository root')
 out=Path('met/redo_R02');out.mkdir(parents=True,exist_ok=True);(out/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}')
 pdfs=[]
 for key,_,_ in SPECS:
  candidates=[p for p in Path('literature').iterdir() if p.suffix.lower()=='.pdf' and key in re.sub('[^a-z]','',p.name.lower())]
  if len(candidates)!=1:raise ValueError('PDF identity ambiguous or missing: '+key+' '+repr([str(p) for p in candidates]))
  pdfs.append(staged(candidates[0]))
 pd.DataFrame([dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p)) for p in pdfs]).to_csv(out/'source_inventory.csv',index=False)
 reading=run_reading(pdfs,out)
 previous=json.loads(staged('met/topology_V1038T08/execution.json').read_text())
 if previous.get('status')!='SUPPORT_AND_PARTITION_AUDIT_EXECUTED':raise ValueError('T08 not complete')
 expected={k.replace('\\','/').split('/')[-1]:v for k,v in previous['inputs'].items() if k.endswith('_daily.csv')}
 inputs=analyze([Path('met/hm80_refits')/n for n in sorted(expected)],out,expected)
 note='\n## REDO_R02 — canonical seeded graph and radius execution\n\nBoth repository CLIs were blob-verified and executed in order on two full PDF extractions. Both built-in selftests passed. No substitute graph implementation was used. Candidate-strip rules remove PDF control-token noise;source formulas remain. Twin merging is explicitly disabled to avoid the known seed-loss branch. PDF and script hashes,arguments and return codes are in the reading receipt. The prior T09R01 review note did not meet the requested fresh-pipeline requirement;this entry supersedes that procedural claim without deleting its history.\n'
 for _,slug,seeds in SPECS:
  selected=out/'reading/graph'/(slug+'__'+TAG+'_radius_v1.md');note+='\n### '+slug+'\nSeeds: '+seeds+'\nSelected output SHA256: '+sha(selected)+'\n\n'+selected.read_text(encoding='utf-8')
 note+='\nMethod consequence: the selected Chazal distortion definition motivates an identity-correspondence bound on full data. The selected Maroulas model requires explicit prior/likelihood and independence assumptions;alternative configurations are not independent data. No posterior fit is claimed. Full-text extraction is not exhaustive human reading.\n'
 method='\n## REDO_R02 — full-data H0 and neighbor-margin calculation\n\nSame daily vertices and fixed sensor-median/IQR scaling. Compute exact finite H0 via all-row MST;the common single infinite component is omitted. Compute bottleneck distance with diagonal matching and compare with delta=max absolute difference of paired distance matrices,the distortion of the identity correspondence. The theorem gives d_B<=delta. This bound is finite-data deterministic,not a posterior or population-topology claim.\n\nFor12outgoing nearest neighbors with28calendar-day exclusion,epsilon_i is the maximum eligible distance perturbation;the gap between the13th and12th sensor distances exceeding2epsilon_i certifies unchanged outgoing neighbors. Failure is inconclusive;incoming edges and component membership are different objects. All certified rows are checked against actual neighbor changes. No raw inputs,T09script,TeX or models are changed. No full H1 or causal inference.\n'
 plans=[]
 for kind,add in [('READING',note),('METHOD',method)]:
  p=staged(Path('literature')/(kind+'_NOTES_v1.md'));old=p.read_bytes();raw=add.encode()
  if TAG.encode() in old:
   if raw.replace(b'\r\n',b'\n') not in old.replace(b'\r\n',b'\n'):raise ValueError('Note collision')
  else:plans.append((p,old,raw))
 for p,old,raw in plans:
  if p.read_bytes()!=old:raise ValueError('Concurrent notes change')
 for p,old,raw in plans:
  with p.open('ab') as f:f.write(raw)
 rec=dict(status='CANONICAL_READING_AND_NATIVE_ANALYTICS_EXECUTED',inputs=inputs,reading_receipt_sha256=sha(out/'reading_receipt.json'),code_sha256=sha(__file__),tests=selftest(),reading_CLI=True,notes_appended=True,posterior=False,causal=False,T09_modified=False)
 (out/'execution.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
 pd.DataFrame([dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p)) for p in out.rglob('*') if p.is_file() and p.name!='artifact_inventory.csv']).to_csv(out/'artifact_inventory.csv',index=False)
 print(json.dumps(rec,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');a=p.parse_args()
 print(selftest()) if a.selftest else main(a)
