#!/usr/bin/env python3
"""hh_dlm_t_exact.py v1 -- Student-t refit on hh_sensitivity.py's exact daily DLM inputs.

This is the C2 completion script. It imports the exact design() and OPEN from hh_sensitivity.py,
recreates run_dlm() line-for-line through g, dh and vh, and fits the same local-level state model
with both the existing Gaussian likelihood and Student-t observation likelihoods (nu = 3,4,6).

The Gaussian rows must reproduce the daily input series used by hh_sensitivity.py; comparison of
Gaussian and t paths in this output is therefore exact, unlike the earlier full-sample FWL check.
Outputs: hh_dlm_t_exact_v1.csv, hh_dlm_t_exact_paths_v1.csv
Usage: python hh_dlm_t_exact.py [--nu 3,4,6] [--iterations 30]
"""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import hh_model as HM
import hh_sensitivity as HS

ROOT = Path(__file__).resolve().parent
OPEN = pd.Timestamp(HS.OPEN)
GRID = 10 ** np.linspace(-5, 1, 61)


def kalman_t(dh, vh, q, weights=None):
    n = len(dh); w = np.ones(n) if weights is None else weights
    a, P, ll = 0.0, 1e4, 0.0
    af, Pf, ap, Pp = (np.zeros(n) for _ in range(4))
    for t in range(n):
        a_p, P_p = a, P + q; ap[t], Pp[t] = a_p, P_p
        F = P_p + vh[t] / w[t]; v = dh[t] - a_p; K = P_p / F
        a, P = a_p + K * v, P_p - K * P_p; af[t], Pf[t] = a, P
        if t: ll += -0.5 * (np.log(2 * np.pi * F) + v * v / F)
    asm, Psm = af.copy(), Pf.copy()
    for t in range(n - 2, -1, -1):
        J = Pf[t] / Pp[t + 1]
        asm[t] = af[t] + J * (asm[t + 1] - ap[t + 1])
        Psm[t] = Pf[t] + J * J * (Psm[t + 1] - Pp[t + 1])
    return ll, asm, Psm


def fit_q(dh, vh, w=None):
    ll = [kalman_t(dh, vh, q, w)[0] for q in GRID]
    return float(GRID[int(np.argmax(ll))])


def fit_student_t(dh, vh, nu, iterations):
    w = np.ones(len(dh))
    for _ in range(iterations):
        q = fit_q(dh, vh, w); ll, sm, Ps = kalman_t(dh, vh, q, w)
        r2 = (dh - sm) ** 2 / (vh + Ps)
        nw = (nu + 1) / (nu + r2)
        if np.max(np.abs(nw - w)) < 1e-6:
            w = nw; break
        w = nw
    q = fit_q(dh, vh, w); ll, sm, Ps = kalman_t(dh, vh, q, w)
    return q, ll, sm, Ps, w


def weekly(dates, sm, Ps):
    d = pd.to_datetime(dates); out = {}
    for name, lo, hi in (("wk1", 0, 7), ("wk2_4", 7, 28), ("wk5_8", 28, 56), ("wk9_11", 56, 80)):
        m = (d >= OPEN + pd.Timedelta(days=lo)) & (d < OPEN + pd.Timedelta(days=hi))
        out[name] = float(np.mean(sm[m])) if m.any() else np.nan
        out[name + "_se"] = float(np.sqrt(np.mean(Ps[m]))) if m.any() else np.nan
    return out


def inputs_exact(H, site, xi):
    d, y, X, cols, port = HS.design(H, site, xi)
    k = cols.index("portXpost")
    Z = np.delete(X, k, axis=1); Pz = np.linalg.pinv(Z.T @ Z) @ Z.T
    ry, rp = y - Z @ (Pz @ y), X[:, k] - Z @ (Pz @ X[:, k])
    dates = pd.to_datetime(np.asarray(d.date))
    g = pd.DataFrame({"xy": ry * rp, "xx": rp * rp, "d": dates}).groupby("d").sum()
    g = g[(g.index >= OPEN) & (g.xx > 0.5)]
    if len(g) < 10: raise ValueError(f"{site}/{xi}: fewer than ten post-opening daily inputs")
    return g.index.values, (g.xy / g.xx).values, (ry.var() / g.xx).values


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--nu", default="3,4,6"); ap.add_argument("--iterations", type=int, default=30)
    a = ap.parse_args(); nus = [float(x) for x in a.nu.split(",")]
    H = HM.load(); rows, paths = [], []
    for site in HS.HH:
        for xi in ("none", "tybee", "loo"):
            dates, dh, vh = inputs_exact(H, site, xi)
            q = fit_q(dh, vh); ll, sm, Ps = kalman_t(dh, vh, q)
            rows.append(dict(site=site, xi=xi, model="gaussian_exact", nu=np.inf, days=len(dh), q_sqrt=np.sqrt(q), q_at_floor=q <= GRID[0] * 1.01, q_at_ceiling=q >= GRID[-1] * .999, frac_downweighted=0.0, pseudo_ll=ll, **weekly(dates, sm, Ps)))
            paths.append(pd.DataFrame(dict(date=dates, site=site, xi=xi, model="gaussian_exact", nu=np.inf, delta_hat=dh, delta_sm=sm, se_sm=np.sqrt(Ps), weight=1.0)))
            for nu in nus:
                q, ll, sm, Ps, w = fit_student_t(dh, vh, nu, a.iterations)
                rows.append(dict(site=site, xi=xi, model="student_t_exact", nu=nu, days=len(dh), q_sqrt=np.sqrt(q), q_at_floor=q <= GRID[0] * 1.01, q_at_ceiling=q >= GRID[-1] * .999, frac_downweighted=float(np.mean(w < .5)), pseudo_ll=ll, **weekly(dates, sm, Ps)))
                paths.append(pd.DataFrame(dict(date=dates, site=site, xi=xi, model="student_t_exact", nu=nu, delta_hat=dh, delta_sm=sm, se_sm=np.sqrt(Ps), weight=w)))
            print(f"exact DLM inputs: {site:12s} {xi:6s} {len(dh)} post-opening days", flush=True)
    pd.DataFrame(rows).to_csv(ROOT / "hh_dlm_t_exact_v1.csv", index=False)
    pd.concat(paths, ignore_index=True).to_csv(ROOT / "hh_dlm_t_exact_paths_v1.csv", index=False)
    print(pd.DataFrame(rows).round(3).to_string(index=False))
    print("wrote hh_dlm_t_exact_v1.csv, hh_dlm_t_exact_paths_v1.csv")

if __name__ == "__main__": main()
