"""hh_lowwind_afternoon_v1.py v1.0 -- lane HN, CEAR v1.0.39, 2026-11-05 15:20 CST (16:20 ET). Executes the HN-M39 design (METHOD_NOTES_v1_add_HN16.md)
with one amendment drawn from Venkatram et al. (2013, Atmos. Environ. 77:846-855; reading HN-R16 / graph tag HN40): at low wind the plume meanders over
360 degrees and the effective transport velocity has a floor U_e >= sqrt(2) sigma_v, so (i) the low-wind cells are NOT conditioned on wind sector, and
(ii) a second dose axis, volume divided by wind speed (the Gaussian dilution 1/U), is run beside raw volume (new method beside old). sigma_v is not in
the panel; the dilution dose therefore uses ws_ms with a floor of 0.5 m/s and is labelled an approximation of U_e, not U_e.
Rules fixed before the run:
  W1 cells: local hours 15-19 (America/New_York), weekday, non-smoke, traffic hour available; wind tertiles of ws_ms over those hours (low / mid / high).
  W2 dose: observed hourly total volume (Drakewell 510107 + 510649, both directions; same loader as hh_traffic_tertile_response_v1), ranked within
     local hour-of-day inside each wind tertile so neither clock hour nor wind is the tertile; alternative dose = volume / max(ws_ms, 0.5).
  W3 response geometry: d_R = 1 - Spearman rho on common hours (>= 200); Hudson coupling = mean(d_R(hu,og), d_R(hu,wo)); mainland control = d_R(og,wo).
  W4 contrast C(w) = coupling(high volume | wind w) - coupling(low volume | wind w); interaction I = C(low wind) - C(high wind).
     Reading rule (HN-M39): a local-source line requires C(low) > 0 and C(high) ~ 0, i.e. I > 0; a regional co-movement gives I ~ 0.
  W5 Bayesian bootstrap, Dirichlet(1,...,1) weights on 168-h blocks of the panel clock, 300 draws; Pr(I > 0) graded by tab:programme
     (>= 0.95 SUPPORTED, <= 0.05 CONTRADICTED, else UNRESOLVED); TOO-THIN if any low/high cell has < 200 common Hudson-mainland hours.
  W6 negative control: the same statistic on d_R(og,wo) (mainland pair not adjacent to the counters) must stay UNRESOLVED.
Status: response-informed, conditional, exploratory (topology directive item 6). numpy 2 safe. Selftest (900-day synthetic panel so each wind x volume
cell clears the 200-h floor): Hudson carries an additive local term proportional to volume / wind only at low wind -> I > 0 recovered; null panel ->
UNRESOLVED; og-wo control UNRESOLVED. Executed natively 2026-11-05: signal I median +0.074 (90% +0.004..+0.141, Pr 0.95), null Pr 0.50, control Pr 0.575, dilution I +0.087 (Pr 1.00, 20 draws).
Usage: python hh_lowwind_afternoon_v1.py [--selftest] [--panel hh_hourly_v2.csv] [--tada open_data/000000510107-051-0107.csv open_data/000000510649-051-0649.csv]
       [--out met/HN_tensor_topology_v1/lowwind_afternoon_v1.json] [--draws 300]
"""
import sys, json, argparse, numpy as np, pandas as pd
HOURS = [f'{h:02d}:00' for h in range(24)]
def load_tada(path):
    d = pd.read_csv(path); d = d[pd.to_datetime(d['Statistic'], format='%Y-%m-%d', errors='coerce').notna()].copy(); d['date'] = pd.to_datetime(d['Statistic'], format='%Y-%m-%d')
    for c in HOURS: d[c] = pd.to_numeric(d[c], errors='coerce')
    rows = [(r['date'] + pd.Timedelta(hours=h), r[c]) for _, r in d.iterrows() for h, c in enumerate(HOURS) if pd.notna(r[c])]
    x = pd.DataFrame(rows, columns=['local', 'volume']).groupby('local').sum(min_count=1)
    x.index = x.index.tz_localize('America/New_York', ambiguous='NaT', nonexistent='shift_forward'); x = x[x.index.notna()]; x.index = x.index.tz_convert('UTC'); return x.groupby(level=0).sum(min_count=1)
