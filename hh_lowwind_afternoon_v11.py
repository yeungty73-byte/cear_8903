"""hh_lowwind_afternoon_v11.py v1.1 -- lane HN, CEAR v1.0.39, 2026-11-05 16:40 CST (17:40 ET). Beside v1.0 (kept). Answers the TOO-THIN verdict of the
v1.0 empirical run (commit a5c4dcf3: 417-427 h per low-wind x volume cell, but only 65-68 common Hudson-mainland hours) with (A) a support audit and
(B) a design ladder whose rungs are fixed here, before any run, in order of least departure from HN-M39:
  D1 tertiles x tertiles, 15-19, weekday, pm25_hudson           (= v1.0; reference)
  D2 halves x halves (wind median; within-hour volume median), 15-19, weekday
  D3 D2 with hours widened to 13-19 (afternoon mixing regime; HN-M38 showed 10-14 vs 15-19 differ, so 13-14 are flagged as a departure)
  D4 D3 with weekend hours admitted (within-hour volume ranking already removes the weekly cycle from the dose; flagged)
  D5 D2 on an alternative Hudson channel (pm25a / pm25b / pm25loc) if its support is larger (flagged: channel change)
Rule L1: the first rung whose minimum common Hudson-mainland hours in every low/high cell is >= 200 is the reported design; higher rungs run as
sensitivity only. Rule L2: the 200 floor is not lowered. Rule L3: the og-wo control and the I statistic are as in v1.0 (W3-W6).
Reading HN-R17 (Snyder et al. 2013, RLINE): minimum effective wind speed sqrt(2) sigma_v with sigma_v = sqrt(0.6 w*^2 + 1.9 u*^2) (Cimorelli et al.
2005 eq. 7 as quoted); if --met supplies hourly ustar,wstar the dilution dose uses U_e = sqrt(2 sigma_v^2 + ws_ms^2) instead of max(ws_ms, 0.5).
Selftest (native 2026-11-05): 700-day fixture with a 55 % Hudson gap and a full pm25a channel -> ladder min-common 122 / 252 / 353 / 500 / 624,
D2 reported, I > 0 recovered on the reported rung.
Usage: python hh_lowwind_afternoon_v11.py --audit [--panel ...] [--tada ...]      -> met/HN_tensor_topology_v1/lowwind_support_audit_v11.json
       python hh_lowwind_afternoon_v11.py --ladder [--met aermet.csv] [--draws 300] -> met/HN_tensor_topology_v1/lowwind_afternoon_v11.json
       python hh_lowwind_afternoon_v11.py --selftest
"""
import sys, json, argparse, numpy as np, pandas as pd
from hh_lowwind_afternoon_v1 import load_tada, dR
SITES = ['hudson', 'ogeecheeton', 'woodville', 'tybee']
def prep(df, traffic, met=None):
    t = pd.to_datetime(df['hour_utc'], utc=True); df = df.set_index(t)
    df['volume'] = traffic['volume'].reindex(df.index).values
    if met is not None:
        m = pd.read_csv(met); m.index = pd.to_datetime(m[m.columns[0]], utc=True); sv = np.sqrt(0.6 * m['wstar'].clip(lower=0) ** 2 + 1.9 * m['ustar'] ** 2)
        df['sigma_v'] = sv.reindex(df.index).values; df['U_e'] = np.sqrt(2 * df['sigma_v'] ** 2 + df['ws_ms'] ** 2)
    return df
def cells_for(df, hours, weekend, channel, split, dose):
    loc = df.index.tz_convert('America/New_York'); hod = pd.Series(loc.hour, index=df.index)
    inwin = (loc.hour >= hours[0]) & (loc.hour <= hours[1]) & ((loc.dayofweek < 5) | weekend)
    X = df['volume'] if dose == 'volume' else (df['volume'] / df['U_e'] if 'U_e' in df else df['volume'] / df['ws_ms'].clip(lower=0.5))
    elig = inwin & X.notna().values & ~df['smoke'].values & df['ws_ms'].notna().values
    q = [1 / 3, 2 / 3] if split == 'tertiles' else [0.5, 0.5]
    wq = df['ws_ms'][elig].quantile(q).values
    wind = {'low': elig & (df['ws_ms'].values <= wq[0]), 'high': elig & (df['ws_ms'].values > wq[1])}
    out = {}
    for w, sel in wind.items():
        rank = X.where(sel).groupby(hod).rank(pct=True).values
        out[w] = {'low': sel & (rank <= q[0]), 'high': sel & (rank > q[1])}
    return out, int(elig.sum()), wq.tolist()
