"""hh_grab_met_inputs.py v0.2 -- CEAR v1.0.12, 2026-10-10. Keyless hoarder AND reducer for the AERMET-grade inputs.
v0.2: downloads are reduced in the same run to two compact, analysis-ready CSVs that fit a push or an attachment (raw files stay local):
  met/ksav_1min_hourly_v1.csv   one row per UTC hour 2025-06..2026-10: n_valid minutes, vector-mean speed/direction, scalar mean speed,
                                sigma_theta (Yamartino), calm minutes (<= 2 kt), max 2-min gust, mean T/Td/pressure.  = AERMINUTE's hourly product.
  met/kchs_soundings_v1.csv     one row per (sounding, level) for USM00072208 00Z/12Z, levels with p >= 500 hPa: press, gph, temp, rh, wdir, wspd.
                                = the upper-air block AERMET reads (mixing height is derived later, hh_aermet_lite.py).
Usage (cmd.exe: no inline comments on the command line)
  python hh_grab_met_inputs.py asos1min --dry-run
  python hh_grab_met_inputs.py asos1min            (17 monthly requests, then reduces to met/ksav_1min_hourly_v1.csv)
  python hh_grab_met_inputs.py igra2               (3 zips, then reduces to met/kchs_soundings_v1.csv)
  python hh_grab_met_inputs.py reduce              (re-run the reduction only, from files already in open_data/met_inputs)
Every download appends {time,source,url,bytes,sha256,path} to open_data/met_inputs/manifest.jsonl.
"""
import sys, os, io, json, hashlib, time, argparse, calendar, glob, zipfile, urllib.request, urllib.parse
import numpy as np, pandas as pd
OUT = 'open_data/met_inputs'; MAN = os.path.join(OUT, 'manifest.jsonl'); MET = 'met'
ASOS_VARS = ['tmpf', 'dwpf', 'sknt', 'drct', 'gust_sknt', 'gust_drct', 'pres1']
def _save(url, path, dry):
    if dry: print('DRY', url, '->', path); return
    os.makedirs(OUT, exist_ok=True)
    req = urllib.request.Request(url, headers={'User-Agent': 'cear_8903 hh_grab_met_inputs/0.2'})
    with urllib.request.urlopen(req, timeout=600) as r: data = r.read()
    open(path, 'wb').write(data)
    rec = dict(time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), source=os.path.basename(path).split('_')[0], url=url,
               bytes=len(data), sha256=hashlib.sha256(data).hexdigest(), path=path)
    open(MAN, 'a').write(json.dumps(rec) + '\n'); print(rec)
def asos1min(start, end, dry):
    y0, m0 = map(int, start.split('-')[:2]); y1, m1 = map(int, end.split('-')[:2]); y, m = y0, m0
    while (y, m) <= (y1, m1):
        last = calendar.monthrange(y, m)[1]
        q = dict(station='SAV', tz='UTC', year1=y, month1=m, day1=1, hour1=0, minute1=0, year2=y, month2=m, day2=last, hour2=23, minute2=59,
                 sample='1min', what='download', delim='comma', gis='no')
        url = 'https://mesonet.agron.iastate.edu/cgi-bin/request/asos1min.py?' + urllib.parse.urlencode(q) + ''.join('&vars=' + v for v in ASOS_VARS)
        _save(url, os.path.join(OUT, f'asos1min_SAV_{y}-{m:02d}.csv'), dry)
        m += 1
        if m == 13: y, m = y + 1, 1
    if not dry: reduce_asos()
def igra2(dry):
    base = 'https://www.ncei.noaa.gov/data/integrated-global-radiosonde-archive/access/'
    for sub, name in [('data-y2d/', 'USM00072208-data-beg2024.txt.zip'), ('data-por/', 'USM00072208-data.txt.zip'), ('derived-por/', 'USM00072208-drvd.txt.zip')]:
        _save(base + sub + name, os.path.join(OUT, 'igra2_' + name), dry)
    if not dry: reduce_igra2()
def _col(df, name):
    for c in df.columns:
        if c.strip().lower() == name: return c
    raise KeyError(f'column {name} not in {list(df.columns)}')