def dR(Y0, M, sel, w=None, min_common=200):
    n = Y0.shape[0]; D = np.full((n, n), np.nan); np.fill_diagonal(D, 0.0)
    for i in range(n):
        for j in range(i + 1, n):
            c = M[i] & M[j] & sel
            if c.sum() < min_common: continue
            a = pd.Series(Y0[i, c]).rank().values; b = pd.Series(Y0[j, c]).rank().values
            if w is None: D[i, j] = D[j, i] = 1 - np.corrcoef(a, b)[0, 1]
            else:
                ww = w[c] / w[c].sum(); ma, mb = (ww * a).sum(), (ww * b).sum(); va = (ww * (a - ma) ** 2).sum(); vb = (ww * (b - mb) ** 2).sum()
                D[i, j] = D[j, i] = 1 - (ww * (a - ma) * (b - mb)).sum() / np.sqrt(va * vb) if va > 0 and vb > 0 else 1.0
    return D
def tertile_within_hod(x, elig, hod):
    rank = x.where(elig).groupby(hod).rank(pct=True).values
    return {'low': elig & (rank <= 1 / 3), 'mid': elig & (rank > 1 / 3) & (rank <= 2 / 3), 'high': elig & (rank > 2 / 3)}
def analyse(df, traffic, dose='volume', draws=300, seed=11, sites=('hudson', 'ogeecheeton', 'woodville', 'tybee')):
    sites = list(sites); hu, og, wo = sites.index('hudson'), sites.index('ogeecheeton'), sites.index('woodville')
    t = pd.to_datetime(df['hour_utc'], utc=True); df = df.set_index(t); loc = df.index.tz_convert('America/New_York'); hod = pd.Series(loc.hour, index=df.index)
    V = traffic['volume'].reindex(df.index); ws = df['ws_ms']
    X = V if dose == 'volume' else V / ws.clip(lower=0.5)
    aft = (loc.hour >= 15) & (loc.hour <= 19) & (loc.dayofweek < 5); elig = aft & X.notna().values & ~df['smoke'].values & ws.notna().values
    wq = ws[elig].quantile([1 / 3, 2 / 3]).values
    wind = {'low': elig & (ws.values <= wq[0]), 'mid': elig & (ws.values > wq[0]) & (ws.values <= wq[1]), 'high': elig & (ws.values > wq[1])}
    cells = {w: tertile_within_hod(X, wind[w], hod) for w in wind}
    hour_mix = {w: {int(h): int(c) for h, c in pd.Series(loc.hour[wind[w]]).value_counts().sort_index().items()} for w in wind}
    Y = np.vstack([df[f'pm25_{s}'].values for s in sites]); M = ~np.isnan(Y); Y0 = np.nan_to_num(Y); T = len(df)
    def coupling(D): return float(np.nanmean([D[hu, og], D[hu, wo]]))
    def control(D): return float(D[og, wo])
    def C(w, wts, f):
        Dh, Dl = dR(Y0, M, cells[w]['high'], wts), dR(Y0, M, cells[w]['low'], wts); return f(Dh) - f(Dl)
    point = {w: {k: dict(n_hours=int(v.sum()), coupling=coupling(dR(Y0, M, v)), control_og_wo=control(dR(Y0, M, v))) for k, v in cells[w].items()} for w in cells}
    thin = min(int((M[hu] & M[j] & cells[w][k]).sum()) for w in ('low', 'high') for k in ('low', 'high') for j in (og, wo))
    rng = np.random.default_rng(seed); nb = int(np.ceil(T / 168)); I, Clow, Chigh, Ictl = [], [], [], []
    for _ in range(draws):
        wts = np.repeat(rng.dirichlet(np.ones(nb)), 168)[:T] * nb
        cl, ch = C('low', wts, coupling), C('high', wts, coupling); Clow.append(cl); Chigh.append(ch); I.append(cl - ch); Ictl.append(C('low', wts, control) - C('high', wts, control))
    def summ(a):
        a = np.array(a, float); a = a[~np.isnan(a)]
        if len(a) == 0: return dict(median=None, q05=None, q95=None, Pr_gt_0=None, grade='TOO-THIN (no finite draws)')
        p = float((a > 0).mean()); g = 'SUPPORTED' if p >= 0.95 else ('CONTRADICTED' if p <= 0.05 else 'UNRESOLVED')
        return dict(median=float(np.median(a)), q05=float(np.quantile(a, .05)), q95=float(np.quantile(a, .95)), Pr_gt_0=p, grade=g, finite_draws=int(len(a)))
    out = dict(dose=dose, dose_note='volume / max(ws_ms, 0.5): dilution 1/U after Venkatram et al. 2013 eq. (1); sigma_v absent so U_e is approximated by ws_ms' if dose != 'volume' else 'observed hourly total volume, both counters, both directions',
               afternoon_hours=int(elig.sum()), wind_tertile_cuts_ms=wq.tolist(), wind_cell_hour_mix=hour_mix, cells=point, min_common_hudson_mainland_hours=thin,
               C_low_wind=summ(Clow), C_high_wind=summ(Chigh), interaction_I=summ(I), negative_control_og_wo_interaction=summ(Ictl), draws=draws, block_hours=168,
               reading_rule='local source <=> C(low wind) > 0 and C(high wind) ~ 0 (I > 0); regional co-movement <=> I ~ 0; control must stay unresolved')
    if thin < 200: out['interaction_I']['grade'] = f"TOO-THIN (min common Hudson-mainland hours in a low/high cell = {thin} < 200)"
    return out