def support(df, cells, channel):
    Y = {s: df[f'{channel}_{s}' if s == 'hudson' else f'pm25_{s}'].values for s in SITES}
    M = {s: ~np.isnan(v) for s, v in Y.items()}
    rep = {}
    for w in cells:
        for k, sel in cells[w].items():
            rep[f'{w}-wind/{k}-volume'] = dict(n_hours=int(sel.sum()), hudson_avail=int((M['hudson'] & sel).sum()), hu_og=int((M['hudson'] & M['ogeecheeton'] & sel).sum()), hu_wo=int((M['hudson'] & M['woodville'] & sel).sum()), og_wo=int((M['ogeecheeton'] & M['woodville'] & sel).sum()))
    thin = min(min(v['hu_og'], v['hu_wo']) for v in rep.values())
    return rep, thin
LADDER = [dict(name='D1', hours=(15, 19), weekend=False, channel='pm25', split='tertiles'), dict(name='D2', hours=(15, 19), weekend=False, channel='pm25', split='halves'),
          dict(name='D3', hours=(13, 19), weekend=False, channel='pm25', split='halves'), dict(name='D4', hours=(13, 19), weekend=True, channel='pm25', split='halves')]
def audit(df):
    loc = df.index.tz_convert('America/New_York'); out = {'ladder': {}, 'hudson_channels': {}, 'hudson_monthly_afternoon_availability': {}}
    for d in LADDER + [dict(name=f'D5-{c}', hours=(15, 19), weekend=False, channel=c, split='halves') for c in ('pm25a', 'pm25b', 'pm25loc') if f'{c}_hudson' in df]:
        c, n, wq = cells_for(df, d['hours'], d['weekend'], d['channel'], d['split'], 'volume'); rep, thin = support(df, c, d['channel'])
        out['ladder'][d['name']] = dict(design={k: (list(v) if isinstance(v, tuple) else v) for k, v in d.items()}, eligible_hours=n, wind_cuts=wq, cells=rep, min_common_hudson_mainland=thin, passes_200=bool(thin >= 200))
    aft = (loc.hour >= 15) & (loc.hour <= 19) & (loc.dayofweek < 5) & df['volume'].notna().values
    for c in ('pm25', 'pm25a', 'pm25b', 'pm25loc'):
        col = f'{c}_hudson'
        if col in df: out['hudson_channels'][c] = int((~np.isnan(df[col].values) & aft).sum())
    s = pd.Series(~np.isnan(df['pm25_hudson'].values) & aft, index=df.index); out['hudson_monthly_afternoon_availability'] = {str(k): int(v) for k, v in s.groupby(s.index.to_period('M')).sum().items()}
    s2 = pd.Series(aft, index=df.index); out['eligible_monthly'] = {str(k): int(v) for k, v in s2.groupby(s2.index.to_period('M')).sum().items()}
    return out
def contrast(df, cells, channel, draws, seed=11):
    Y = np.vstack([df[f'{channel}_{s}' if s == 'hudson' else f'pm25_{s}'].values for s in SITES]); M = ~np.isnan(Y); Y0 = np.nan_to_num(Y); T = len(df); hu, og, wo = 0, 1, 2
    coupling = lambda D: float(np.nanmean([D[hu, og], D[hu, wo]])); control = lambda D: float(D[og, wo])
    def C(w, wts, f): return f(dR(Y0, M, cells[w]['high'], wts)) - f(dR(Y0, M, cells[w]['low'], wts))
    rng = np.random.default_rng(seed); nb = int(np.ceil(T / 168)); I, Ic, Cl, Ch = [], [], [], []
    for _ in range(draws):
        wts = np.repeat(rng.dirichlet(np.ones(nb)), 168)[:T] * nb; cl, ch = C('low', wts, coupling), C('high', wts, coupling)
        Cl.append(cl); Ch.append(ch); I.append(cl - ch); Ic.append(C('low', wts, control) - C('high', wts, control))
    def summ(a):
        a = np.array(a, float); a = a[~np.isnan(a)]
        if not len(a): return dict(grade='TOO-THIN (no finite draws)')
        p = float((a > 0).mean()); return dict(median=float(np.median(a)), q05=float(np.quantile(a, .05)), q95=float(np.quantile(a, .95)), Pr_gt_0=p, grade='SUPPORTED' if p >= 0.95 else ('CONTRADICTED' if p <= 0.05 else 'UNRESOLVED'), finite_draws=int(len(a)))
    return dict(C_low_wind=summ(Cl), C_high_wind=summ(Ch), interaction_I=summ(I), negative_control_og_wo_interaction=summ(Ic))
