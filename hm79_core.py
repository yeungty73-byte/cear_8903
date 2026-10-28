from pathlib import Path
import ast,hashlib,importlib.util,json
import numpy as np,pandas as pd
from shapely.geometry import Point,LineString
import hm77_overlay_core as G
PINS={'open_data/sagis/savannah_neighborhoods.geojson':'55c658bc5addc2a0983ff5c11f7b1ae3ee843e97','met/receptor_polygon_geometry_v1.csv':'5b8dbbd8f229affc481a6c1a23bf753d8d2f90aa','met/route_lines_by_station_v2.jsonl':'55a900c9fdb4025d3a9541bfb84d364a10b8c4dc','hh_linesource_weight.py':'beba27818e25571c7fedf5ba7593aa46516bdb8a','hh_map.py':'c199f171ec821e7e42c621a58c2d7ea09624be58'}
HOUR_HASH='0c2d7abd51f1ab8474274ed6fc61b4e1d9802e24c48225e4f9fc226c76d38816'
TARGET={'og':('ogeecheeton','Ogeecheeton/Dawes Avenue'),'hh':('hudson','Hudson Hill/Bayview'),'wv':('woodville','Woodville')}
def sha(b):return hashlib.sha256(b).hexdigest()
def local_bytes(path):
 p=Path(path)
 if getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Online-only input;no hydration authorized:'+str(p))
 return p.read_bytes()
def verify_inputs():
 texts={};hashes={}
 for p,pin in PINS.items():
  raw=local_bytes(p);text=raw.decode('utf-8').replace('\r\n','\n');b=text.encode()
  if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!=pin:raise ValueError('Pinned input changed:'+p)
  texts[p]=text;hashes[p]=sha(raw)
 return texts,hashes

def extract_sites(text):
 tree=ast.parse(text)
 for node in tree.body:
  if isinstance(node,ast.Assign) and any(isinstance(n,ast.Name) and n.id=='SITES' for n in node.targets):return ast.literal_eval(node.value)
 raise ValueError('No literal SITES dictionary')

def geometries(texts,base):
 meta=pd.read_csv(__import__('io').StringIO(texts['met/receptor_polygon_geometry_v1.csv']));polys,valid=G.select_polygons(json.loads(texts['open_data/sagis/savannah_neighborhoods.geojson']),meta.polygon.tolist());sites=extract_sites(texts['hh_map.py']);routes=[json.loads(l) for l in texts['met/route_lines_by_station_v2.jsonl'].splitlines() if l.strip()]
 if len({str(r['station']) for r in routes})!=len(routes):raise ValueError('Duplicate route ID')
 lines={}
 for r in routes:
  line=LineString(r['coords'])
  if line.is_empty or not line.is_valid or line.length<=0:raise ValueError('Invalid route')
  lines[str(r['station'])]=G.project(line)
 memberships=[]
 for site,(lat,lon) in sites.items():
  p=G.project(Point(lon,lat));hits=[name for name,g in polys.items() if g.covers(p)]
  memberships.append(dict(sensor=site,lat=lat,lon=lon,municipal_memberships=';'.join(hits),membership_count=len(hits)))
 near=[]
 for name,p in polys.items():
  for st,line in lines.items():
   row=dict(polygon=name,station=st,route_length_km=line.length,route_inside_polygon_km=line.intersection(p).length,distance_polygon_route_km=p.distance(line))
   for radius in [.1,.3,1.]:row['area_within_'+str(int(radius*1000))+'m_fraction']=p.intersection(line.buffer(radius,resolution=64)).area/p.area
   near.append(row)
 pairs=[];keys=list(lines)
 for i,a in enumerate(keys):
  for b in keys[i+1:]:pairs.append(dict(station_a=a,station_b=b,shared_length_km=lines[a].intersection(lines[b]).length))
 distances=[]
 for code,(site,name) in TARGET.items():
  r=meta[meta.polygon==name]
  if len(r)!=1:raise ValueError('Ambiguous target centroid')
  lat,lon=sites[site];centroid=(float(r.iloc[0].centroid_lon),float(r.iloc[0].centroid_lat))
  for st,line in lines.items():distances.append(dict(receptor=code,station=st,sensor_distance_km=line.distance(G.project(Point(lon,lat))),centroid_distance_km=line.distance(G.project(Point(*centroid)))))
 for name,d in [('sensor_membership',pd.DataFrame(memberships)),('route_polygon_proximity',pd.DataFrame(near)),('route_shared_segments',pd.DataFrame(pairs)),('sensor_route_distance',pd.DataFrame(distances)),('polygon_validity',valid)]:d.to_csv(base/(name+'.csv'),index=False)
 return meta,sites,routes,polys,lines

def bool_flag(s):
 v=s.astype(str).str.strip().str.lower().map({'true':True,'false':False,'1':True,'0':False,'1.0':True,'0.0':False})
 return v

