#!/usr/bin/env python
"""hh_airquality_pull.py v0.1 -- Google Air Quality API history (hourly, <= 720 h back) at the CEAR receptors and references.
The API is a 500 m fusion MODEL (government monitors, commercial sensor networks, dispersion models, satellite, traffic, met); it is
not a monitor and may ingest the receptors' own sensors. Use: an independent modelled surface to check the Tybee reference (A:inst)
and a provisional absolute reference while GA EPD's request runs. It returns concentrations, not u*, L or mixing height -- it does not
replace AERMET. History reaches back 30 days only, so run this at least every 30 days; each run appends to met/gaq_hourly.csv
(deduplicated on site x hour). Sites: og, hh, wv, ty (hh_map.py SITES), P (terminal reference), L&A and Market St if coordinates set.
Key: GOOGLE_MAPS_API_KEY in the shell. Usage: python hh_airquality_pull.py [hours_back<=720]
"""
import sys, os, json, csv, datetime as dt
from urllib.request import Request, urlopen
SITES={"og":(32.058014,-81.12940),"hh":(32.090885,-81.12134),"wv":(32.088720,-81.14223),"ty":(31.994675,-80.84849),"P":(32.1300,-81.1450)}
# TODO (TL): add 'LA' (L&A) and 'MKT' (Market St) coordinates from tab:codes; left out rather than guessed.
URL='https://airquality.googleapis.com/v1/history:lookup'
def pull(key,lat,lon,hours):
    end=dt.datetime.now(dt.timezone.utc).replace(minute=0,second=0,microsecond=0); start=end-dt.timedelta(hours=hours); out=[]; token=None
    while True:
        body={'period':{'startTime':start.strftime('%Y-%m-%dT%H:%M:%SZ'),'endTime':end.strftime('%Y-%m-%dT%H:%M:%SZ')},'location':{'latitude':lat,'longitude':lon},
              'extraComputations':['POLLUTANT_CONCENTRATION','LOCAL_AQI'],'pageSize':168}
        if token: body['pageToken']=token
        j=json.load(urlopen(Request(URL+f'?key={key}',data=json.dumps(body).encode(),headers={'Content-Type':'application/json'}),timeout=60))
        for hinfo in j.get('hoursInfo',[]):
            row={'hour_utc':hinfo.get('dateTime')}
            for p in hinfo.get('pollutants',[]): row[p['code']]=p.get('concentration',{}).get('value'); row[p['code']+'_units']=p.get('concentration',{}).get('units')
            for ix in hinfo.get('indexes',[]): row['aqi_'+ix.get('code','')]=ix.get('aqi')
            out.append(row)
        token=j.get('nextPageToken')
        if not token: break
    return out
def main(hours=720):
    key=os.environ.get('GOOGLE_MAPS_API_KEY'); assert key,'Set GOOGLE_MAPS_API_KEY in this shell first.'
    hours=min(int(hours),720); os.makedirs('met',exist_ok=True); path='met/gaq_hourly.csv'
    old={}
    if os.path.exists(path):
        for r in csv.DictReader(open(path,encoding='utf-8')): old[(r['site'],r['hour_utc'])]=r
    for site,(lat,lon) in SITES.items():
        for r in pull(key,lat,lon,hours): r['site']=site; r['pulled_utc']=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'); old[(site,r['hour_utc'])]=r
        print(site,'rows now',sum(1 for k in old if k[0]==site),flush=True)
    cols=sorted({c for r in old.values() for c in r}); cols=['site','hour_utc']+[c for c in cols if c not in ('site','hour_utc')]
    with open(path,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); [w.writerow(old[k]) for k in sorted(old)]
if __name__=='__main__': main(*(sys.argv[1:] or [720]))
