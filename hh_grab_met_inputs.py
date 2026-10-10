"""hh_grab_met_inputs.py v0.3 -- CEAR v1.0.12, 2026-10-10. Keyless hoarder AND reducer for the AERMET-grade inputs.
Outputs (compact, push-sized; raw pulls stay in open_data/met_inputs with a sha256 manifest):
  met/ksav_1min_hourly_v1.csv  per UTC hour: n_valid, ws_vector, wd_vector, ws_scalar, sigma_theta (Yamartino 1984), calm_min (<=2 kt),
                               gust_max, mean tmpf/dwpf/pres1, qc_ok (n_valid >= 30).  = AERMINUTE hourly product.
  met/ksav_1min_qa_v1.csv      per month: hours present / expected, hours qc_ok, ISD cross-check (corr of speed, median |dir diff|) if met/ksav_hourly.csv exists.
  met/kchs_soundings_v1.csv    USM00072208 (Charleston) 00Z/12Z levels with p >= 500 hPa from IGRA 2.2 y2d file: press, gph, T, RH, wdir, wspd.
v0.3: minute QC (sknt <= 60 kt, 0 <= drct <= 360) and hour QC flag -- v0.2 let two low-count hours through at 86 and 115 kt; IGRA paths corrected to
      https://www.ncei.noaa.gov/pub/data/igra/data/data-y2d/<ID>-data-beg2025.txt.zip (the /data/integrated-global-radiosonde-archive/access/ tree 404s);
      the 97 MB period-of-record file is optional (--por); the derived-parameters file is tried at two candidate paths and skipped with a message if absent.
Validation on the 10-10 pull (9,975 h): speed corr with ISD hourly 0.88, means 6.3 vs 6.1 kt, median |dir diff| 9 deg at > 3 kt; 15% of hours absent from the
NCEI 1-min archive (gaps are archive-side, not request-side).
Usage (cmd.exe: nothing after the command on the line)
  python hh_grab_met_inputs.py asos1min --dry-run | asos1min | igra2 [--por] | reduce
"""
import sys, os, json, hashlib, time, argparse, calendar, glob, zipfile, urllib.request, urllib.parse, urllib.error
import numpy as np, pandas as pd
OUT = 'open_data/met_inputs'; MAN = os.path.join(OUT, 'manifest.jsonl'); MET = 'met'; STN = 'USM00072208'
ASOS_VARS = ['tmpf', 'dwpf', 'sknt', 'drct', 'gust_sknt', 'gust_drct', 'pres1']
def _save(url, path, dry, optional=False):
    if dry: print('DRY', url, '->', path); return True
    os.makedirs(OUT, exist_ok=True)
    req = urllib.request.Request(url, headers={'User-Agent': 'cear_8903 hh_grab_met_inputs/0.3'})
    try:
        with urllib.request.urlopen(req, timeout=900) as r: data = r.read()
    except urllib.error.HTTPError as e:
        if optional: print('skip', url, e.code); return False
        raise
    open(path, 'wb').write(data)
    rec = dict(time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), source=os.path.basename(path).split('_')[0], url=url,
               bytes=len(data), sha256=hashlib.sha256(data).hexdigest(), path=path)
    open(MAN, 'a').write(json.dumps(rec) + '\n'); print(rec); return True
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
def igra2(dry, por=False):
    base = 'https://www.ncei.noaa.gov/pub/data/igra/'
    _save(base + f'data/data-y2d/{STN}-data-beg2025.txt.zip', os.path.join(OUT, f'igra2_{STN}-data-beg2025.txt.zip'), dry)
    if por: _save(base + f'data/data-por/{STN}-data.txt.zip', os.path.join(OUT, f'igra2_{STN}-data.txt.zip'), dry)
    for cand in (f'derived/derived-por/{STN}-drvd.txt.zip', f'derived-por/{STN}-drvd.txt.zip'):
        if _save(base + cand, os.path.join(OUT, f'igra2_{STN}-drvd.txt.zip'), dry, optional=True): break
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
    d['ok'] = d['sknt'].between(0, 60) & d['drct'].between(0, 360)                      # minute QC
    th = np.deg2rad(d['drct']); d['u'] = -d['sknt'] * np.sin(th); d['v'] = -d['sknt'] * np.cos(th)
    d['sa'] = np.sin(th); d['ca'] = np.cos(th); d['calm'] = (d['sknt'] <= 2).astype(float)
    g = d[d['ok']].groupby('hour')
    out = g.agg(n_valid=('sknt', 'size'), u=('u', 'mean'), v=('v', 'mean'), ws_scalar=('sknt', 'mean'), calm_min=('calm', 'sum'),
                gust_max=('gust_sknt', 'max'), sa=('sa', 'mean'), ca=('ca', 'mean'), tmpf=('tmpf', 'mean'), dwpf=('dwpf', 'mean'), pres1=('pres1', 'mean'))
    out['ws_vector'] = np.hypot(out['u'], out['v']); out['wd_vector'] = (np.degrees(np.arctan2(-out['u'], -out['v'])) % 360)
    eps = np.sqrt(np.clip(1 - (out['sa'] ** 2 + out['ca'] ** 2), 0, 1)); out['sigma_theta'] = np.degrees(np.arcsin(eps) * (1 + 0.1547 * eps ** 3))
    out['qc_ok'] = (out['n_valid'] >= 30).astype(int)
    out = out.drop(columns=['u', 'v', 'sa', 'ca']).round(3); os.makedirs(MET, exist_ok=True)
    out.to_csv(os.path.join(MET, 'ksav_1min_hourly_v1.csv')); print('wrote met/ksav_1min_hourly_v1.csv', out.shape, out.index.min(), out.index.max())
    # QA table: coverage by month and ISD cross-check
    full = pd.date_range(out.index.min().floor('D'), out.index.max().ceil('D'), freq='h', tz='UTC')
    qa = pd.DataFrame(index=pd.period_range(full.min(), full.max(), freq='M'))
    qa['hours_expected'] = pd.Series(1, index=full).groupby(full.to_period('M')).sum()
    qa['hours_present'] = out.groupby(out.index.to_period('M')).size(); qa['hours_qc_ok'] = out.groupby(out.index.to_period('M'))['qc_ok'].sum()
    isd = os.path.join(MET, 'ksav_hourly.csv')
    if os.path.exists(isd):
        k = pd.read_csv(isd, usecols=['hour', 'drct', 'sknt']); k['hour'] = pd.to_datetime(k['hour'], utc=True)
        mm = out[out['qc_ok'] == 1].merge(k, left_index=True, right_on='hour'); mm['per'] = mm['hour'].dt.to_period('M')
        qa['isd_speed_corr'] = mm.groupby('per').apply(lambda x: x['ws_scalar'].corr(x['sknt']))
        dd = ((mm['wd_vector'] - mm['drct'] + 180) % 360 - 180).abs(); mm['dd'] = dd
        qa['isd_median_absdirdiff_gt3kt'] = mm[(mm['sknt'] > 3) & (mm['ws_vector'] > 3)].groupby('per')['dd'].median()
    qa.round(3).to_csv(os.path.join(MET, 'ksav_1min_qa_v1.csv')); print(qa.round(3).to_string())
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
    cands = [os.path.join(OUT, f'igra2_{STN}-data-beg2025.txt.zip'), os.path.join(OUT, f'igra2_{STN}-data.txt.zip')]
    f = next((c for c in cands if os.path.exists(c)), None)
    if f is None: print('no igra2 zip to reduce'); return
    with zipfile.ZipFile(f) as z: text = z.read(z.namelist()[0]).decode('ascii', 'replace')
    df = parse_igra2(text); os.makedirs(MET, exist_ok=True); df.to_csv(os.path.join(MET, 'kchs_soundings_v1.csv'), index=False)
    print('wrote met/kchs_soundings_v1.csv', df.shape, 'soundings', df.groupby(['year', 'month', 'day', 'hour']).ngroups if len(df) else 0)
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('what', choices=['asos1min', 'igra2', 'reduce']); ap.add_argument('--start', default='2025-06-01')
    ap.add_argument('--end', default='2026-10-02'); ap.add_argument('--dry-run', action='store_true'); ap.add_argument('--por', action='store_true'); a = ap.parse_args()
    if a.what == 'asos1min': asos1min(a.start, a.end, a.dry_run)
    elif a.what == 'igra2': igra2(a.dry_run, a.por)
    else: reduce_asos(); reduce_igra2()
