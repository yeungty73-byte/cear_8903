import math,re,unicodedata
import numpy as np,pandas as pd
from shapely.geometry import shape,Point
from shapely.ops import transform,unary_union
LAT0=32.07
LON0=-81.13
KX=111.32*math.cos(math.radians(LAT0))
KY=110.57

def normal_name(x):
 s=unicodedata.normalize('NFKC',str(x)).strip().casefold();s=re.sub(r'\s*/\s*','/',s)
 return re.sub(r'\s+',' ',s)

def project(g):
 return transform(lambda x,y,z=None:((np.asarray(x)-LON0)*KX,(np.asarray(y)-LAT0)*KY),g)

def metrics(P,C):
 if P.is_empty or C.is_empty or not P.is_valid or not C.is_valid or P.area<=0 or C.area<=0:raise ValueError('Invalid positive-area geometry')
 inter=P.intersection(C).area;extra=C.difference(P).area;miss=P.difference(C).area;union=P.union(C).area
 if not np.isclose(inter+extra,C.area,rtol=1e-8,atol=1e-10) or not np.isclose(inter+miss,P.area,rtol=1e-8,atol=1e-10):raise ValueError('Area conservation failure')
 return dict(polygon_area_km2=P.area,circle_area_km2=C.area,intersection_km2=inter,circle_only_km2=extra,polygon_only_km2=miss,jaccard=inter/union,extra_fraction_of_circle=extra/C.area,omitted_fraction_of_polygon=miss/P.area)

def select_polygons(gj,names):
 if gj.get('type')!='FeatureCollection':raise ValueError('Expected FeatureCollection')
 crs=gj.get('crs');crs_text=str(crs).casefold()
 if crs and not any(s in crs_text for s in ['4326','crs84']):raise ValueError('Non-WGS84 source CRS')
 wanted={normal_name(x):x for x in names};selected={};audit=[]
 if len(wanted)!=len(names):raise ValueError('Duplicate requested names')
 for f in gj.get('features',[]):
  props=f.get('properties') or {};fields=[k for k in props if k.casefold()=='name']
  if len(fields)!=1:raise ValueError('Expected one NAME field;found '+str(list(props)))
  name=normal_name(props[fields[0]])
  if name not in wanted:continue
  if name in selected:raise ValueError('Multiple features match '+wanted[name])
  if not f.get('geometry'):raise ValueError('Missing geometry:'+wanted[name])
  g=shape(f['geometry'])
  if g.geom_type not in ['Polygon','MultiPolygon'] or g.is_empty or not g.is_valid:raise ValueError('Invalid polygon;no automatic repair:'+wanted[name])
  xmin,ymin,xmax,ymax=g.bounds
  if not (-82<xmin<=xmax<-80 and 31<ymin<=ymax<33):raise ValueError('Unexpected Savannah geographic bounds')
  polygons=[g] if g.geom_type=='Polygon' else list(g.geoms)
  selected[name]=project(g);audit.append(dict(polygon=wanted[name],geometry_type=g.geom_type,parts=len(polygons),holes=sum(len(x.interiors) for x in polygons),name_field=fields[0]))
 if set(selected)!=set(wanted):raise ValueError('Unmatched names:'+str([wanted[k] for k in set(wanted)-set(selected)]))
 return {wanted[k]:v for k,v in selected.items()},pd.DataFrame(audit)

def analyse(gj,meta):
 required={'polygon','area_km2','centroid_lat','centroid_lon'}
 if not required<=set(meta.columns) or meta.polygon.duplicated().any():raise ValueError('Invalid metadata')
 if not np.isfinite(meta[['area_km2','centroid_lat','centroid_lon']]).all().all() or not meta.area_km2.gt(0).all():raise ValueError('Invalid circle inputs')
 P,valid=select_polygons(gj,meta.polygon.tolist());circles={128:{},256:{}};rows=[]
 for r in meta.itertuples():
  p=P[r.polygon];xy=((r.centroid_lon-LON0)*KX,(r.centroid_lat-LAT0)*KY);radius=math.sqrt(r.area_km2/math.pi)+.5
  for resolution in circles:circles[resolution][r.polygon]=Point(*xy).buffer(radius,resolution=resolution)
  c=circles[256][r.polygon];m=metrics(p,c);low=metrics(p,circles[128][r.polygon]);err=max(abs(m[k]-low[k]) for k in ['jaccard','extra_fraction_of_circle','omitted_fraction_of_polygon'])
  if err>1e-4 or abs(c.area/(math.pi*radius**2)-1)>1e-4:raise ValueError('Circle resolution check failed')
  rows.append(dict(polygon=r.polygon,metadata_area_km2=r.area_km2,proxy_radius_km=radius,geometry_to_metadata_area_ratio=p.area/r.area_km2,stored_centroid_inside=p.covers(Point(*xy)),resolution_delta=err,**m))
 pu=unary_union(list(P.values()));cu=unary_union(list(circles[256].values()));cl=unary_union(list(circles[128].values()));union=metrics(pu,cu);low=metrics(pu,cl)
 err=max(abs(union[k]-low[k]) for k in ['jaccard','extra_fraction_of_circle','omitted_fraction_of_polygon'])
 if err>1e-4:raise ValueError('Union resolution check failed')
 union.update(polygons=len(P),resolution_delta=err,sum_polygon_areas=sum(g.area for g in P.values()),sum_circle_areas=sum(g.area for g in circles[256].values()),overlap_counting_note='Sums are not union areas;unions used for group summaries',metric='legacy local-planar km coordinates;not geodesic area',area_discrepancy_only=True,population_or_pollution_error_estimated=False,water_mask_applied=False)
 return pd.DataFrame(rows),pd.DataFrame([union]),valid
