#!/usr/bin/env python
"""hh_network_shift.py v0.1.6 (log-grid Jacobian in the tau conditional, SBC-calibrated) (stationary bootstrap se, Politis-Romano 1994) (week-block bootstrap se) (assumption check: QQ slope, tails, lag-2 ACF) (classification guard) (2026-10-15, CEAR v1.0.24) -- the whole Drakewell network, not four stations: did heavy weekday volume move
after tau, station by station, with partial pooling? Input: met/drakewell_weekly_v1.csv (hh_drakewell_compact.py). For each station s and
each baseline b in {ctrl25, pre26, summer24}, y_sb = log(mean weekly heavy, post26) - log(mean weekly heavy, b), with sampling variance
v_sb from the weekly log-series, AR(1)-inflated: v = (s_post^2/n_post + s_b^2/n_b) (1+rho)/(1-rho), rho pooled across stations -- the
one-week block the tab:screen battery found too short is handled by the inflation rather than by a block. Model: y_sb ~ N(theta_s, v_sb),
theta_s ~ N(mu_b, tau_b^2); Gibbs with flat prior on mu and half-Cauchy(0.25) on tau (the scale prior of C10), 4000 draws after 1000 burn,
numpy only. v0.1.1 joins met/drakewell_station_geometry_v1.csv (class, km_terminal, description) and prints the class table.
Outputs: met/hh_network_shift_v1.csv (station x baseline: y, se, posterior mean, 95% interval, P(theta>0), shrinkage weight, class),
met/hh_network_shift_pooled_v1.csv (baseline: mu, tau posterior summaries, share of stations with P>0.95 or <0.05). Stations with fewer than
--minweeks weeks in either window are listed but not modelled. Reading rule: METHOD_NOTES BR.
Usage: python hh_network_shift.py [--minweeks 4] [--geometry met/drakewell_station_geometry_v1.csv]    python hh_network_shift.py --selftest
"""
import os, argparse, numpy as np, pandas as pd
BASES = ("ctrl25", "pre26", "summer24")
def ar1(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 4 or np.std(x) == 0: return 0.0
    x = x - x.mean(); return float(np.clip(np.sum(x[1:] * x[:-1]) / np.sum(x * x), 0, 0.9))
def assumption_check(Wk, minweeks):
    """v0.1.3: normality and dependence of the weekly log-heavy series per station x window."""
    from math import erf, sqrt
    W = Wk[(Wk.weekdays_n >= 3) & (Wk.heavy > 0)].copy(); W["ly"] = np.log(W.heavy / W.weekdays_n); rows = []
    for (st, w), g in W.groupby(["station", "window"]):
        x = g.sort_values("iso_week").ly.values
        if len(x) < max(minweeks, 6): continue
        z = (x - x.mean()) / (x.std(ddof=1) + 1e-12); zs = np.sort(z); n = len(z)
        p = (np.arange(1, n + 1) - 0.5) / n; q = np.sqrt(2) * np.array([_erfinv(2 * pi - 1) for pi in p])
        slope = float(np.polyfit(q, zs, 1)[0]); tail = float((np.abs(z) > 2.5).mean()); zc = z - z.mean()
        r1 = float(np.sum(zc[1:] * zc[:-1]) / np.sum(zc * zc)); r2 = float(np.sum(zc[2:] * zc[:-2]) / np.sum(zc * zc))
        rows.append(dict(station=st, window=w, n_weeks=n, qq_slope=round(slope, 2), share_abs_z_gt_2p5=round(tail, 3), acf1=round(r1, 2), acf2=round(r2, 2),
                         flag_normal=bool(slope < 0.85 or slope > 1.15 or tail > 0.05), flag_lag2=bool(r2 > 0.2)))
    A = pd.DataFrame(rows); os.makedirs("met", exist_ok=True); A.to_csv("met/hh_network_shift_assump_v1.csv", index=False)
    if len(A): print(f"assumption check: {len(A)} station-windows; QQ slope outside [0.85, 1.15] or tail > 5%: {int(A.flag_normal.sum())}; lag-2 ACF > 0.2: {int(A.flag_lag2.sum())}; median QQ slope {A.qq_slope.median():.2f}, median acf1 {A.acf1.median():.2f}, median acf2 {A.acf2.median():.2f}")
    return A
def _erfinv(y):
    """Giles 2012 single-precision-grade inverse erf; adequate for QQ quantiles."""
    y = min(max(y, -0.999999), 0.999999); w = -np.log((1.0 - y) * (1.0 + y))
    if w < 5.0:
        w -= 2.5; p = 2.81022636e-08
        for c in (3.43273939e-07, -3.5233877e-06, -4.39150654e-06, 0.00021858087, -0.00125372503, -0.00417768164, 0.246640727, 1.50140941): p = c + p * w
    else:
        w = np.sqrt(w) - 3.0; p = -0.000200214257
        for c in (0.000100950558, 0.00134934322, -0.00367342844, 0.00573950773, -0.0076224613, 0.00943887047, 1.00167406, 2.83297682): p = c + p * w
    return p * y
def sb_var(x, p=1.0 / 3.0, B=600, seed=11):
    """v0.1.5: stationary bootstrap (Politis & Romano 1994) variance of the mean: geometric block lengths with mean 1/p, circular wrap."""
    x = np.asarray(x, float); n = len(x); rng = np.random.default_rng(seed)
    if n < 4: return float(np.var(x, ddof=1) / max(n, 1))
    out = []
    for _ in range(B):
        idx = []; i = int(rng.integers(n))
        while len(idx) < n:
            idx.append(i); i = int(rng.integers(n)) if rng.random() < p else (i + 1) % n
        out.append(x[idx].mean())
    return float(np.var(out, ddof=1))
def mbb_var(x, block=3, B=600, seed=11):
    """v0.1.4: moving-block bootstrap variance of the mean of a short weekly series (blocks of `block` consecutive weeks)."""
    x = np.asarray(x, float); n = len(x); rng = np.random.default_rng(seed)
    if n < block + 1: return float(np.var(x, ddof=1) / n)
    nb = int(np.ceil(n / block)); starts = np.arange(0, n - block + 1); out = []
    for _ in range(B):
        ix = np.concatenate([np.arange(s, s + block) for s in rng.choice(starts, nb)])[:n]; out.append(x[ix].mean())
    return float(np.var(out, ddof=1))
def contrasts(Wk, minweeks):
    Wk = Wk[(Wk.weekdays_n >= 3) & (Wk.heavy > 0)].copy(); Wk["ly"] = np.log(Wk.heavy / Wk.weekdays_n)
    rows = []
    rho = np.nanmean([ar1(g.sort_values("iso_week").ly) for _, g in Wk.groupby(["station", "window"]) if len(g) >= 6] or [0.0])
    for st, g in Wk.groupby("station"):
        P = g[g.window == "post26"].ly
        for b in BASES:
            Bb = g[g.window == b].ly
            if len(P) < minweeks or len(Bb) < minweeks: rows.append(dict(station=st, baseline=b, n_post=len(P), n_base=len(Bb), y=np.nan, se=np.nan)); continue
            v_ar1 = (P.var(ddof=1) / len(P) + Bb.var(ddof=1) / len(Bb)) * (1 + rho) / (1 - rho)
            v = sb_var(P.sort_index().values) + sb_var(Bb.sort_index().values)   # v0.1.5: stationary bootstrap (geometric blocks, mean 3 weeks, circular)
            if st == sorted(Wk.station.unique())[0] and b == BASES[0]: print(f"  se basis: stationary bootstrap (geometric blocks, mean 3 weeks); AR(1)-inflated se would be {np.sqrt(v_ar1):.3f} vs block {np.sqrt(v):.3f} at {st}/{b}")
            rows.append(dict(station=st, baseline=b, n_post=len(P), n_base=len(Bb), y=float(P.mean() - Bb.mean()), se=float(np.sqrt(max(v, 1e-6)))))
    return pd.DataFrame(rows), rho
def gibbs(y, se, draws=4000, burn=1000, scale=0.25, seed=0):
    rng = np.random.default_rng(seed); n = len(y); v = se ** 2; th = y.copy(); mu = y.mean(); tau2 = max(np.var(y) - v.mean(), 0.01); out = []
    grid = np.exp(np.linspace(np.log(1e-3), np.log(3.0), 400))
    for it in range(draws + burn):
        pv = 1 / (1 / v + 1 / tau2); th = rng.normal(pv * (y / v + mu / tau2), np.sqrt(pv))
        mu = rng.normal(th.mean(), np.sqrt(tau2 / n))
        ss = np.sum((th - mu) ** 2); lp = -n * np.log(grid) - ss / (2 * grid ** 2) + np.log(1 / (1 + (grid / scale) ** 2)) + np.log(grid)  # v0.1.6: log-grid Jacobian (hh_sbc_pool.py)
        p = np.exp(lp - lp.max()); tau2 = float(rng.choice(grid, p=p / p.sum())) ** 2
        if it >= burn: out.append(np.r_[th, mu, np.sqrt(tau2)])
    return np.array(out)
def run(C, draws=4000, burn=1000, seed=0):
    res, pooled = [], []
    for b in BASES:
        d = C[(C.baseline == b) & C.y.notna()].reset_index(drop=True)
        if len(d) < 3: continue
        S = gibbs(d.y.values, d.se.values, draws, burn, seed=seed); n = len(d); TH = S[:, :n]; MU = S[:, n]; TAU = S[:, n + 1]
        for i, r in d.iterrows():
            w = float(np.mean(TAU ** 2 / (TAU ** 2 + r.se ** 2)))
            res.append(dict(station=r.station, baseline=b, n_post=r.n_post, n_base=r.n_base, y=round(r.y, 3), se=round(r.se, 3), post_mean=round(float(TH[:, i].mean()), 3),
                            lo=round(float(np.percentile(TH[:, i], 2.5)), 3), hi=round(float(np.percentile(TH[:, i], 97.5)), 3), p_gt0=round(float((TH[:, i] > 0).mean()), 3), shrink_weight=round(w, 2)))
        pg = np.array([(TH[:, i] > 0).mean() for i in range(n)])
        pooled.append(dict(baseline=b, n_stations=n, mu=round(float(MU.mean()), 3), mu_lo=round(float(np.percentile(MU, 2.5)), 3), mu_hi=round(float(np.percentile(MU, 97.5)), 3),
                           tau=round(float(np.median(TAU)), 3), tau_lo=round(float(np.percentile(TAU, 2.5)), 3), tau_hi=round(float(np.percentile(TAU, 97.5)), 3),
                           share_up=round(float((pg > 0.95).mean()), 2), share_down=round(float((pg < 0.05).mean()), 2)))
    return pd.DataFrame(res), pd.DataFrame(pooled)
def main(a):
    Wk = pd.read_csv("met/drakewell_weekly_v1.csv", dtype={"station": str})
    if os.path.exists("met/drakewell_inventory_v1.csv"):
        I = pd.read_csv("met/drakewell_inventory_v1.csv", dtype={"station": str}); bad = sorted(I[I.heavy_share_all.fillna(0) < a.minheavy].station)
        print(f"classification guard: heavy share < {a.minheavy} -> excluded {bad}"); Wk = Wk[~Wk.station.isin(bad)]
    assumption_check(Wk, a.minweeks)
    C, rho = contrasts(Wk, a.minweeks); R, Pq = run(C)
    print(f"pooled weekly AR(1) rho = {rho:.2f}; stations modelled per baseline: {R.groupby('baseline').size().to_dict() if len(R) else {}}; not modelled: {sorted(set(C[C.y.isna()].station))}")
    print(Pq.to_string(index=False))
    if len(R) and os.path.exists(a.geometry):
        G = pd.read_csv(a.geometry, dtype={"station": str})[["station", "class", "km_terminal", "description"]]; R = R.merge(G, on="station", how="left")
        print("by class (posterior means / stations):"); print(R.pivot_table(index="class", columns="baseline", values="post_mean", aggfunc=["mean", "count"]).round(3).to_string())
    os.makedirs("met", exist_ok=True); R.to_csv("met/hh_network_shift_v1.csv", index=False); Pq.to_csv("met/hh_network_shift_pooled_v1.csv", index=False)
    if len(R): print(R.sort_values(["baseline", "post_mean"]).drop(columns=["description"], errors="ignore").to_string(index=False))
def selftest():
    rng = np.random.default_rng(5); rows = []; truth = {}
    for k in range(12):
        st = f"5100{k:02d}"; th = 0.30 if k < 3 else (-0.15 if k < 6 else 0.0); truth[st] = th
        for w, base in (("ctrl25", 5.0), ("pre26", 5.05), ("summer24", 4.95), ("post26", 5.0 + th)):
            for i in range(11): rows.append(dict(station=st, iso_week=f"w{i}", window=w, weekdays_n=5, heavy=float(np.exp(base + rng.normal(0, 0.08)) * 5), total=1.0, heavy_share=0.5))
    for i in range(2): rows.append(dict(station="519999", iso_week=f"w{i}", window="post26", weekdays_n=5, heavy=100.0, total=1.0, heavy_share=0.5))
    C, rho = contrasts(pd.DataFrame(rows), 4); R, Pq = run(C, draws=1500, burn=500)
    assert "519999" in set(C[C.y.isna()].station) and "519999" not in set(R.station), "thin station should be listed, not modelled"
    r = R[R.baseline == "ctrl25"].set_index("station")
    assert all(r.loc[s, "p_gt0"] > 0.95 for s in list(truth)[:3]) and all(r.loc[s, "p_gt0"] < 0.1 for s in list(truth)[3:6]), r[["post_mean", "p_gt0"]]
    assert all(abs(r.loc[s, "post_mean"] - truth[s]) < 0.08 for s in truth), r.post_mean
    p = Pq.set_index("baseline").loc["ctrl25"]; assert 0.10 < p.tau < 0.35 and p.mu_lo < 0.0 < p.mu_hi + 0.1, p.to_dict()
    print("selftest ok (v0.1.1):", p.to_dict())
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--minweeks", type=int, default=4); ap.add_argument("--minheavy", type=float, default=0.02); ap.add_argument("--geometry", default="met/drakewell_station_geometry_v1.csv"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
