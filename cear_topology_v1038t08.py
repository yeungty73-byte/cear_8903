"""T08: support, membership and scaling checks on existing T07 analyses."""
from pathlib import Path
import argparse,json,hashlib,itertools,re
import numpy as np,pandas as pd
from scipy.spatial.distance import pdist,squareform
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
TAG='V1038T08'
COMMON=['y','bg','logwind','rh','temperature']
FEATURES=['bg','logwind','rh','temperature','X_sensor','XL_sensor']
REPS=['weather_only','sensor','centroid']
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def local(p):
 p=Path(p)
 if not p.is_file() or p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged: '+str(p))
 return p

def compare_partition(a,b):
 if a.index.has_duplicates or b.index.has_duplicates:raise ValueError('Duplicate vertex keys')
 common=a.index.intersection(b.index);union=a.index.union(b.index);x=a.loc[common].to_numpy();y=b.loc[common].to_numpy()
 upper=np.triu_indices(len(common),1);dif=((x[:,None]==x[None,:])!=(y[:,None]==y[None,:]))[upper]
 return dict(a_high_rows=len(a),b_high_rows=len(b),shared_high_rows=len(common),high_date_jaccard=len(common)/len(union) if len(union) else np.nan,a_components=a.nunique(),b_components=b.nunique(),disagreement_pairs=int(dif.sum()),pairs_compared=len(dif),disagreement_fraction=float(dif.mean()) if len(dif) else np.nan)

def compare_support(a,b):
 common=a.index.intersection(b.index);r=dict(a_days=len(a),b_days=len(b),common_days=len(common),same_dates=a.index.equals(b.index))
 same=bool(len(common))
 for c in COMMON:
  x=a.loc[common,c].to_numpy(float);y=b.loc[common,c].to_numpy(float)
  if not np.isfinite(x).all() or not np.isfinite(y).all():raise ValueError('Nonfinite shared quantities')
  equal=np.isclose(x,y,rtol=1e-10,atol=1e-12);r[c+'_different_days']=int((~equal).sum());r[c+'_max_abs_difference']=float(abs(x-y).max()) if len(x) else np.nan;same &= bool(equal.all())
 r['same_daily_rows_and_values']=bool(r['same_dates'] and same)
 r['hourly_mask_identity_verified']=False
 return r

def high_members(d,rep,reference=None):
 reference=d if reference is None else reference
 X=reference[FEATURES].to_numpy(float);mu=np.median(X,0);scale=np.quantile(X,.75,axis=0)-np.quantile(X,.25,axis=0)
 if (scale<=0).any():raise ValueError('Constant predictor')
 cols=FEATURES if rep!='centroid' else ['bg','logwind','rh','temperature','X_centroid','XL_centroid']
 Z=(d[cols].to_numpy(float)-mu)/scale
 if rep=='weather_only':Z=Z[:,:4]
 D=squareform(pdist(Z));days=(d.index-pd.Timestamp('1970-01-01')).days.to_numpy();allowed=abs(days[:,None]-days[None,:])>=28;np.fill_diagonal(allowed,False)
 if (allowed.sum(1)<12).any():raise ValueError('Too few eligible neighbors')
 ix=np.argsort(np.where(allowed,D,np.inf),axis=1,kind='stable')[:,:12];A=np.zeros(D.shape,bool);A[np.arange(len(D))[:,None],ix]=True;A|=A.T
 selected=np.flatnonzero(d.y.to_numpy(float)>=np.quantile(d.y.to_numpy(float),.9));_,labels=connected_components(csr_matrix(A[np.ix_(selected,selected)]),directed=False)
 return pd.Series(labels,index=d.index[selected],name='component')

def tests():
 a=pd.Series([0,0,1,1],index=['a','b','c','d']);b=pd.Series([0,1,0,1],index=a.index)
 r=compare_partition(a,b);assert r['a_components']==r['b_components']==2 and r['disagreement_pairs']==4
 assert compare_partition(a,a+20)['disagreement_pairs']==0
 assert np.isnan(compare_partition(a.iloc[:1],b.iloc[1:2])['disagreement_fraction'])
 d=pd.DataFrame({c:[1.,2.] for c in COMMON},index=pd.to_datetime(['2025-01-01','2025-01-03']));e=d.copy();e.loc[e.index[1],'y']=3
 assert not compare_support(d,e)['same_daily_rows_and_values']
 assert compare_support(d,d)['same_daily_rows_and_values']
 return dict(label_invariance=True,equal_counts_different_members=True,empty_overlap=True,unequal_response=True)

