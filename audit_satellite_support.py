"""SAT_SUPPORT_V1: reconstruct the legacy TEMPO observation operator;do not mutate inputs."""
from pathlib import Path
import argparse,ast,hashlib,itertools,json
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parent

def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def staged(p):
 p=Path(p)
 if not p.is_file() or p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged:'+str(p))
 return p

def good_rows(d):
 flag=d.good.astype(str).str.strip().str.lower().map({'true':True,'false':False,'1':True,'0':False,'1.0':True,'0.0':False})
 if flag.isna().any():raise ValueError('Unknown satellite good flag')
 g=d.loc[flag].copy()
 for c in ['lat','lon','no2_trop']:g[c]=pd.to_numeric(g[c],errors='raise')
 if not np.isfinite(g[['lat','lon','no2_trop']]).all().all():raise ValueError('Accepted satellite rows contain nonfinite values')
 return g

def mapping(coords,sites):
 lat=np.sort(coords.lat.unique());lon=np.sort(coords.lon.unique());pairs=set(map(tuple,coords[['lat','lon']].to_numpy()));rows=[]
 for site,(la,lo) in sites.items():
  gl=float(lat[abs(lat-la).argmin()]);gn=float(lon[abs(lon-lo).argmin()]);r=((coords.lat-la)*110.57)**2+((coords.lon-lo)*111.32*np.cos(np.deg2rad(la)))**2;nearest=coords.loc[r.idxmin()]
  rows.append(dict(site=site,sensor_lat=la,sensor_lon=lo,selected_lat=gl,selected_lon=gn,selected_pair_observed=(gl,gn) in pairs,nearest_observed_lat=nearest.lat,nearest_observed_lon=nearest.lon,selected_offset_km=float(np.hypot((gl-la)*110.57,(gn-lo)*111.32*np.cos(np.deg2rad(la))))))
 return pd.DataFrame(rows)

def summarise(selected,mp,h):
 selected=selected.copy();selected['time']=pd.to_datetime(selected.time_utc,utc=True,format='mixed',errors='raise');selected['hour']=selected.time.dt.floor('h')
 if selected.time.isna().any():raise ValueError('Invalid accepted timestamp')
 rows=[];pairrows=[];comparisons=[];series={}
 for m in mp.itertuples():
  g=selected[(selected.lat==m.selected_lat)&(selected.lon==m.selected_lon)].copy()
  if g.empty:rows.append(dict(site=m.site,status='SELECTED_CELL_ABSENT'));continue
  g['file']=g['file'].fillna('').astype(str) if 'file' in g else '';granule_present=g.file.ne('').any()
  keys=['time','lat','lon']+(['file'] if granule_present else [])
  duplicate=int(g.duplicated(keys).sum());conflicts=int(g.groupby(keys,dropna=False).no2_trop.nunique().gt(1).sum())
  hourly=g.groupby('hour').no2_trop.mean();series[m.site]=hourly
  counts=g.groupby('hour').agg(rows=('no2_trop','size'),timestamps=('time','nunique'),granules=('file','nunique'))
  rows.append(dict(site=m.site,status='OBSERVED',accepted_rows=len(g),hours=len(hourly),unique_timestamps=g.time.nunique(),granule_ids_present=bool(granule_present),duplicate_keys=duplicate,conflicting_keys=conflicts,multirow_hours=int((counts.rows>1).sum()),first=str(hourly.index.min()),last=str(hourly.index.max()),max_observation_gap_hours=float(hourly.index.to_series().diff().dt.total_seconds().max()/3600)))
  target='no2_'+m.site
  if target not in h:raise ValueError('Panel column absent:'+target)
  target_values=pd.to_numeric(h[target],errors='raise');actual=hourly.reindex(h.index);common=actual.notna()&target_values.notna();diff=actual[common]-target_values[common]
  comparisons.append(dict(site=m.site,common_hours=int(common.sum()),reconstructed_only=int((actual.notna()&target_values.isna()).sum()),panel_only=int((actual.isna()&target_values.notna()).sum()),unequal_common=int((~np.isclose(actual[common],target_values[common],rtol=1e-10,atol=0)).sum()),max_abs_difference=float(abs(diff).max()) if len(diff) else None))
 for a,b in itertools.combinations(series,2):
  x,y=series[a],series[b];common=x.index.intersection(y.index);aa=mp.set_index('site').loc[a];bb=mp.set_index('site').loc[b]
  pairrows.append(dict(site_a=a,site_b=b,shared_selected_cell=bool(aa.selected_lat==bb.selected_lat and aa.selected_lon==bb.selected_lon),common_hours=len(common),union_hours=len(x.index.union(y.index)),same_value_hours=int((x.loc[common]==y.loc[common]).sum()),scope='same values do not prove same retrieval;granule IDs are retained in selected_rows.csv'))
 return pd.DataFrame(rows),pd.DataFrame(pairrows),pd.DataFrame(comparisons),selected

