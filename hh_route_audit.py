#!/usr/bin/env python
"""hh_route_audit.py v0.1 -- geometry audit of a hh_route_times.py run.
Reads met/route_times_raw_v1.jsonl (one Routes API response per route-hour), decodes the encoded
polyline and checks, per route: (i) geometry identical across hours; (ii) path length against the
origin->destination great-circle; (iii) nearest approach to each TADA checkpoint and the chainage
(km from origin) of EVERY pass within 400 m -- a checkpoint passed more than once is a via-point
loop; (iv) the delta_t grid is admitted only if (ii)-(iii) pass.
Usage: python hh_route_audit.py met/route_times_raw_v1.jsonl met/route_times_v1_geometry_audit.csv
"""
import sys, json, math, csv
SITES={'510107':(32.11303,-81.13841),'510129':(32.09466,-81.13489),'510649':(32.08184,-81.12214),
       '510132':(32.08096,-81.13169),'519216':(32.07065,-81.10648),'519818':(32.069135,-81.107897),
       '510369':(32.07277,-81.15187)}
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
def chain(p):
    c=[0.0]
    for i in range(len(p)-1): c.append(c[-1]+hav(p[i],p[i+1]))
    return c
def passes(path,c,cum,thr=400.0):
    d=[hav(c,p) for p in path]; out=[];i=0
    while i<len(d):
        if d[i]<thr:
            j=i
            while j+1<len(d) and d[j+1]<thr: j+=1
            k=min(range(i,j+1),key=lambda t:d[t]); out.append((round(d[k]),round(cum[k]/1000,2))); i=j+1
        else: i+=1
    return out
def main(src,dst):
    recs=[json.loads(l) for l in open(src)]
    by={}
    for r in recs:
        by.setdefault(r['row']['route'],[]).append(decode(r['response']['polyline']['encodedPolyline']))
    rows=[]
    for route,geoms in by.items():
        same=len({tuple(g) for g in geoms})==1
        p=geoms[0]; cum=chain(p); L=cum[-1]; gc=hav(p[0],p[-1]); loops=[]; sub=[]
        for sid,c in SITES.items():
            ps=passes(p,c,cum)
            sub.append(dict(route=route,check='checkpoint',site=sid,n_passes=len(ps),
                            passes='|'.join(f'{d}m@{k}km' for d,k in ps),value=''))
            if len(ps)>1: loops.append(sid)
        rows.append(dict(route=route,check='geometry',site='',n_passes='',passes='identical_all_hours' if same else 'VARIES',
                         value=f'path_km={L/1000:.2f};greatcircle_km={gc/1000:.2f};ratio={L/gc:.2f};loop_sites={",".join(loops) or "none"}'))
        rows+=sub
    with open(dst,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['route','check','site','n_passes','passes','value']); w.writeheader(); w.writerows(rows)
    for r in rows: print(r)
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
