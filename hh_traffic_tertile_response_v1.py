"""hh_traffic_tertile_response_v1.py v1.1 -- lane HN, 2026-11-03 09:40 CST; v1.1 10:05 CST; v1.1.1 10:20 CST ranks over eligible hours only: --within-hod, --dose volume, hour_of_day_mix, warning-free parsing (10:40 ET). Response filtration of the four receptors conditional on
heavy-truck tertiles at the residential-adjacent counters (Brampton 510107, Louisville 510649), from the Drakewell hourly files
open_data/000000510107-051-0107.csv and open_data/000000510649-051-0649.csv (header seen 2026-11-03: Site ID, Site Name, Direction, Statistic,
Coverage, 00:00..23:00, 24hr Total, Invalid, F1..F15, speed columns; one row per direction x day, Statistic = the date; a 'Total Count' summary row).
Rules fixed before the run:
  T1  hourly heavy count is NOT observed: the files give hourly total volume and DAILY class counts F1..F15. H_t := V_t x (F8+..+F13)/(24hr Total)
      per direction-day, summed over directions and the two stations -- an ALLOCATED quantity, flagged as such in every output (manuscript rule).
  T2  hours are local (Drakewell) -> converted to UTC (America/New_York) before joining hh_hourly_v2.csv (hour_utc).
  T3  tertiles of H_t over weekday hours 06-19 local with non-missing counts; weekend and night hours excluded (the weekly cycle would otherwise
      be the tertile), smoke hours excluded.
  T4  d_R = 1 - Spearman rho on common hours (>= 200) per tertile; H0 by union-find; contrast = mainland merge scale (second-smallest mainland
      pairwise distance), high minus low tertile; Bayesian bootstrap over 168-h blocks of the panel clock, Dirichlet(1,...,1), 300 draws;
      graded by tab:programme. Negative control from HN-M25: the sector contrast gave (-0.029, 0.039).
Status: response-informed and conditional -> exploratory (directive 6). numpy 2 safe. Selftest: synthetic TADA-format fixture (120 days, two
directions, 10 % heavy) + null panel -> allocation identity holds, three non-empty tertiles, grade UNRESOLVED on the null.
Usage: python hh_traffic_tertile_response_v1.py [--selftest] [--panel hh_hourly_v2.csv] [--tada open_data/000000510107-051-0107.csv open_data/000000510649-051-0649.csv] [--out met/HN_tensor_topology_v1/traffic_tertile_response_v1.json]
"""
import sys, json, argparse, numpy as np, pandas as pd
HOURS = [f'{h:02d}:00' for h in range(24)]; HEAVY = ['F8', 'F9', 'F10', 'F11', 'F12', 'F13']
def load_tada(path):
    d = pd.read_csv(path); d = d[pd.to_datetime(d['Statistic'], format='%Y-%m-%d', errors='coerce').notna()].copy(); d['date'] = pd.to_datetime(d['Statistic'], format='%Y-%m-%d')
    for c in HOURS + HEAVY + ['24hr Total']: d[c] = pd.to_numeric(d[c], errors='coerce')
    d['heavy_share'] = d[HEAVY].sum(axis=1) / d['24hr Total'].replace(0, np.nan)
    rows = []
    for _, r in d.iterrows():
        for h, c in enumerate(HOURS):
            if pd.notna(r[c]): rows.append((r['date'] + pd.Timedelta(hours=h), r[c], r[c] * r['heavy_share'] if pd.notna(r['heavy_share']) else np.nan))
    x = pd.DataFrame(rows, columns=['local', 'volume', 'heavy_alloc']).groupby('local').sum(min_count=1)
    x.index = x.index.tz_localize('America/New_York', ambiguous='NaT', nonexistent='shift_forward'); x = x[x.index.notna()]; x.index = x.index.tz_convert('UTC'); return x.groupby(level=0).sum(min_count=1)
def h0(D, sites):
    n = D.shape[0]; parent = list(range(n))
    def find(a):
        while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
        return a
    o = []
    for w, i, j in sorted((D[i, j], i, j) for i in range(n) for j in range(i + 1, n)):
        ri, rj = find(i), find(j)
        if ri != rj: parent[ri] = rj; o.append((round(float(w), 4), sites[i], sites[j]))
    return o
