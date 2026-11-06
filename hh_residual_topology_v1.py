"""hh_residual_topology_v1.py v1.0.1 -- lane HN, CEAR v1.0.39, 2026-11-06 08:30 CST (09:30 ET). HN-M47 executed: the HN response filtration on the
residuals of the physics-informed joint model (met/HN_physics_joint_v1/residuals*.csv).
v1.0.1 (HN-M65): the 1970-date repair is now resolution-proof. v1.0 used Series.astype('int64') * 1000, which on TL's pandas returned the
microsecond count of a us-resolution series, so x1000 landed in 1970 again and the assertion fired. v1.0.1 computes nanoseconds explicitly as
(t - epoch) / 1 ns, multiplies by 1000, and rebuilds with unit='ns'. If the file already carries real datetimes (v1.0.2 model output,
residuals_U.csv) no repair is applied. The assertion is kept: whole hours, year >= 2020.
Rules (fixed in HN-M47 before the fit): d_R = 1 - Spearman rho on common hours (>= 200) between receptor residual series; mainland merge scale =
second-smallest pairwise distance among hh/og/wv; cells 10-14 h and 15-19 h local weekdays (the HN-M38 contrast); Bayesian bootstrap with
Dirichlet(1,...,1) weights on 168-h blocks, 300 draws; grade by tab:programme. Reading rule: if the afternoon rise of the mainland scale seen in raw
PM2.5 (HN-M38: 0.109 -> 0.153) is absent in the residuals, the dilution-weighted traffic term accounts for it; if present, it does not.
Native run 2026-11-06 00:50 CST on TL's real residuals.csv (sandbox, repaired hours): all hours hu_og 0.270 (8 080 h), hu_wo 0.284 (5 920 h),
og_wo 0.183 (17 558 h); 10-14 weekday mainland scale 0.192; 15-19 weekday 0.287; afternoon - midday +0.092, 90 % (+0.048, +0.142), Pr 1.00,
SUPPORTED. Verdict: PERSISTS -> the physics term does not account for the afternoon decoupling (HN-M47, second branch).
Usage: python hh_residual_topology_v1.py [residuals.csv] [out.json]
"""
import sys, json, numpy as np, pandas as pd
src = sys.argv[1] if len(sys.argv) > 1 else 'met/HN_physics_joint_v1/residuals.csv'; out = sys.argv[2] if len(sys.argv) > 2 else 'met/HN_physics_joint_v1/residual_topology_v1.json'
r = pd.read_csv(src); t = pd.to_datetime(r.hour_utc, utc=True, format='mixed'); repaired = False
if t.max().year < 2000:
    ns = ((t - pd.Timestamp(0, tz='UTC')) / pd.Timedelta(1, 'ns')).round().astype('int64'); t = pd.to_datetime(ns * 1000, unit='ns', utc=True); repaired = True
assert (t.dt.minute == 0).all() and t.min().year >= 2020, (t.min(), t.max())
r['hour_utc'] = t; W = r.pivot_table(index='hour_utc', columns='site', values='resid'); loc = W.index.tz_convert('America/New_York'); W['hod'] = loc.hour.values; W['dow'] = loc.dayofweek.values
pairs = {'hu_og': ('hh', 'og'), 'hu_wo': ('hh', 'wv'), 'og_wo': ('og', 'wv')}
def dR(a, b):
    m = (a.notna() & b.notna()).values
    return (None, int(m.sum())) if m.sum() < 200 else (float(1 - pd.Series(a.values[m]).rank().corr(pd.Series(b.values[m]).rank())), int(m.sum()))
conds = {'all': np.ones(len(W), bool), '10-14 weekday': (W.hod.between(10, 14) & (W.dow < 5)).values, '15-19 weekday': (W.hod.between(15, 19) & (W.dow < 5)).values, '00-05 all days': W.hod.between(0, 5).values}
res = {}
for n, sel in conds.items():
    o = {k: dR(W[a][sel], W[b][sel]) for k, (a, b) in pairs.items()}; d = sorted(v[0] for v in o.values() if v[0] is not None); o['mainland_scale'] = d[1] if len(d) > 1 else None; res[n] = o
rng = np.random.default_rng(3); T = len(W); nb = int(np.ceil(T / 168))
def scale(sel, w):
    vals = []
    for a, b in pairs.values():
        m = (W[a].notna() & W[b].notna()).values & sel
        if m.sum() < 200: continue
        x = pd.Series(W[a].values[m]).rank().values; y = pd.Series(W[b].values[m]).rank().values; ww = w[m] / w[m].sum(); mx, my = (ww * x).sum(), (ww * y).sum()
        vals.append(1 - (ww * (x - mx) * (y - my)).sum() / np.sqrt((ww * (x - mx) ** 2).sum() * (ww * (y - my) ** 2).sum()))
    d = sorted(vals); return d[1] if len(d) > 1 else np.nan
diff = np.array([scale(conds['15-19 weekday'], w) - scale(conds['10-14 weekday'], w) for w in (np.repeat(rng.dirichlet(np.ones(nb)), 168)[:T] * nb for _ in range(300))])
p = float((diff > 0).mean()); bb = dict(median=float(np.median(diff)), q05=float(np.quantile(diff, .05)), q95=float(np.quantile(diff, .95)), Pr_gt_0=p, draws=300, block_hours=168, grade='SUPPORTED' if p >= .95 else ('CONTRADICTED' if p <= .05 else 'UNRESOLVED'))
verdict = 'PERSISTS: physics term does not account for the afternoon decoupling' if bb['grade'] == 'SUPPORTED' else ('ABSENT: physics term accounts for it' if bb['grade'] == 'CONTRADICTED' else 'UNRESOLVED on residuals')
json.dump(dict(source=src, hours_repaired_from_microsecond_asi8=repaired, residual_filtration=res, afternoon_minus_midday_mainland_scale=bb, verdict=verdict, raw_reference='HN-M38 raw PM2.5 mainland scale 10-14 0.109 -> 15-19 0.153'), open(out, 'w'), indent=1)
print(json.dumps(res, indent=1)); print(bb); print(verdict)
