"""hh_east_health.py v0.1 -- 2026-10-11 CEAR v1.0.16
Sensor-health audit of the east-side PurpleAir cluster before any east_* row is read as atmosphere.
Inputs (both already in met/): east_port_excess_monthly_v1.csv (hh_east_envelope v0.1) and
port_sector_trend_monthly_v1.csv (L&A T640 daily record, hh_port_trend). The L&A all-day monthly mean is
(n_port*mean_port + n_other*mean_other)/n_days; it is the regulatory reference 6-7 km WNW of the cluster.
Quantities: r_B = mean_raw(Bahati)/mean(L&A), r_V = mean_raw(Victory)/mean(L&A), r_BV = Bahati/Victory, by month;
yearly medians; the change-point = first month opening a run of >= RUN consecutive months with r_B < THRESH that
lasts to the end of the record. Rule applied (CHECKPOINT): a series that changes character across a year boundary
is a data-quality question first. Reading: raw PurpleAir cf_1 normally runs 1.2-1.6x a T640 in the humid Southeast
(Barkjohn 2021); a sustained ratio below 0.5 is a hardware signature (PMS5003 laser/fan decay), not air.
Outputs: met/east_sensor_health_monthly_v1.csv, met/east_sensor_health_summary_v1.csv.
Usage: python hh_east_health.py [selftest]
"""
import sys, numpy as np, pandas as pd
THRESH, RUN = 0.5, 6

def load(east='met/east_port_excess_monthly_v1.csv', trend='met/port_sector_trend_monthly_v1.csv'):
    E = pd.read_csv(east); T = pd.read_csv(trend)
    T = T[T.site == 'L&A'].copy()
    T['la_mean'] = (T.n_port_days.fillna(0)*T.mean_port.fillna(0) + T.n_other_days.fillna(0)*T.mean_other.fillna(0)) / T.n_days
    T = T.rename(columns={'month': 'ym'})[['ym', 'la_mean', 'n_days']]
    W = E.pivot_table(index='ym', values=['mean_raw', 'n_h'], columns='site')
    W.columns = [f'{a}_{b}' for a, b in W.columns]
    M = W.reset_index().merge(T, on='ym', how='left')
    return M

def monthly(M):
    M = M.copy()
    M['r_bahati_la'] = M.get('mean_raw_bahati') / M.la_mean
    M['r_victory_la'] = M.get('mean_raw_victory') / M.la_mean
    M['r_bahati_victory'] = M.get('mean_raw_bahati') / M.get('mean_raw_victory')
    return M

def changepoint(M, col='r_bahati_la'):
    s = M.set_index('ym')[col].dropna()
    below = (s < THRESH).values
    for i in range(len(s)):
        if below[i:].all() and (len(s) - i) >= RUN:
            return s.index[i], int(len(s) - i)
    return None, 0

def summary(M):
    M = M.copy(); M['year'] = M.ym.str[:4]
    S = M.groupby('year').agg(
        months_bahati=('mean_raw_bahati', 'count'), hours_bahati=('n_h_bahati', 'sum'),
        mean_bahati=('mean_raw_bahati', 'mean'), months_victory=('mean_raw_victory', 'count'),
        hours_victory=('n_h_victory', 'sum'), mean_victory=('mean_raw_victory', 'mean'),
        mean_la=('la_mean', 'mean'), med_r_bahati_la=('r_bahati_la', 'median'),
        med_r_victory_la=('r_victory_la', 'median'), med_r_bahati_victory=('r_bahati_victory', 'median')).reset_index()
    cp, n = changepoint(M)
    S['bahati_changepoint'] = cp; S['bahati_months_below_thresh'] = n
    S['thresh'] = THRESH; S['run'] = RUN
    return S

def main():
    M = monthly(load()); S = summary(M)
    M.round(4).to_csv('met/east_sensor_health_monthly_v1.csv', index=False)
    S.round(4).to_csv('met/east_sensor_health_summary_v1.csv', index=False)
    pd.set_option('display.width', 200); pd.set_option('display.max_columns', 20)
    print('SUMMARY'); print(S.round(3).to_string(index=False))
    cp, n = changepoint(M)
    print(f'changepoint bahati r<{THRESH} for {n} months from {cp}')
    ok = M.dropna(subset=['r_bahati_victory'])
    print('overlap months bahati x victory', len(ok),
          'median r_BV pre-gap', round(ok[ok.ym < '2023'].r_bahati_victory.median(), 3),
          'post-gap', round(ok[ok.ym >= '2025'].r_bahati_victory.median(), 3))

def selftest():
    ym = pd.period_range('2020-01', '2026-09', freq='M').astype(str)
    la = 9 + np.sin(np.arange(len(ym)) / 2)
    decay = np.where(ym >= '2024-05', 0.25, 1.3)
    E = pd.concat([pd.DataFrame({'site': 'bahati', 'ym': ym, 'n_h': 700, 'mean_raw': la * decay}),
                   pd.DataFrame({'site': 'victory', 'ym': ym, 'n_h': 700, 'mean_raw': la * 1.3})])
    T = pd.DataFrame({'site': 'L&A', 'month': ym, 'n_days': 30, 'n_port_days': 6, 'n_other_days': 24,
                      'mean_port': la, 'mean_other': la})
    E.to_csv('_st_e.csv', index=False); T.to_csv('_st_t.csv', index=False)
    M = monthly(load('_st_e.csv', '_st_t.csv')); cp, n = changepoint(M)
    assert cp == '2024-05', cp
    assert n == int((ym >= '2024-05').sum()), n
    assert abs(M.r_victory_la.median() - 1.3) < 1e-9
    S = summary(M); assert S.bahati_changepoint.iloc[0] == '2024-05'
    print('selftest ok', cp, n, len(S))

if __name__ == '__main__':
    selftest() if len(sys.argv) > 1 and sys.argv[1] == 'selftest' else main()