def dR(Y0, M, sel, w=None, min_common=200):
    n = Y0.shape[0]; D = np.ones((n, n))
    for i in range(n):
        D[i, i] = 0
        for j in range(i + 1, n):
            c = M[i] & M[j] & sel
            if c.sum() < min_common: continue
            a = pd.Series(Y0[i, c]).rank().values; b = pd.Series(Y0[j, c]).rank().values
            if w is None: D[i, j] = D[j, i] = 1 - np.corrcoef(a, b)[0, 1]
            else:
                ww = w[c] / w[c].sum(); ma, mb = (ww * a).sum(), (ww * b).sum()
                D[i, j] = D[j, i] = 1 - (ww * (a - ma) * (b - mb)).sum() / np.sqrt((ww * (a - ma) ** 2).sum() * (ww * (b - mb) ** 2).sum())
    return D
def analyse(df, traffic, sites=('hudson', 'ogeecheeton', 'tybee', 'woodville'), draws=300, seed=5, dose='heavy_alloc', within_hod=False):
    sites = list(sites); t = pd.to_datetime(df['hour_utc'], utc=True); df = df.set_index(t)
    H = traffic[dose].reindex(df.index); loc = df.index.tz_convert('America/New_York')
    day = (loc.hour >= 6) & (loc.hour <= 19) & (loc.dayofweek < 5); elig = day & H.notna().values & ~df['smoke'].values
    if within_hod:   # v1.1 (HN-M32): tertiles within each local hour-of-day, so the contrast is not a contrast of clock hours
        rank = H.where(elig).groupby(loc.hour).rank(pct=True); q = np.array([1 / 3, 2 / 3])   # v1.1.1: ranks over eligible hours only
        tert = {'low': elig & (rank.values <= 1 / 3), 'mid': elig & (rank.values > 1 / 3) & (rank.values <= 2 / 3), 'high': elig & (rank.values > 2 / 3)}
    else:
        q = H[elig].quantile([1 / 3, 2 / 3]).values; tert = {'low': elig & (H.values <= q[0]), 'mid': elig & (H.values > q[0]) & (H.values <= q[1]), 'high': elig & (H.values > q[1])}
    hod_mix = {k: {int(h): int(c) for h, c in pd.Series(loc.hour[v]).value_counts().sort_index().items()} for k, v in tert.items()}
    Y = np.vstack([df[f'pm25_{s}'].values for s in sites]); M = ~np.isnan(Y); Y0 = np.nan_to_num(Y); T = len(df)
    res = {k: dict(n_hours=int(v.sum()), H_range=[float(np.nanmin(H[v])) if v.sum() else None, float(np.nanmax(H[v])) if v.sum() else None], h0=h0(dR(Y0, M, v), sites)) for k, v in tert.items()}
    rng = np.random.default_rng(seed); nb = int(np.ceil(T / 168)); diff = []
    def scale(sel, w):
        D = dR(Y0, M, sel, w); d = sorted(D[i, j] for i in range(4) for j in range(i + 1, 4) if sites[i] != 'tybee' and sites[j] != 'tybee'); return d[1]
    for _ in range(draws):
        w = np.repeat(rng.dirichlet(np.ones(nb)), 168)[:T] * nb; diff.append(scale(tert['high'], w) - scale(tert['low'], w))
    diff = np.array(diff); p = float((diff < 0).mean()); grade = 'SUPPORTED' if p >= 0.95 else ('CONTRADICTED' if p <= 0.05 else 'UNRESOLVED')
    thin = min(int((M[i] & M[j] & tert[k]).sum()) for k in ('low', 'high') for i in range(4) for j in range(i + 1, 4) if sites[i] != 'tybee' and sites[j] != 'tybee')
    if thin < 200: grade = f'TOO-THIN (min common mainland hours in a tertile = {thin} < 200)'
    return dict(dose=dose, within_hod=within_hod, hour_of_day_mix=hod_mix, min_common_mainland_hours=thin, allocated_heavy_flag='H_t = hourly volume x daily heavy share; allocated, not observed' if dose == 'heavy_alloc' else 'observed hourly total volume', tertile_cuts=q.tolist(), eligible_hours=int(elig.sum()), tertiles=res,
                bayes_bootstrap=dict(statistic='mainland merge scale, high minus low heavy tertile', median=float(np.median(diff)), q05=float(np.quantile(diff, .05)), q95=float(np.quantile(diff, .95)), Pr_high_more_coherent=p, grade=grade, draws=draws, block_hours=168, negative_control_sector_band=[-0.029, 0.039]))
