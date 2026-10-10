#!/usr/bin/env python
"""hh_dot_open_data.py v0.1 (2026-10-10, CEAR v1.0.10)
Hoard public open data from data.transportation.gov (Socrata / SODA 2.1 JSON endpoints) with provenance.
No key required (an app token in SODA_APP_TOKEN raises the rate limit).  Every pull writes
open_data/dot/<dataset>_<tag>.csv and appends a line to open_data/dot/manifest.jsonl (url, rows, bytes, sha256, time).
Registry (dataset id -> filter):
  m2f8-22s6  FRA Form 71 Crossing Inventory - Current (human-readable)      countycode = 13051 (Chatham GA)
  xp92-5xme  FRA Form 71 Crossing Inventory - Current (source codes)        countycode = 13051
  vhwz-raag  FRA Form 71 Crossing Inventory - Historical                    countycode = 13051
  7wn6-i5b9  FRA Form 57 Highway-Rail Grade Crossing Incidents (readable)   county/state discovered from metadata
  icqf-xf4w  FRA Form 57 source                                              same
Columns are discovered from /api/views/<id>.json so no field name is guessed; if a filter field is absent the
dataset is pulled for state GA and filtered locally on any column whose API name contains 'county'.
Usage:  python hh_dot_open_data.py            (pull everything in the registry)
        python hh_dot_open_data.py --dry-run  (print the URLs only)
        python hh_dot_open_data.py --derive   (after a pull: list Form 71 columns that feed the Delta-sigma blockage
                                              model -- train counts per day, speeds, tracks -- for the Main St / Burnsed records)
Blockage model (sec 0 carrier panel, route-choice line): pi = n_T b / 1440, E[delay] = pi b / 2,
Var = pi b^2 / 3 - (pi b / 2)^2, Delta sigma = sqrt(Var).  n_T comes from Form 71 train counts; b is NOT on Form 71
(occupancy = train length / speed + gate time) and must be entered from a field observation or the railroad.
"""
import sys, os, json, time, hashlib, csv, io, urllib.request, urllib.parse
BASE='https://data.transportation.gov'
OUT='open_data/dot'; os.makedirs(OUT, exist_ok=True)
TOKEN=os.environ.get('SODA_APP_TOKEN')
REG=[('m2f8-22s6','form71_current_chatham', {'countycode':'13051'}),
     ('xp92-5xme','form71_source_chatham',  {'countycode':'13051'}),
     ('vhwz-raag','form71_hist_chatham',    {'countycode':'13051'}),
     ('7wn6-i5b9','form57_incidents_chatham', None),
     ('icqf-xf4w','form57_source_chatham',    None)]
def get(url):
    req=urllib.request.Request(url, headers={'X-App-Token':TOKEN} if TOKEN else {})
    with urllib.request.urlopen(req, timeout=120) as r: return r.read()
def columns(ds):
    meta=json.loads(get(f'{BASE}/api/views/{ds}.json'))
    return {c['fieldName']:c.get('name') for c in meta.get('columns',[])}, meta.get('name')
def soda(ds, where, limit=50000):
    rows=[]; off=0
    while True:
        q={'$limit':limit,'$offset':off}
        if where: q['$where']=where
        url=f'{BASE}/resource/{ds}.json?'+urllib.parse.urlencode(q)
        page=json.loads(get(url)); rows+=page
        if len(page)<limit: return rows, url
        off+=limit
def write(rows, path):
    keys=sorted({k for r in rows for k in r}); buf=io.StringIO(); w=csv.DictWriter(buf, fieldnames=keys); w.writeheader()
    for r in rows: w.writerow({k:(json.dumps(v) if isinstance(v,(dict,list)) else v) for k,v in r.items()})
    data=buf.getvalue().encode('utf-8'); open(path,'wb').write(data); return len(data), hashlib.sha256(data).hexdigest()
def pull(dry):
    for ds, tag, filt in REG:
        cols, name = (columns(ds) if not dry else ({}, ds))
        where=None
        if filt and all(k in cols for k in filt): where=' AND '.join(f"{k}='{v}'" for k,v in filt.items())
        elif not dry:
            st=[c for c in cols if c in ('statecode','statename','stateabbr','state')]
            if 'statecode' in st: where="statecode='13'"
            elif 'statename' in st: where="upper(statename)='GEORGIA'"
            elif st: where=f"upper({st[0]}) in ('GA','GEORGIA')"
        if dry: print(ds, tag, ' AND '.join(f"{k}='{v}'" for k,v in filt.items()) if filt else 'state GA (field discovered at run time), county filtered locally', f'{BASE}/resource/{ds}.json'); continue
        rows, url = soda(ds, where)
        if not (filt and where and 'countycode' in where):
            cc=[c for c in cols if 'county' in c]
            rows=[r for r in rows if any(str(r.get(c,'')).upper().startswith(('CHATHAM','13051')) for c in cc)]
        path=f'{OUT}/{ds}_{tag}.csv'; nbytes, sha = write(rows, path)
        rec=dict(time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), dataset=ds, name=name, tag=tag, where=where, url=url, rows=len(rows), bytes=nbytes, sha256=sha, path=path)
        open(f'{OUT}/manifest.jsonl','a').write(json.dumps(rec)+'\n'); print(rec)
def derive():
    path=f'{OUT}/m2f8-22s6_form71_current_chatham.csv'
    rows=list(csv.DictReader(open(path, encoding='utf-8')))
    keys=rows[0].keys()
    trains=[k for k in keys if 'train' in k.lower() or k.lower().startswith(('day','ngt','night','totalswt','swt'))]
    speed=[k for k in keys if 'speed' in k.lower()]; tracks=[k for k in keys if 'track' in k.lower()]
    print('train-count columns:', trains); print('speed columns:', speed); print('track columns:', tracks)
    hits=[r for r in rows if any(s in (r.get('street','')+r.get('highway','')+json.dumps(r)).upper() for s in ('MAIN','BURNSED','BRAMPTON'))]
    for r in hits:
        print({k:r[k] for k in r if k in ('crossingid','railroadcode','street','highway','city','crossingposition','crossingpurpose','crossingstatus')|set(trains)|set(speed)|set(tracks)})
if __name__=='__main__':
    if '--derive' in sys.argv: derive()
    else: pull('--dry-run' in sys.argv)
