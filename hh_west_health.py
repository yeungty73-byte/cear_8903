"""hh_west_health.py v0.1 -- 2026-10-11 CEAR v1.0.16
The v24 health rule applied to the four design receptors (og 55353, hh 177899, wv 176259, ty 203179) on the raw pulls
pa_<idx>_2025-06-01_2026-10-02.csv and the AQS 1002 hourly 88101 partitions (met/aqs_hourly/h_88101_2024..2026).
Per sensor-month: hours, coverage = hours / hours in month, EPA A-B pass share, mean cf_1 (A+B)/2, channel means, B/A,
RH and temperature means, L&A T640 all-day monthly mean, r_la = cf1 / la_mean, computed only when the T640 month has >= 500 hours (the 2026-09 partition holds one hour). Reading rule: r_la in 0.9-1.6 is the
documented raw band; B/A outside 0.8-1.2 is a channel fault that the EPA screen passes at low concentration by construction
(|A-B| <= 5 ug/m3 is accepted regardless of the ratio).
Output: met/west_sensor_health_monthly_v1.csv. Usage: python hh_west_health.py [purpleair_dir] [aqs_hourly_dir]
"""
import sys, glob, os, numpy as np, pandas as pd
NAMES = {55353: 'ogeecheeton', 177899: 'hudson', 176259: 'woodville', 203179: 'tybee'}
TZ = 'America/New_York'

def la_monthly(aqs_dir):
    fs = sorted(glob.glob(os.path.join(aqs_dir, 'h_88101_*.csv*')))
    h = pd.concat([pd.read_csv(f, dtype=str) for f in fs])
    h = h[h.site.astype(str).str.zfill(4) == '1002'].copy()
    h['t'] = pd.to_datetime(h.datetime_gmt, utc=True); h['v'] = pd.to_numeric(h.value, errors='coerce')
    h['ym'] = h.t.dt.tz_convert(TZ).dt.strftime('%Y-%m')
    return h.groupby('ym').v.agg(la_mean='mean', la_n='count')

def main(pa_dir='.', aqs_dir='.'):
    la = la_monthly(aqs_dir); rows = []
    for f in glob.glob(os.path.join(pa_dir, 'pa_[0-9]*.csv')):
        d = pd.read_csv(f)
        if 'pm2.5_cf_1_a' not in d.columns: continue
        idx = int(d.sensor_index.iloc[0])
        if idx not in NAMES: continue
        for c in ['pm2.5_cf_1_a', 'pm2.5_cf_1_b', 'humidity_a', 'temperature_a']: d[c] = pd.to_numeric(d[c], errors='coerce')
        a, b = d['pm2.5_cf_1_a'], d['pm2.5_cf_1_b']; rel = (a - b).abs() / ((a + b) / 2).replace(0, np.nan) * 100
        d['ab_ok'] = a.notna() & b.notna() & (((a - b).abs() <= 5) | (rel < 70)); d['cf1'] = (a + b) / 2
        d['ym'] = pd.to_datetime(d.time_utc, utc=True).dt.tz_convert(TZ).dt.strftime('%Y-%m')
        g = d.groupby('ym').agg(hours=('cf1', 'size'), ab_ok=('ab_ok', 'mean'), cf1=('cf1', 'mean'), a=('pm2.5_cf_1_a', 'mean'),
                                b=('pm2.5_cf_1_b', 'mean'), rh=('humidity_a', 'mean'), temp=('temperature_a', 'mean')).reset_index()
        g['site'] = NAMES[idx]; g['sensor'] = idx; rows.append(g)
    W = pd.concat(rows).merge(la, on='ym', how='left')
    W['r_la'] = np.where(W.la_n >= 500, W.cf1 / W.la_mean, np.nan); W['b_over_a'] = W.b / W.a
    W['expected_h'] = pd.to_datetime(W.ym + '-01').dt.days_in_month * 24; W['coverage'] = W.hours / W.expected_h
    W = W.sort_values(['site', 'ym'])
    os.makedirs('met', exist_ok=True); W.round(4).to_csv('met/west_sensor_health_monthly_v1.csv', index=False)
    pd.set_option('display.width', 250)
    for v in ('r_la', 'coverage', 'b_over_a', 'ab_ok'):
        print(v); print(W.pivot_table(index='ym', columns='site', values=v).round(2).to_string())

if __name__ == '__main__':
    main(*(sys.argv[1:3] if len(sys.argv) > 1 else ()))