def selftest():
    rng = np.random.default_rng(0); days = pd.date_range('2025-01-01', periods=120, freq='D'); rows = []
    for d in days:
        for dirn in ('[E]', '[W]'):
            vol = (200 + 300 * np.exp(-((np.arange(24) - 8) ** 2) / 8) * (d.dayofweek < 5)).round(); rows.append([510107, '051-0107', dirn, d.strftime('%Y-%m-%d'), '100%'] + vol.tolist() + [vol.sum(), 0] + [0] * 7 + [int(vol.sum() * 0.1)] + [0] * 7 + [40, 40, 45, 10, 2, 35, 5, 6])
    cols = ['Site ID', 'Site Name', 'Direction', 'Statistic', 'Coverage'] + HOURS + ['24hr Total', 'Invalid'] + [f'F{i}' for i in range(1, 16)] + ['Mean Speed MPH', 'Median Speed MPH', '85%ile Speed MPH', '% > Speed Limit', '% > (Speed Limit+10%)', 'Speed Limit MPH', 'S.Dev MPH', 'IQR MPH']
    tada = pd.DataFrame(rows, columns=cols); tada.to_csv('_tada_fixture.csv', index=False); tr = load_tada('_tada_fixture.csv')
    assert abs(tr['heavy_alloc'].sum() / tr['volume'].sum() - 0.1) < 2e-3, 'heavy share allocation'
    hrs = pd.date_range('2025-01-01', periods=120 * 24, freq='h', tz='America/New_York').tz_convert('UTC'); f = rng.standard_normal(len(hrs))
    df = pd.DataFrame({'hour_utc': hrs.strftime('%Y-%m-%d %H:%M:%S+00:00'), 'smoke': False})
    for s in ['hudson', 'ogeecheeton', 'woodville']: df[f'pm25_{s}'] = f + 0.5 * rng.standard_normal(len(hrs))
    df['pm25_tybee'] = 0.3 * f + rng.standard_normal(len(hrs))
    r = analyse(df, tr, draws=30); r2 = analyse(df, tr, draws=10, within_hod=True, dose='volume'); assert r2['within_hod'] and set(r2['tertiles']) == {'low', 'mid', 'high'}; assert set(r['tertiles']) == {'low', 'mid', 'high'} and all(v['n_hours'] > 0 for v in r['tertiles'].values()), r
    print(json.dumps(dict(status='SELFTEST_PASSED', eligible_hours=r['eligible_hours'], cuts=[round(c, 1) for c in r['tertile_cuts']], bb=r['bayes_bootstrap']['grade'])))
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--panel', default='hh_hourly_v2.csv'); ap.add_argument('--tada', nargs='+', default=['open_data/000000510107-051-0107.csv', 'open_data/000000510649-051-0649.csv'])
    ap.add_argument('--out', default='met/HN_tensor_topology_v1/traffic_tertile_response_v1.json'); ap.add_argument('--draws', type=int, default=300); ap.add_argument('--dose', default='heavy_alloc', choices=['heavy_alloc', 'volume']); ap.add_argument('--within-hod', dest='within_hod', action='store_true'); a = ap.parse_args()
    if a.selftest: selftest(); sys.exit(0)
    df = pd.read_csv(a.panel); print('panel header:', list(df.columns)[:8], '...'); tr = pd.concat([load_tada(p) for p in a.tada]).groupby(level=0).sum(min_count=1)
    print('traffic hours:', len(tr), tr.index.min(), tr.index.max()); r = analyse(df, tr, draws=a.draws, dose=a.dose, within_hod=a.within_hod); json.dump(r, open(a.out, 'w'), indent=1); print(json.dumps({k: v for k, v in r.items() if k != 'tertiles'}, indent=1)); print({k: (v['n_hours'], v['h0']) for k, v in r['tertiles'].items()})
