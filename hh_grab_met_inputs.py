"""hh_grab_met_inputs.py v0.1 -- CEAR v1.0.12, 2026-10-10. Keyless hoarder for the AERMET-grade inputs (DATA_GRAB_LEDGER items 1-2).
Same provenance discipline as hh_dot_open_data.py: every download appends {time,source,url,bytes,sha256,path} to open_data/met_inputs/manifest.jsonl.
  python hh_grab_met_inputs.py asos1min [--start 2025-06-01] [--end 2026-10-02] [--dry-run]
      IEM ASOS 1-minute archive (NCEI DSI-6405/6406 reprocessed), station SAV, UTC, one request per calendar month,
      vars: tmpf dwpf sknt drct gust_sknt gust_drct pres1  -> open_data/met_inputs/asos1min_SAV_YYYY-MM.csv
      Backend documented at https://mesonet.agron.iastate.edu/request/asos/1min.phtml (archive complete to 2026-10-09).
  python hh_grab_met_inputs.py igra2 [--dry-run]
      IGRA 2.2 soundings for Charleston SC (USM00072208): year-to-date file, period-of-record file, derived parameters.
      -> open_data/met_inputs/USM00072208-*.zip  (AERMET upper-air input; mixing height from the derived file)
Nothing here is interpreted; AERMINUTE/AERMET processing is the next script.
"""
import sys, os, json, hashlib, time, argparse, calendar, urllib.request, urllib.parse
OUT = 'open_data/met_inputs'; MAN = os.path.join(OUT, 'manifest.jsonl')
def _save(url, path, dry):
    if dry: print('DRY', url, '->', path); return
    os.makedirs(OUT, exist_ok=True)
    req = urllib.request.Request(url, headers={'User-Agent': 'cear_8903 hh_grab_met_inputs/0.1'})
    with urllib.request.urlopen(req, timeout=300) as r: data = r.read()
    open(path, 'wb').write(data)
    rec = dict(time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), source=os.path.basename(path).split('_')[0], url=url,
               bytes=len(data), sha256=hashlib.sha256(data).hexdigest(), path=path)
    open(MAN, 'a').write(json.dumps(rec) + '\n'); print(rec)
def asos1min(start, end, dry):
    y0, m0 = map(int, start.split('-')[:2]); y1, m1 = map(int, end.split('-')[:2])
    y, m = y0, m0
    while (y, m) <= (y1, m1):
        last = calendar.monthrange(y, m)[1]
        q = dict(station='SAV', tz='UTC', year1=y, month1=m, day1=1, hour1=0, minute1=0, year2=y, month2=m, day2=last, hour2=23, minute2=59,
                 sample='1min', what='download', delim='comma', gis='no')
        url = 'https://mesonet.agron.iastate.edu/cgi-bin/request/asos1min.py?' + urllib.parse.urlencode(q) + \
              ''.join('&vars=' + v for v in ['tmpf', 'dwpf', 'sknt', 'drct', 'gust_sknt', 'gust_drct', 'pres1'])
        _save(url, os.path.join(OUT, f'asos1min_SAV_{y}-{m:02d}.csv'), dry)
        m += 1
        if m == 13: y, m = y + 1, 1
def igra2(dry):
    base = 'https://www.ncei.noaa.gov/data/integrated-global-radiosonde-archive/access/'
    for sub, name in [('data-y2d/', 'USM00072208-data-beg2024.txt.zip'), ('data-por/', 'USM00072208-data.txt.zip'), ('derived-por/', 'USM00072208-drvd.txt.zip')]:
        _save(base + sub + name, os.path.join(OUT, 'igra2_' + name), dry)
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('what', choices=['asos1min', 'igra2']); ap.add_argument('--start', default='2025-06-01')
    ap.add_argument('--end', default='2026-10-02'); ap.add_argument('--dry-run', action='store_true'); a = ap.parse_args()
    asos1min(a.start, a.end, a.dry_run) if a.what == 'asos1min' else igra2(a.dry_run)
