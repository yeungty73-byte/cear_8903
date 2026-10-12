"""hh_east_channel.py v0.1 -- 2026-10-11 CEAR v1.0.16
Per-channel health of the east-side PurpleAir units from the raw pulls committed at 8899a76
(purpleair/pa_46383_*.csv, purpleair/pa_113462_*.csv). Names Bahati's failure mode from the channels rather than the mean:
per sensor-month, hours, mean cf_1 A, mean cf_1 B, B/A, share of hours with A==0 and B==0, EPA A-B pass share,
mean humidity_a and temperature_a (BME280 intact if these stay in season), and the share of hours with cf_1 A < 1 ug/m3.
Reading rule: both PM channels falling together with RH/temperature intact = flow (fan/inlet); one channel falling = laser;
humidity pinned or NaN = board. Output: met/east_channel_health_monthly_v1.csv. Usage: python hh_east_channel.py [purpleair_dir]
"""
import sys, glob, os, numpy as np, pandas as pd
IDS = {46383: 'bahati', 113462: 'victory'}
TZ = 'America/New_York'

def main(pa_dir='purpleair'):
    rows = []
    for f in sorted(glob.glob(os.path.join(pa_dir, 'pa_[0-9]*.csv'))):
        d = pd.read_csv(f)
        if 'pm2.5_cf_1_a' not in d.columns: continue
        idx = int(d.sensor_index.iloc[0])
        if idx not in IDS: continue
        for c in ['pm2.5_cf_1_a', 'pm2.5_cf_1_b', 'pm2.5_atm_a', 'pm2.5_atm_b', 'humidity_a', 'temperature_a']:
            d[c] = pd.to_numeric(d[c], errors='coerce')
        a, b = d['pm2.5_cf_1_a'], d['pm2.5_cf_1_b']
        rel = (a - b).abs() / ((a + b) / 2).replace(0, np.nan) * 100
        d['ab_ok'] = a.notna() & b.notna() & (((a - b).abs() <= 5) | (rel < 70))
        d['ym'] = pd.to_datetime(d.time_utc, utc=True).dt.tz_convert(TZ).dt.strftime('%Y-%m')
        g = d.groupby('ym').agg(hours=('time_utc', 'size'), a=('pm2.5_cf_1_a', 'mean'), b=('pm2.5_cf_1_b', 'mean'),
                                a_zero=('pm2.5_cf_1_a', lambda s: float((s == 0).mean())),
                                b_zero=('pm2.5_cf_1_b', lambda s: float((s == 0).mean())),
                                a_lt1=('pm2.5_cf_1_a', lambda s: float((s < 1).mean())),
                                ab_ok=('ab_ok', 'mean'), rh=('humidity_a', 'mean'), rh_nan=('humidity_a', lambda s: float(s.isna().mean())),
                                temp=('temperature_a', 'mean')).reset_index()
        g['site'] = IDS[idx]; g['sensor'] = idx; g['file'] = os.path.basename(f); rows.append(g)
    W = pd.concat(rows).drop_duplicates(['site', 'ym'], keep='last')
    W['b_over_a'] = W.b / W.a
    W['expected_h'] = pd.to_datetime(W.ym + '-01').dt.days_in_month * 24; W['coverage'] = W.hours / W.expected_h
    W = W.sort_values(['site', 'ym'])
    os.makedirs('met', exist_ok=True); W.round(4).to_csv('met/east_channel_health_monthly_v1.csv', index=False)
    pd.set_option('display.width', 250)
    for v in ('a', 'b', 'b_over_a', 'a_lt1', 'rh', 'temp', 'coverage'):
        print(v); print(W.pivot_table(index='ym', columns='site', values=v).round(2).to_string())

if __name__ == '__main__':
    main(*(sys.argv[1:2] if len(sys.argv) > 1 else ()))