def selftest():
    rng = np.random.default_rng(0); hrs = pd.date_range('2025-03-03', periods=900 * 24, freq='h', tz='America/New_York').tz_convert('UTC'); n = len(hrs); loc = hrs.tz_convert('America/New_York')
    ws = np.clip(rng.gamma(3, 1.2, n), 0.2, None); vol = 150 + 300 * np.exp(-((loc.hour - 17) ** 2) / 12) * (loc.dayofweek < 5) + rng.normal(0, 120, n)
    f = rng.standard_normal(n)
    def panel(local_gain):
        df = pd.DataFrame({'hour_utc': hrs.strftime('%Y-%m-%d %H:%M:%S+00:00'), 'smoke': False, 'ws_ms': ws})
        for s in ('ogeecheeton', 'woodville', 'tybee'): df[f'pm25_{s}'] = f + 0.5 * rng.standard_normal(n)
        low = ws < np.quantile(ws, 1 / 3); df['pm25_hudson'] = f + 0.5 * rng.standard_normal(n) + local_gain * (np.clip(vol, 0, None) / np.clip(ws, 0.5, None)) * low / 100
        return df
    tr = pd.DataFrame({'volume': vol}, index=hrs)
    r1 = analyse(panel(0.4), tr, draws=40); r0 = analyse(panel(0.0), tr, draws=40); r2 = analyse(panel(0.4), tr, dose='dilution', draws=20)
    assert r1['interaction_I']['median'] > 0 and r1['interaction_I']['Pr_gt_0'] > 0.9, r1['interaction_I']
    assert r0['interaction_I']['grade'] == 'UNRESOLVED', r0['interaction_I']
    assert r1['negative_control_og_wo_interaction']['grade'] == 'UNRESOLVED', r1['negative_control_og_wo_interaction']
    assert set(r2['cells']) == {'low', 'mid', 'high'} and all(set(c) == {'low', 'mid', 'high'} for c in r2['cells'].values())
    print(json.dumps(dict(status='SELFTEST_PASSED', signal_I=r1['interaction_I'], null_I=r0['interaction_I'], control=r1['negative_control_og_wo_interaction'], dilution_I=r2['interaction_I'])))
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--panel', default='hh_hourly_v2.csv')
    ap.add_argument('--tada', nargs='+', default=['open_data/000000510107-051-0107.csv', 'open_data/000000510649-051-0649.csv']); ap.add_argument('--out', default='met/HN_tensor_topology_v1/lowwind_afternoon_v1.json'); ap.add_argument('--draws', type=int, default=300)
    a = ap.parse_args()
    if a.selftest: selftest(); sys.exit(0)
    df = pd.read_csv(a.panel); print('panel header:', list(df.columns)[:8], '...'); tr = pd.concat([load_tada(p) for p in a.tada]).groupby(level=0).sum(min_count=1); print('traffic hours:', len(tr), tr.index.min(), tr.index.max())
    res = {d: analyse(df, tr, dose=d, draws=a.draws) for d in ('volume', 'dilution')}
    json.dump(res, open(a.out, 'w'), indent=1)
    for d, r in res.items(): print(d, 'I:', r['interaction_I'], '| C_low:', r['C_low_wind']['median'], 'C_high:', r['C_high_wind']['median'], '| control:', r['negative_control_og_wo_interaction']['grade'], '| thin:', r['min_common_hudson_mainland_hours'])
