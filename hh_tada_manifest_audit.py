#!/usr/bin/env python
"""hh_tada_manifest_audit.py v0.1 (2026-10-10, CEAR v1.0.10)
Parses tada_raw/manifest.jsonl (the Selenium scrape log of gdottrafficdata.drakewell.com) into a
provenance ledger: one row per (station, report, date range) download with bytes and sha256, plus a
per-station status table (downloads, failures, stops, verified date ranges) joined to tada_raw/stations.csv
and tada_raw/deferred_station_status.json.  No network; no guessing: unknown events are counted, not dropped.
Usage: python hh_tada_manifest_audit.py tada_raw/manifest.jsonl tada_raw/stations.csv tada_raw/deferred_station_status.json
Writes met/tada_manifest_downloads_v1.csv, met/tada_manifest_station_status_v1.csv, met/tada_manifest_events_v1.csv
"""
import sys, json, pandas as pd
from urllib.parse import urlparse, parse_qs
man, sta, dfr = (sys.argv[1:]+['tada_raw/manifest.jsonl','tada_raw/stations.csv','tada_raw/deferred_station_status.json'])[:3]
ev=[json.loads(l) for l in open(man,encoding='utf-8') if l.strip()]
E=pd.DataFrame(ev); E['time']=pd.to_datetime(E.time)
E.groupby(['sid','event'],dropna=False).size().rename('n').reset_index().to_csv('met/tada_manifest_events_v1.csv',index=False)
rows=[]
for e in ev:
    if e.get('event')!='download': continue
    q=parse_qs(urlparse(e['key']).query); rep=urlparse(e['key']).path.rsplit('/',1)[-1].replace('.asp','')
    for f in e.get('files',[]):
        rows.append(dict(sid=e['sid'],report=rep,dimtype=q.get('dimtype',[''])[0],dir=q.get('dir',[''])[0],
            reportdate=q.get('reportdate',[''])[0],enddate=q.get('enddate',[''])[0],time=e['time'],
            file=f['path'].replace('\\','/').rsplit('/',1)[-1],bytes=f['bytes'],sha256=f['sha256']))
D=pd.DataFrame(rows); D.to_csv('met/tada_manifest_downloads_v1.csv',index=False)
S=pd.read_csv(sta,dtype={'cosit':str}); J=json.load(open(dfr))
st=D.groupby('sid').agg(downloads=('sha256','size'),unique_files=('sha256','nunique'),reports=('report',lambda x:' '.join(sorted(set(x)))),
    first_date=('reportdate','min'),last_date=('enddate','max'),bytes=('bytes','sum')).reset_index()
fails=E[E.event=='station_failed'].groupby('sid').size().rename('station_failed'); stops=E[E.event=='stopped'].groupby('sid').size().rename('stopped')
ver=E[E.event=='date_range_verified'].groupby('sid').agg(verified_ranges=('start','size'),verified_start=('start','min'),verified_end=('end','max'))
out=S.merge(st,left_on='cosit',right_on='sid',how='left').merge(fails,left_on='cosit',right_index=True,how='left').merge(stops,left_on='cosit',right_index=True,how='left').merge(ver,left_on='cosit',right_index=True,how='left')
out['deferred']=out.cosit.isin(J.get('deferred',[])); out['traversed']=out.cosit.isin(J.get('traversed',[])); out['unresolved']=out.cosit.isin(J.get('unresolved',[]))
out=out.drop(columns=['sid']).fillna({'downloads':0,'station_failed':0,'stopped':0})
out.to_csv('met/tada_manifest_station_status_v1.csv',index=False)
print(out[['cosit','name','tier','downloads','unique_files','first_date','last_date','station_failed','stopped','deferred']].to_string())