def selftest():
 c=pd.DataFrame({'lat':[0.,1.],'lon':[1.,0.]});m=mapping(c,{'x':(.1,.1)})
 assert not m.selected_pair_observed.iloc[0]
 d=pd.DataFrame({'time_utc':['2025-01-01T00:05Z','2025-01-01T00:45Z','2025-01-01T02:05Z'],'lat':0.,'lon':1.,'no2_trop':[2.,4.,8.],'good':['True','True','False'],'file':['a','b','c']})
 g=good_rows(d);mp=mapping(g,{'x':(0.,1.)});h=pd.DataFrame({'no2_x':[3.,np.nan, np.nan]},index=pd.date_range('2025-01-01',periods=3,freq='h',tz='UTC'));r,p,v,s=summarise(g,mp,h)
 assert r.multirow_hours.iloc[0]==1 and v.unequal_common.iloc[0]==0 and len(s)==2
 return dict(status='PASSED',tests=['separate-axis nearest can select an absent coordinate pair','good flag interpreted explicitly','legacy hourly averaging reconstructed','missing hours not filled'],empirical_raw_pixel_audit_completed=False)

def main(a):
 out=ROOT/'met/satellite_support_v1';out.mkdir(parents=True,exist_ok=True)
 if a.selftest:print(json.dumps(selftest(),indent=2));return
 candidates=[ROOT/'sat_tempo/pixels.csv.gz',ROOT.parent/'sat_tempo/pixels.csv.gz']
 if a.pixels:candidates=[Path(a.pixels)]
 candidates=[p.resolve() for p in candidates if p.is_file()]
 if len(set(candidates))!=1:raise ValueError('Expected one local TEMPO table;use --pixels with its exact path if absent or ambiguous')
 pixels=staged(candidates[0]);panel=staged(ROOT/'hh_hourly_v2.csv');src=staged(ROOT/'hh_hourly_join.py');hashes={str(p):sha(p) for p in [pixels,panel,src]}
 sites=None
 for n in ast.parse(src.read_text(encoding='utf-8-sig')).body:
  if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='SITE' for t in n.targets):sites=ast.literal_eval(n.value)
 if not sites:raise ValueError('SITE dictionary not found')
 required=['time_utc','lat','lon','no2_trop','good'];header=pd.read_csv(pixels,nrows=0).columns
 if not set(required)<=set(header):raise ValueError('Satellite table schema differs')
 cols=required+(['file'] if 'file' in header else []);coords=set();seen=0
 for chunk in pd.read_csv(pixels,usecols=cols,chunksize=200000):
  g=good_rows(chunk);coords.update(map(tuple,g[['lat','lon']].drop_duplicates().to_numpy()));seen+=len(chunk)
 mp=mapping(pd.DataFrame(sorted(coords),columns=['lat','lon']),sites);targets=set(zip(mp.selected_lat,mp.selected_lon));keep=[]
 for chunk in pd.read_csv(pixels,usecols=cols,chunksize=200000):
  g=good_rows(chunk);mask=np.zeros(len(g),bool)
  for la,lo in targets:mask|=(g.lat.to_numpy()==la)&(g.lon.to_numpy()==lo)
  if mask.any():keep.append(g.loc[mask])
 if not keep:raise ValueError('No selected satellite observations')
 h=pd.read_csv(panel);h.index=pd.DatetimeIndex(pd.to_datetime(h.hour_utc,utc=True,errors='raise'))
 if h.index.isna().any() or h.index.duplicated().any():raise ValueError('Invalid panel keys')
 r,p,v,selected=summarise(pd.concat(keep,ignore_index=True),mp,h)
 for name,df in [('site_cell_mapping',mp),('support',r),('pair_overlap',p),('panel_reproduction',v),('selected_rows',selected)]:df.to_csv(out/(name+'.csv'),index=False)
 for name,pin in hashes.items():
  if sha(name)!=pin:raise ValueError('Input changed during audit:'+name)
 receipt=dict(status='OBSERVATION_OPERATOR_AUDITED',source_rows=seen,observed_coordinate_pairs=len(coords),source_hashes=hashes,model_refitted=False,canonical_panel_changed=False,posterior_claim=False,footprint_corners_available=False,vertical_averaging_kernel_available=False,observation_ids_preserved=('file' in selected),scope='exact legacy selection/averaging reconstruction;not native footprint integration')
 (out/'execution.json').write_text(json.dumps(receipt,indent=2));print(mp.to_string(index=False));print(r.to_string(index=False));print(p.to_string(index=False));print(v.to_string(index=False));print(json.dumps(receipt,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--pixels');p.add_argument('--selftest',action='store_true');main(p.parse_args())
