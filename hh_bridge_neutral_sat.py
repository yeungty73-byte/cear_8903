#!/usr/bin/env python
r"""hh_bridge_neutral_sat.py v0.1 (2026-10-15, CEAR v1.0.25) -- the second remedy for the register row `neutral-slice linearity in X'.
hh_bridge_neutral_log.py v0.1 found the neutral-slice response linear on log10 X only at wv (decile-slope ratio 1.43; og 0.11, hh -1.23), so at
og and hh the relation is not a power law either, and METHOD_NOTES CL pre-registered the kernel's own saturation form as the next scale:
  x = X / (X + X_half),
with X_half chosen on a log-spaced grid of X quantiles (5th to 95th) by least squares of excess on x within the slice, the same tercile rule and
day-block bootstrap through hh_bridge_neutral.analyse, and the decile pass rule applied on x (lower-five / upper-five decile slopes within a
factor of two).  Imports hh_bridge_neutral_log.build for the slice and X exactly as the log tool does.  If x passes at og where log10 X failed,
the og response saturates and X_half is the dose at which it does; if x fails too, no monotone one-parameter rescaling linearises the slice and
the open term is the kernel's form rather than its scale -- that branch is stated, not fitted.
Outputs: met/hh_bridge_neutral_sat_v1.csv, met/hh_bridge_neutral_sat_summary_v1.csv (site, X_half, grid R^2, slope per unit x, interval,
decile slopes, linear_on_sat, tercile ratio, verdict).  Usage: python hh_bridge_neutral_sat.py [--umin 5] [--z0 0.3] [--B 400]   --selftest"""
import os, argparse, numpy as np, pandas as pd
def fit_xhalf(X, y, qlo=0.05, qhi=0.95, n=25):
    grid = np.exp(np.linspace(np.log(np.quantile(X, qlo) + 1e-9), np.log(np.quantile(X, qhi) + 1e-9), n)); best = None
    for xh in grid:
        x = X / (X + xh); A = np.c_[np.ones_like(x), x]; b, res, *_ = np.linalg.lstsq(A, y, rcond=None)
        r2 = 1 - np.sum((y - A @ b) ** 2) / np.sum((y - y.mean()) ** 2)
        if best is None or r2 > best[1]: best = (float(xh), float(r2), float(b[1]))
    return best
def decile_check(x, y):
    d = pd.DataFrame(dict(x=x, y=y)); d["dec"] = pd.qcut(d.x, 10, labels=False, duplicates="drop"); g = d.groupby("dec").agg(x=("x", "median"), y=("y", "mean"))
    lo = np.polyfit(g.x.values[:5], g.y.values[:5], 1)[0]; hi = np.polyfit(g.x.values[-5:], g.y.values[-5:], 1)[0]
    return float(lo), float(hi), (float(hi / lo) if lo else np.nan), bool(lo and 0.5 <= hi / lo <= 2.0)
def main(a):
    import hh_bridge_neutral_log as LG
    h, lxcols, z0k, N, Bst = LG.build(a); xcols = {}; rows = []
    neu = (h.pg_class == 4) & (h.ws_ms >= a.umin) & (~h.smoke.astype(bool)) & (~h.calm.fillna(True).astype(bool))
    for s in Bst.SITES:
        X = h[f"X_{s}"]; y = h[Bst.EXC[s]]; m = neu & X.notna() & y.notna()
        xh, r2, b = fit_xhalf(X[m].values, y[m].values); h[f"SX_{s}"] = X / (X + xh); xcols[s] = f"SX_{s}"
        lo, hi, ratio, ok = decile_check(h.loc[m, f"SX_{s}"].values, y[m].values)
        rows.append(dict(site=s, X_half=xh, grid_r2=round(r2, 4), ls_slope=round(b, 3), dec_slope_lo_sat=round(lo, 3), dec_slope_hi_sat=round(hi, 3), ratio_sat=round(ratio, 2), linear_on_sat=ok, n=int(m.sum())))
    D = pd.DataFrame(rows)
    allc = pd.read_csv("met/hh_bridge_stability_slopes_v1.csv") if os.path.exists("met/hh_bridge_stability_slopes_v1.csv") else None
    T, S = N.analyse(h, list(Bst.SITES), Bst.EXC, xcols, a.umin, z0k, a.B, allc); S = S.merge(D, on="site", how="left"); S["scale"] = "X/(X+X_half)"; T["scale"] = "saturation"
    os.makedirs("met", exist_ok=True); T.to_csv("met/hh_bridge_neutral_sat_v1.csv", index=False); S.to_csv("met/hh_bridge_neutral_sat_summary_v1.csv", index=False)
    print(f"neutral slice on X/(X+X_half): Turner D, ws >= {a.umin}, z0 = {z0k}; slope in ug/m3 per unit of the saturating index"); print(T.to_string(index=False)); print(S.to_string(index=False))
def selftest():
    rng = np.random.default_rng(7); n = 4000; X = rng.gamma(1.2, 0.01, n); y = 2.0 * X / (X + 0.004) + rng.normal(0, 0.3, n)
    xh, r2, b = fit_xhalf(X, y); lo, hi, ratio, ok = decile_check(X / (X + xh), y)
    assert 0.002 < xh < 0.008 and 1.5 < b < 2.5 and ok, (xh, b, ratio)
    lo2, hi2, ratio2, ok2 = decile_check(X / (X + 0.5), 2.0 * np.log10(X + 1e-4) + rng.normal(0, 0.3, n)); assert not ok2, ratio2
    print(f"selftest ok: X_half {xh:.4f} (planted 0.004), slope {b:.2f} (planted 2.0), decile ratio {ratio:.2f}; log response on a wrong X_half -> ratio {ratio2:.2f}, fails")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--umin", type=float, default=5.0); ap.add_argument("--z0", type=float, default=0.0); ap.add_argument("--B", type=int, default=400); ap.add_argument("--x0", type=float, default=1e-4); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