def recalculate(meta,sites,routes,base):
 raw=local_bytes('hh_hourly_v2.csv')
 if sha(raw)!=HOUR_HASH:raise ValueError('Hourly input differs from HM74;review the update before replacing it')
 h=pd.read_csv(__import__('io').BytesIO(raw));time=pd.to_datetime(h.hour_utc,utc=True,errors='raise')
 if time.isna().any() or time.duplicated().any():raise ValueError('Invalid time keys')
 h=h.assign(time=time).sort_values('time').reset_index(drop=True)
 spec=importlib.util.spec_from_file_location('kernel','hh_linesource_weight.py');kernel=importlib.util.module_from_spec(spec);spec.loader.exec_module(kernel)
 wd=pd.to_numeric(h.drct,errors='coerce');u=pd.to_numeric(h.ws_ms,errors='coerce');pg=pd.to_numeric(h.pg_class,errors='coerce');smoke=bool_flag(h.smoke)
 valid=np.isfinite(wd)&np.isfinite(u)&(u>=.5)&pg.isin([1,2,3,4,5,6])&smoke.eq(False)
 states=pd.DataFrame(dict(wd=np.round(wd[valid]).astype(int)%360,u=np.round(u[valid]*2)/2,cls=pg[valid].astype(int).map(kernel.CLASS)))
 unique=states.drop_duplicates().reset_index(drop=True);idx={tuple(r):i for i,r in enumerate(unique.itertuples(index=False,name=None))};state_ids=np.array([idx[tuple(r)] for r in states.itertuples(index=False,name=None)])
 summaries=[];exports=[]
 print('Recorded meteorological states:',len(unique),'eligible nonsmoke hours:',int(valid.sum()),flush=True)
 for route in routes:
  st=str(route['station']);segs=kernel.split([tuple(c) for c in route['coords']],250.)
  for code,(site,name) in TARGET.items():
   lat,lon=sites[site];row=meta[meta.polygon==name].iloc[0];c=(float(row.centroid_lon),float(row.centroid_lat));p=(lon,lat);ws=[];wc=[]
   print('Recalculating',st,code,'sensor and centroid on identical wind states',flush=True)
   for j,r in enumerate(unique.itertuples()):
    v,_=kernel.weights_for_hour(segs,p,float(r.wd),float(r.u),r.cls,sigv=.5,v011=False);v0,_=kernel.weights_for_hour(segs,c,float(r.wd),float(r.u),r.cls,sigv=.5,v011=False);ws.append(v['total']);wc.append(v0['total'])
    if j and j%500==0:print('  states',j,'of',len(unique),flush=True)
   ws=np.asarray(ws);wc=np.asarray(wc)
   if not np.isfinite(ws).all() or not np.isfinite(wc).all() or (ws<0).any() or (wc<0).any():raise ValueError('Invalid kernel values')
   state_table=unique.assign(sensor_weight=ws,centroid_weight=wc);state_table.to_csv(base/f'kernel_states_{st}_{code}.csv',index=False)
   obs=pd.to_numeric(h.loc[valid,'pm25_'+site],errors='coerce').to_numpy();keep=np.isfinite(obs)
   result=pd.DataFrame(dict(hour_utc=h.loc[valid,'time'].astype(str).to_numpy()[keep],receptor=code,station=st,w_sensor=ws[state_ids][keep],w_centroid=wc[state_ids][keep]));result['difference']=result.w_sensor-result.w_centroid
   if result.empty:raise ValueError('No paired observations:'+code)
   result.to_csv(base/f'paired_weights_{st}_{code}.csv',index=False);exports.append(result[['hour_utc','receptor','station','w_sensor']].rename(columns={'hour_utc':'hour','w_sensor':'w_total'}))
   summaries.append(dict(station=st,receptor=code,paired_hours=len(result),sensor_mean=result.w_sensor.mean(),centroid_mean=result.w_centroid.mean(),ratio_of_means=result.w_sensor.mean()/result.w_centroid.mean() if result.w_centroid.mean()>0 else np.nan,mean_difference=result.difference.mean(),median_difference=result.difference.median(),max_abs_difference=result.difference.abs().max(),scope='CONDITIONAL_KERNEL_GEOMETRY_SENSITIVITY_NOT_EFFECT'))
 S=pd.DataFrame(summaries);S.to_csv(base/'geometry_weight_comparison.csv',index=False);pd.concat(exports,ignore_index=True).to_csv(base/'sensor_weights_hourly.csv',index=False)
 report=dict(hourly_input_sha256=HOUR_HASH,all_panel_hours=len(h),eligible_met_hours=int(valid.sum()),unique_met_states=len(unique),smoke_unknown_rows=int(smoke.isna().sum()),unsupported_pg_rows=int((~pg.isin([1,2,3,4,5,6])).sum()),sigma_v_fixed_mps=.5,wind_rounding_degrees=1,wind_speed_rounding_mps=.5,geometry_only_change=True,source_strengths_not_applied=True,point_vs_areal_validation=False)
 return S,report

def event_context(polys,lines,base):
 name='ga511/chatham_events.csv';raw=local_bytes(name);e=pd.read_csv(__import__('io').BytesIO(raw));rows=[]
 for r in e.itertuples():
  lat,lon=float(r.Latitude),float(r.Longitude)
  if not np.isfinite([lat,lon]).all():continue
  p=G.project(Point(lon,lat));row=dict(event_id=str(r.ID),roadway=r.RoadwayName,event_type=r.EventType,reported_utc=r.Reported_utc,last_updated_utc=r.LastUpdated_utc,polled_utc=r.polled_utc,municipal_point_memberships=';'.join(n for n,g in polys.items() if g.covers(p)))
  for st,line in lines.items():row['distance_to_'+st+'_km']=p.distance(line)
  rows.append(row)
 pd.DataFrame(rows).to_csv(base/'ga511_event_point_context.csv',index=False)
 return dict(path=name,sha256=sha(raw),rows=len(e),point_join_only=True,planned_end_not_actual_duration=True,collection_not_complete_event_history=True)
