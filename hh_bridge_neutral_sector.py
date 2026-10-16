#!/usr/bin/env python
r"""hh_bridge_neutral_sector.py v0.1 (2026-10-15, CEAR v1.0.25) -- is the og neutral-slice relation a dose or an indicator?
hh_bridge_neutral_sat.py v0.1 passed og's decile rule only with X_half at the grid floor (1.3e-4 against a slice median near 3e-3): nine of
ten deciles sit at x > 0.75 and their means show no trend, while the lowest decile alone is 0.67 ug/m3 below the rest.  That is the shape of
an indicator -- the kernel places near-zero dose when the wind is off the two roads, so X near zero is a direction, not a volume.  Test,
fixed before the run (METHOD_NOTES CS): split the slice at the lowest-decile boundary q10 of X; (a) the difference in mean excess between
X > q10 and X <= q10, day-block bootstrap (B draws, blocks = calendar days); (b) within X > q10, the slope of excess on log10 X, same
bootstrap.  Verdict: INDICATOR if (a) excludes zero and (b) covers zero; DOSE if (b) excludes zero; NEITHER otherwise.  wv is run as the
control -- its log and saturation fits were linear, so (b) should exclude zero there.  Imports hh_bridge_neutral_log.build for the slice.
Outputs: met/hh_bridge_neutral_sector_v1.csv.   Usage: python hh_bridge_neutral_sector.py [--umin 5] [--z0 0.3] [--B 400]   --selftest"""
import os, argparse, numpy as np, pandas as pd
def dayblock_boot(day, stat, B, seed=3):
    rng = np.random.default_rng(seed); days = np.unique(day); out = []
    for _ in range(B):
        pick = rng.choice(days, len(days)); idx = np.concatenate([np.flatnonzero(day == d) for d in pick]); out.append(stat(idx))
    out = np.array(out, float); out = out[np.isfinite(out)]; return float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))
def analyse_site(day, X, y, B, x0=1e-4):
    q10 = np.quantile(X, 0.10); hi = X > q10; lx = np.log10(X + x0)
    diff = lambda idx: y[idx][hi[idx]].mean() - y[idx][~hi[idx]].mean() if (~hi[idx]).sum() > 20 and hi[idx].sum() > 20 else np.nan
    def slope(idx):
        m = hi[idx]; a, b = lx[idx][m], y[idx][m]
        return np.polyfit(a, b, 1)[0] if len(a) > 50 else np.nan
    d = diff(np.arange(len(y))); dlo, dhi = dayblock_boot(day, diff, B); s = slope(np.arange(len(y))); slo, shi = dayblock_boot(day, slope, B, seed=4)
    ind = (dlo > 0 or dhi < 0); dose = (slo > 0 or shi < 0)
    return dict(q10=q10, n_low=int((~hi).sum()), n_high=int(hi.sum()), diff=round(d, 3), diff_lo=round(dlo, 3), diff_hi=round(dhi, 3),
                slope_within=round(s, 3), slope_lo=round(slo, 3), slope_hi=round(shi, 3), verdict=("DOSE" if dose else ("INDICATOR" if ind else "NEITHER")))
def main(a):
    import hh_bridge_neutral_log as LG
    h, _, z0k, N, Bst = LG.build(a); rows = []
    neu = (h.pg_class == 4) & (h.ws_ms >= a.umin) & (~h.smoke.astype(bool)) & (~h.calm.fillna(True).astype(bool))
    day = h.hour_utc.dt.tz_convert("America/New_York").dt.date.astype(str).values
    for s in Bst.SITES:
        X = h[f"X_{s}"].values; y = h[Bst.EXC[s]].values; m = (neu & np.isfinite(X) & np.isfinite(y)).values
        r = analyse_site(day[m], X[m], y[m], a.B); r.update(site=s, n=int(m.sum())); rows.append(r)
    R = pd.DataFrame(rows)[["site", "n", "q10", "n_low", "n_high", "diff", "diff_lo", "diff_hi", "slope_within", "slope_lo", "slope_hi", "verdict"]]
    os.makedirs("met", exist_ok=True); R.to_csv("met/hh_bridge_neutral_sector_v1.csv", index=False)
    print(f"neutral slice, Turner D, ws >= {a.umin}, z0 = {z0k}: indicator (X > q10) difference in ug/m3; within-exposed slope per decade"); print(R.to_string(index=False))
def selftest():
    rng = np.random.default_rng(9); n = 4000; day = np.repeat(np.arange(n // 24 + 1), 24)[:n]; X = rng.gamma(1.2, 0.01, n)
    y_ind = np.where(X > np.quantile(X, 0.10), 0.0, -0.7) + rng.normal(0, 0.4, n); y_dose = 0.8 * np.log10(X + 1e-4) + rng.normal(0, 0.4, n)
    r1 = analyse_site(day, X, y_ind, 150); r2 = analyse_site(day, X, y_dose, 150)
    assert r1["verdict"] == "INDICATOR" and r2["verdict"] == "DOSE", (r1, r2); print("selftest ok:", r1["verdict"], r1["diff"], "|", r2["verdict"], r2["slope_within"])
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--umin", type=float, default=5.0); ap.add_argument("--z0", type=float, default=0.0); ap.add_argument("--B", type=int, default=400); ap.add_argument("--x0", type=float, default=1e-4); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