def run(paths,out,member_table=None,expected=None,paired_table=None):
 out=Path(out);out.mkdir(parents=True,exist_ok=True);(out/'execution.json').write_text('{"status":"STARTED_NOT_COMPLETED"}')
 tables={};meta={};hashes={};members={}
 for p in paths:
  p=local(p);hashes[str(p)]=sha(p)
  if expected is not None and expected.get(p.name)!=hashes[str(p)]:raise ValueError('Input differs from T07: '+str(p))
  m=re.fullmatch(r'(\d+)_(hh|og|wv)_(no2|pm25)_F([89])_daily.csv',p.name)
  if not m:raise ValueError('Unrecognized source identity')
  d=pd.read_csv(p);d['day']=pd.to_datetime(d.day,errors='raise');d=d.set_index('day').sort_index()
  if d.index.isna().any() or d.index.has_duplicates or not np.isfinite(d[COMMON+['X_sensor','XL_sensor','X_centroid','XL_centroid']].to_numpy(float)).all():raise ValueError('Invalid daily table')
  tables[p.name]=d;meta[p.name]=m.groups()
 if member_table is not None:
  p=local(member_table);hashes[str(p)]=sha(p);M=pd.read_csv(p);M['day']=pd.to_datetime(M.day,errors='raise')
  if M.component.isna().any() or M.day.isna().any() or set(M.representation)!=set(REPS):raise ValueError('Invalid T07 component labels')
  if set(M.source)!=set(tables) or M.duplicated(['source','representation','day']).any() or not M.k.eq(12).all() or not M.embargo_days.eq(28).all():raise ValueError('Unexpected T07 membership scope')
  for (name,rep),g in M.groupby(['source','representation']):members[name,rep]=g.set_index('day').component.sort_index()
 else:
  for name,d in tables.items():
   for rep in REPS:members[name,rep]=high_members(d,rep)
 for name,d in tables.items():
  high=d.index[d.y>=np.quantile(d.y.to_numpy(float),.9)]
  for rep in REPS:
   if (name,rep) not in members or not members[name,rep].index.equals(high):raise ValueError('T07 high-date identity mismatch')
   fresh=high_members(d,rep)
   if compare_partition(fresh,members[name,rep])['disagreement_pairs']!=0:raise ValueError('T07 membership did not reproduce')
 comparisons=[];supports=[];scales=[]
 for name in tables:
  for a,b in itertools.combinations(REPS,2):comparisons.append(dict(kind='representation',a_source=name,b_source=name,a_rep=a,b_rep=b,**compare_partition(members[name,a],members[name,b])))
 for a,b in itertools.combinations(sorted(tables),2):
  x,y=meta[a],meta[b];kind=None
  if x[:3]==y[:3] and x[3]!=y[3]:kind='heavy_definition'
  if x[1:]==y[1:] and x[0]!=y[0]:kind='road'
  if kind is None:continue
  support=compare_support(tables[a],tables[b]);supports.append(dict(kind=kind,a_source=a,b_source=b,**support))
  for rep in REPS:comparisons.append(dict(kind=kind,a_source=a,b_source=b,a_rep=rep,b_rep=rep,**support,**compare_partition(members[a,rep],members[b,rep])))
  if kind=='heavy_definition':
   if not support['same_daily_rows_and_values']:scales.append(dict(a_source=a,b_source=b,status='NOT_RUN_UNMATCHED_DAILY_VALUES'));continue
   for reference in [a,b]:
    for rep in ['sensor','centroid']:
     pa=high_members(tables[a],rep,tables[reference]);pb=high_members(tables[b],rep,tables[reference])
     scales.append(dict(a_source=a,b_source=b,reference_source=reference,representation=rep,status='DESCRIPTIVE_MATCHED_DAILY_VALUES',**compare_partition(pa,pb)))
 for name,rows in [('partition_comparisons',comparisons),('support_comparisons',supports),('common_scale_class_comparisons',scales)]:pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False)
 if paired_table is not None:
  p=local(paired_table);hashes[str(p)]=sha(p);q=pd.read_csv(p)
  if set(q.source)!=set(tables) or set(q.k)!={6,12,24} or set(q.embargo_days)!={0,28} or set(q.direction)!={'low','high'} or set(q['quantile'])!={.1,.25,.5,.75,.9,.95}:raise ValueError('Unexpected sensitivity domains')
  if q.duplicated(['source','k','embargo_days','direction','quantile']).any():raise ValueError('Duplicated sensitivity settings')
  g=q.groupby(['source','direction','quantile']).centroid_minus_sensor_components
  v=g.agg(settings='size',min_difference='min',max_difference='max',zero_settings=lambda x:int(x.eq(0).sum()),positive_settings=lambda x:int(x.gt(0).sum()),negative_settings=lambda x:int(x.lt(0).sum())).reset_index()
  if len(v)!=len(tables)*12 or not v.settings.eq(6).all():raise ValueError('Incomplete k/embargo grid')
  v.to_csv(out/'existing_sensitivity_grid.csv',index=False)
 for p,h in hashes.items():
  if sha(p)!=h:raise ValueError('Input changed')
 rec=dict(status='SUPPORT_AND_PARTITION_AUDIT_EXECUTED',inputs=hashes,code_sha256=sha(__file__),tests=tests(),posterior=False,causal=False,new_filtration=False,hourly_mask_identity_verified=False,scope='existing T07 partitions; whole-table comparability gate; no outcome-equality row filtering')
 (out/'execution.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
 print(pd.DataFrame(supports).to_string(index=False));print(pd.DataFrame(scales).to_string(index=False));return rec


def finish():
 import subprocess,sys
 out=Path('met/topology_V1038T08');rec=json.loads(local(out/'execution.json').read_text())
 if rec.get('status')!='SUPPORT_AND_PARTITION_AUDIT_EXECUTED':raise ValueError('T08 incomplete')
 for p,h in rec['inputs'].items():
  if sha(local(p))!=h:raise ValueError('Input changed after computation')
 notes=json.loads(local('literature/T08_notes.json').read_text(encoding='utf-8'));plans=[]
 for kind in ['READING','METHOD']:
  p=local(Path('literature')/(kind+'_NOTES_v1.md'));old=p.read_bytes();add=notes[kind].encode('utf-8')
  if TAG.encode() in old:
   if add.replace(b'\r\n',b'\n') not in old.replace(b'\r\n',b'\n'):raise ValueError('Note collision')
  else:plans.append((p,old,add))
 for tool in ['graph','radius']:
  cmd=[sys.executable,str(local('hh_reading_'+tool+'.py')),'literature/T08_sources.txt','--root',str(out),'--tag',TAG,'--seed','comparison;components;distance']
  cmd+=['--klocal','20','--twin','1.01','--maxdf','1','--top-edges','100000'] if tool=='graph' else ['--cover','1','--maxpar','12']
  with (out/('reading_'+tool+'.log')).open('w',encoding='utf-8') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 for p,old,add in plans:
  if p.read_bytes()!=old:raise ValueError('Concurrent note change')
 for p,old,add in plans:
  with p.open('ab') as f:f.write(add)
 rec.update(reading_CLI=True,notes_appended=True)
 (out/'execution.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
 pd.DataFrame([dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p)) for p in out.rglob('*') if p.is_file() and p.name!='artifact_inventory.csv']).to_csv(out/'artifact_inventory.csv',index=False)
 print(json.dumps(rec,indent=2))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');p.add_argument('--finish',action='store_true');a=p.parse_args()
 if a.selftest:print(tests())
 elif a.finish:finish()
 else:
  rec=json.loads(local('met/topology_V1038T07/execution.json').read_text())
  if rec.get('status')!='RESPONSE_LEVELSET_EDA_EXECUTED':raise ValueError('T07 incomplete')
  expected={k.replace('\\','/').split('/')[-1]:v for k,v in rec['inputs'].items()}
  run([Path('met/hm80_refits')/n for n in sorted(expected)],'met/topology_V1038T08','met/topology_V1038T07/high_response_members.csv',expected,'met/topology_V1038T07/paired_levelsets.csv')
