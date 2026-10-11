#!/usr/bin/env python
"""hh_airquality_pull.py v0.2.1 -- Google Air Quality API hourly history (<= 720 h back) at the CEAR receptors, references and both terminals.
What the API is. A 500 m fusion MODEL (government monitors, commercial sensor networks, dispersion models, satellite, traffic, met); it is
not a monitor and may ingest the receptors' own PurpleAir units. On 2026-09-10..10-10 it returned identical PM2.5 at P, og and hh in 374 of
712 hours, so it cannot resolve a within-sector contrast between neighbouring cells (met/gaq_grid_identity_v1.csv); its NO2 and CO fields did
separate the cells. Its role here is an independent regional surface and an NO2/CO series at the cells, collected forward, because history
reaches back 30 days only: every month not pulled is lost. Cost: the 'Air Quality Usage' SKU has 10,000 free events per month and $5 per
1,000 after that (Google Maps Platform pricing list, March 2025 model); one 720-h history is paged at 168 records, i.e. 5 requests per site,
so a weekly run over the 7 sites below is about 35 requests per week, ~150 per month, well inside the free tier. The script prints the
request count of each run so the Cloud Console figure can be checked against it.
v0.2.1: the request uses the API's 'hours' field (1..720, counted back from now) instead of an explicit period whose start sat exactly on
the 30-day edge (the 2026-10-11 run drew HTTP 400 on the first request); on an HTTP error the server's message is printed and the site is
retried once with hours-8 before the run stops.
Sites: og, hh, wv, ty (hh_map.py SITES), P (Garden City Terminal reference), LA (AQS 13-051-1002, 32.090779, -81.130222), OT (Ocean
Terminal, UN/LOCODE OCT point 32.0925, -81.1053, the lay-berth wharf). East-side PurpleAir receptors (Bahati 46383, Victory 113462) are added
once purpleair_pull.py has returned their coordinates; they are not guessed here.
Output: met/gaq_hourly.csv, appended and de-duplicated on site x hour; columns are the pollutant codes the API returns (pm25, pm10, no2, co,
o3, so2, with *_units), the AQI codes, site, pulled_utc. Key: GOOGLE_MAPS_API_KEY in the shell (setx, see SETUP_WINDOWS.md).
Usage: python hh_airquality_pull.py [hours_back<=720]      Schedule weekly (Task Scheduler job 'GAQ pull').
"""
import sys, os, json, csv, datetime as dt
from urllib.request import Request, urlopen
from urllib.error import HTTPError
SITES = {"og": (32.058014, -81.12940), "hh": (32.090885, -81.12134), "wv": (32.088720, -81.14223), "ty": (31.994675, -80.84849),
         "P": (32.1300, -81.1450), "LA": (32.090779, -81.130222), "OT": (32.0925, -81.1053)}
URL = 'https://airquality.googleapis.com/v1/history:lookup'
REQUESTS = 0
def pull(key, lat, lon, hours):
    global REQUESTS
    out = []; token = None
    while True:
        body = {'hours': int(hours), 'location': {'latitude': lat, 'longitude': lon}, 'extraComputations': ['POLLUTANT_CONCENTRATION', 'LOCAL_AQI'], 'pageSize': 168}
        if token: body['pageToken'] = token
        try:
            j = json.load(urlopen(Request(URL + f'?key={key}', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'}), timeout=60))
        except HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:600]; REQUESTS += 1
            raise RuntimeError(f"HTTP {e.code} on hours={hours} page={'1' if token is None else 'n'}: {msg}")
        REQUESTS += 1
        for hinfo in j.get('hoursInfo', []):
            row = {'hour_utc': hinfo.get('dateTime')}
            for p in hinfo.get('pollutants', []): row[p['code']] = p.get('concentration', {}).get('value'); row[p['code'] + '_units'] = p.get('concentration', {}).get('units')
            for ix in hinfo.get('indexes', []): row['aqi_' + ix.get('code', '')] = ix.get('aqi')
            out.append(row)
        token = j.get('nextPageToken')
        if not token: break
    return out
def main(hours=720):
    key = os.environ.get('GOOGLE_MAPS_API_KEY'); assert key, 'Set GOOGLE_MAPS_API_KEY in this shell first (setx, then reopen the prompt).'
    hours = max(1, min(int(hours), 720)); os.makedirs('met', exist_ok=True); path = 'met/gaq_hourly.csv'; old = {}
    if os.path.exists(path):
        for r in csv.DictReader(open(path, encoding='utf-8')): old[(r['site'], r['hour_utc'])] = r
    before = len(old); now = dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
    for site, (lat, lon) in SITES.items():
        try: rows = pull(key, lat, lon, hours)
        except RuntimeError as e:
            print(f"{site}: {e}", flush=True); print(f"{site}: retrying with hours={hours - 8}", flush=True); rows = pull(key, lat, lon, hours - 8)
        for r in rows: r['site'] = site; r['pulled_utc'] = now; old[(site, r['hour_utc'])] = r
        print(f"{site}: {len(rows)} h returned | rows on file {sum(1 for k in old if k[0] == site)}", flush=True)
    cols = sorted({c for r in old.values() for c in r}); cols = ['site', 'hour_utc'] + [c for c in cols if c not in ('site', 'hour_utc')]
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); [w.writerow(old[k]) for k in sorted(old)]
    hrs = sorted(k[1] for k in old); print(f"requests this run {REQUESTS} | rows {before} -> {len(old)} | span {hrs[0]} .. {hrs[-1]} | sites {sorted({k[0] for k in old})}")
if __name__ == '__main__': main(*(sys.argv[1:] or [720]))