def ladder(df, draws):
    res = {'rule': 'L1 first rung with min common Hudson-mainland hours >= 200 in every low/high cell is REPORTED; later rungs SENSITIVITY; L2 floor not lowered', 'rungs': {}}; reported = None
    for d in LADDER:
        for dose in ('volume', 'dilution'):
            c, n, wq = cells_for(df, d['hours'], d['weekend'], d['channel'], d['split'], dose); rep, thin = support(df, c, d['channel'])
            r = dict(design=dict(d, hours=list(d['hours'])), dose=dose, eligible_hours=n, wind_cuts=wq, support=rep, min_common=thin, departures=[x for x, f in (('hours 13-19', d['hours'][0] < 15), ('weekend admitted', d['weekend']), ('halves', d['split'] == 'halves')) if f])
            if thin >= 200:
                r.update(contrast(df, c, d['channel'], draws)); r['role'] = 'REPORTED' if reported is None else 'SENSITIVITY'
                if reported is None and dose == 'volume': reported = d['name']
            else: r['role'] = f'TOO-THIN ({thin} < 200); not run'
            res['rungs'][f"{d['name']}/{dose}"] = r
    res['reported_design'] = reported; return res
def selftest():
    rng = np.random.default_rng(1); hrs = pd.date_range('2025-01-06', periods=700 * 24, freq='h', tz='America/New_York').tz_convert('UTC'); n = len(hrs); loc = hrs.tz_convert('America/New_York')
    ws = np.clip(rng.gamma(3, 1.2, n), 0.2, None); vol = 150 + 300 * np.exp(-((loc.hour - 17) ** 2) / 12) + rng.normal(0, 120, n); f = rng.standard_normal(n)
    df = pd.DataFrame({'hour_utc': hrs.strftime('%Y-%m-%d %H:%M:%S+00:00'), 'smoke': False, 'ws_ms': ws})
    for s in ('ogeecheeton', 'woodville', 'tybee'): df[f'pm25_{s}'] = f + 0.5 * rng.standard_normal(n)
    low = ws < np.quantile(ws, 0.5); hud = f + 0.5 * rng.standard_normal(n) + 0.4 * (np.clip(vol, 0, None) / np.clip(ws, 0.5, None)) * low / 100
    gap = rng.random(n) < 0.55; df['pm25_hudson'] = np.where(gap, np.nan, hud); df['pm25a_hudson'] = hud   # thin canonical channel, full alternative channel
    d = prep(df, pd.DataFrame({'volume': vol}, index=hrs)); a = audit(d)
    assert a['ladder']['D1']['min_common_hudson_mainland'] < a['ladder']['D2']['min_common_hudson_mainland'] <= a['ladder']['D3']['min_common_hudson_mainland'], a['ladder']
    assert a['ladder']['D5-pm25a']['min_common_hudson_mainland'] > a['ladder']['D2']['min_common_hudson_mainland']
    L = ladder(d, 15); assert L['reported_design'] is not None and any('REPORTED' == r['role'] for r in L['rungs'].values()), L['reported_design']
    rep = [r for r in L['rungs'].values() if r['role'] == 'REPORTED'][0]; assert rep['interaction_I']['median'] > 0, rep['interaction_I']
    print(json.dumps(dict(status='SELFTEST_PASSED', ladder_min_common={k: v['min_common_hudson_mainland'] for k, v in a['ladder'].items()}, reported=L['reported_design'], I=rep['interaction_I'])))
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--audit', action='store_true'); ap.add_argument('--ladder', action='store_true')
    ap.add_argument('--panel', default='hh_hourly_v2.csv'); ap.add_argument('--tada', nargs='+', default=['open_data/000000510107-051-0107.csv', 'open_data/000000510649-051-0649.csv']); ap.add_argument('--met', default=None); ap.add_argument('--draws', type=int, default=300)
    a = ap.parse_args()
    if a.selftest: selftest(); sys.exit(0)
    df = pd.read_csv(a.panel); print('panel header:', list(df.columns)[:8], '...'); tr = pd.concat([load_tada(p) for p in a.tada]).groupby(level=0).sum(min_count=1); d = prep(df, tr, a.met)
    if a.audit: out = audit(d); json.dump(out, open('met/HN_tensor_topology_v1/lowwind_support_audit_v11.json', 'w'), indent=1); print(json.dumps({k: (v['min_common_hudson_mainland'], v['passes_200']) for k, v in out['ladder'].items()})); print('hudson channels (afternoon weekday hours with traffic):', out['hudson_channels'])
    if a.ladder: out = ladder(d, a.draws); json.dump(out, open('met/HN_tensor_topology_v1/lowwind_afternoon_v11.json', 'w'), indent=1); print('reported:', out['reported_design']); [print(k, r['role'], r.get('interaction_I'), '| control', (r.get('negative_control_og_wo_interaction') or {}).get('grade')) for k, r in out['rungs'].items()]