def reduce_asos():
    files = sorted(glob.glob(os.path.join(OUT, 'asos1min_SAV_*.csv')))
    if not files: print('no asos1min files to reduce'); return
    parts = []
    for f in files:
        d = pd.read_csv(f, comment='#', low_memory=False)
        if d.shape[1] < 3: print('skip (no data)', f); continue
        tcol = next((c for c in d.columns if c.strip().lower() in ('valid(utc)', 'valid', 'utc_valid', 'valid_utc')), d.columns[1])
        d['t'] = pd.to_datetime(d[tcol], errors='coerce', utc=True); d = d.dropna(subset=['t'])
        for v in ASOS_VARS:
            try: d[v] = pd.to_numeric(d[_col(d, v)], errors='coerce')
            except KeyError: d[v] = np.nan
        parts.append(d[['t'] + ASOS_VARS])
    d = pd.concat(parts).sort_values('t').drop_duplicates('t'); d['hour'] = d['t'].dt.floor('h')
    th = np.deg2rad(d['drct']); u = -d['sknt'] * np.sin(th); v = -d['sknt'] * np.cos(th); d['u'] = u; d['v'] = v
    d['sa'] = np.sin(th); d['ca'] = np.cos(th); d['calm'] = (d['sknt'] <= 2).astype(float); d['ok'] = d['sknt'].notna() & d['drct'].notna()
    g = d[d['ok']].groupby('hour')
    out = g.agg(n_valid=('sknt', 'size'), u=('u', 'mean'), v=('v', 'mean'), ws_scalar=('sknt', 'mean'), calm_min=('calm', 'sum'),
                gust_max=('gust_sknt', 'max'), sa=('sa', 'mean'), ca=('ca', 'mean'), tmpf=('tmpf', 'mean'), dwpf=('dwpf', 'mean'), pres1=('pres1', 'mean'))
    out['ws_vector'] = np.hypot(out['u'], out['v']); out['wd_vector'] = (np.degrees(np.arctan2(-out['u'], -out['v'])) % 360)
    eps = np.sqrt(np.clip(1 - (out['sa'] ** 2 + out['ca'] ** 2), 0, 1)); out['sigma_theta'] = np.degrees(np.arcsin(eps) * (1 + 0.1547 * eps ** 3))  # Yamartino 1984
    out = out.drop(columns=['u', 'v', 'sa', 'ca']).round(3); os.makedirs(MET, exist_ok=True)
    out.to_csv(os.path.join(MET, 'ksav_1min_hourly_v1.csv')); print('wrote met/ksav_1min_hourly_v1.csv', out.shape, out.index.min(), out.index.max())
def parse_igra2(text, ymin=2025, mmin=6):
    rows = []; hdr = None
    for line in text.splitlines():
        if line.startswith('#'):
            yr, mo, dy, hr = int(line[13:17]), int(line[18:20]), int(line[21:23]), int(line[24:26])
            hdr = (yr, mo, dy, hr) if (yr, mo) >= (ymin, mmin) else None; continue
        if hdr is None or len(line) < 40: continue
        try:
            press = int(line[9:15]); gph = int(line[16:21]); temp = int(line[22:27]); rh = int(line[28:33]); wdir = int(line[40:45]); wspd = int(line[46:51])
        except ValueError: continue
        if press in (-9999, -8888) or press < 50000: continue
        rows.append(dict(year=hdr[0], month=hdr[1], day=hdr[2], hour=hdr[3], press_hpa=press / 100, gph_m=None if gph in (-9999, -8888) else gph,
                         temp_c=None if temp in (-9999, -8888) else temp / 10, rh_pct=None if rh in (-9999, -8888) else rh / 10,
                         wdir_deg=None if wdir in (-9999, -8888) else wdir, wspd_ms=None if wspd in (-9999, -8888) else wspd / 10))
    return pd.DataFrame(rows)
def reduce_igra2():
    f = os.path.join(OUT, 'igra2_USM00072208-data-beg2024.txt.zip')
    if not os.path.exists(f): f = os.path.join(OUT, 'igra2_USM00072208-data.txt.zip')
    if not os.path.exists(f): print('no igra2 zip to reduce'); return
    with zipfile.ZipFile(f) as z: text = z.read(z.namelist()[0]).decode('ascii', 'replace')
    df = parse_igra2(text); os.makedirs(MET, exist_ok=True); df.to_csv(os.path.join(MET, 'kchs_soundings_v1.csv'), index=False)
    print('wrote met/kchs_soundings_v1.csv', df.shape, 'soundings', df.groupby(['year', 'month', 'day', 'hour']).ngroups)
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('what', choices=['asos1min', 'igra2', 'reduce']); ap.add_argument('--start', default='2025-06-01')
    ap.add_argument('--end', default='2026-10-02'); ap.add_argument('--dry-run', action='store_true'); a = ap.parse_args()
    if a.what == 'asos1min': asos1min(a.start, a.end, a.dry_run)
    elif a.what == 'igra2': igra2(a.dry_run)
    else: reduce_asos(); reduce_igra2()
