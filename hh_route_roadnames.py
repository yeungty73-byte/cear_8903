#!/usr/bin/env python
"""hh_route_roadnames.py v0.1 -- name the roads a hh_route_times.py run actually used (Geocoding API, reverse, result_type=route).
Reads met/route_times_raw_<tag>.jsonl, decodes each route's polyline (identical across hours; first record per route is used),
samples every k-th vertex (default 3), reverse-geocodes it, and writes met/route_roadnames_<tag>.csv: route, seq, chainage_km, lat, lon,
road (long_name of the 'route' component), place_id. Consecutive identical roads are collapsed into met/route_roadnames_<tag>_runs.csv
(route, from_km, to_km, road). ~100 calls per route per run at k=3 (Geocoding quota is per-request; budget before running).
Key: set GOOGLE_MAPS_API_KEY in the shell. Usage: python hh_route_roadnames.py v1 [k]
"""
import sys, os, json, math, csv, time
from urllib.request import urlopen
from urllib.parse import urlencode
def decode(s):
    pts=[];i=0;lat=0;lng=0
    while i<len(s):
        for w in (0,1):
            res=0;sh=0
            while True:
                b=ord(s[i])-63;i+=1;res|=(b&0x1f)<<sh;sh+=5
                if b<0x20:break
            d=~(res>>1) if res&1 else res>>1
            if w==0: lat+=d
            else: lng+=d
        pts.append((lat*1e-5,lng*1e-5))
    return pts
def hav(a,b):
    R=6371000;p1,p2=map(math.radians,(a[0],b[0]));dl=math.radians(b[1]-a[1]);dp=p2-p1
    h=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2;return 2*R*math.asin(math.sqrt(h))
def road_at(key,lat,lon):
    q=urlencode({'latlng':f'{lat},{lon}','result_type':'route','key':key}); j=json.load(urlopen('https://maps.googleapis.com/maps/api/geocode/json?'+q,timeout=30))
    if j.get('status')!='OK': return j.get('status'),''
    r=j['results'][0]; name=next((c['long_name'] for c in r['address_components'] if 'route' in c['types']),r['formatted_address']); return name,r.get('place_id','')
def main(tag='v1',k=3):
    key=os.environ.get('GOOGLE_MAPS_API_KEY'); assert key,'Set GOOGLE_MAPS_API_KEY in this shell first.'
    seen={}
    for l in open(f'met/route_times_raw_{tag}.jsonl'):
        r=json.loads(l); seen.setdefault(r['row']['route'],r['response']['polyline']['encodedPolyline'])
    rows=[]
    for route,poly in seen.items():
        p=decode(poly); cum=[0.0]
        for i in range(len(p)-1): cum.append(cum[-1]+hav(p[i],p[i+1]))
        for i in range(0,len(p),int(k)):
            name,pid=road_at(key,*p[i]); rows.append(dict(route=route,seq=i,chainage_km=round(cum[i]/1000,3),lat=p[i][0],lon=p[i][1],road=name,place_id=pid)); time.sleep(0.05); print(rows[-1],flush=True)
    with open(f'met/route_roadnames_{tag}.csv','w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    runs=[]
    for r in rows:
        if runs and runs[-1]['route']==r['route'] and runs[-1]['road']==r['road']: runs[-1]['to_km']=r['chainage_km']
        else: runs.append(dict(route=r['route'],from_km=r['chainage_km'],to_km=r['chainage_km'],road=r['road']))
    with open(f'met/route_roadnames_{tag}_runs.csv','w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=['route','from_km','to_km','road']); w.writeheader(); w.writerows(runs)
    for r in runs: print(r)
if __name__=='__main__': main(*(sys.argv[1:] or ['v1']))
