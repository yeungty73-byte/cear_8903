#!/usr/bin/env python
r"""hh_dbma_exposure.py v0.1.1 (2026-10-16, CEAR v1.0.25) -- dynamic Bayesian model averaging of exposure definitions, after Li, Hoi, Mok and
Yuen (2023, ch. 5.3-5.5): each candidate is a Kalman-filter dynamic linear model with random-walk coefficients, beta_k = beta_{k-1} + w_k,
w_k ~ N(0, q I), y_k = x_k' beta_k + v_k, v_k ~ N(0, s2); (q, s2) per candidate by maximum log evidence on a grid (their 5.3.3); model
probabilities recursed with forgetting alpha, pi_{k|k-1} propto pi_{k-1}^alpha, and updated by the one-step predictive density (their Table 5.4).
Unit = the day (the daily-aggregation ceiling of tab:sep): y_d = mean receptor excess, H0_d = mean traffic anomaly in the same hours,
D_d = mean of the transport-aligned dose H_{r,e} over arrived hours (0 otherwise), A_d = share of hours that arrived.
Candidates: M0 [1]; M1 [1, H0] shared clock; M2 [1, D] transport dose; M3 [1, H0, D] both.
Reading fixed before the run (METHOD_NOTES DD): M2 or M3 with mean posterior probability > 0.5 over a window -> the transport dose carries
information the shared clock does not; M1 dominant -> clock only; M0 dominant -> no traffic information at the daily unit.
Inputs: met/hh_transport_hourly_{s}_{r}_v1.csv from hh_transport_coincidence.py --export-hourly.
Usage: python hh_dbma_exposure.py [--alpha 0.99]     python hh_dbma_exposure.py --selftest"""
import sys, glob, os, argparse, numpy as np, pandas as pd
P0 = 10.0
def kf_loglik(y, X, q, s2):
    n, p = X.shape; b = np.zeros(p); P = np.eye(p) * P0; ll = np.zeros(n)
    for k in range(n):
        P = P + q * np.eye(p); x = X[k]; f = x @ b; S = x @ P @ x + s2
        ll[k] = -0.5 * (np.log(2 * np.pi * S) + (y[k] - f) ** 2 / S)
        K = P @ x / S; b = b + K * (y[k] - f); P = P - np.outer(K, x) @ P
    return ll
def fit(y, X, grid_q=(0.0, 1e-5, 1e-4, 1e-3, 1e-2), grid_s=None):
    v = np.var(y); grid_s = grid_s or (0.25 * v, 0.5 * v, v, 2 * v); best = None
    for q in grid_q:
        for s2 in grid_s:
            ll = kf_loglik(y, X, q, s2); tot = ll[5:].sum()
            if best is None or tot > best[0]: best = (tot, q, s2, ll)
    return best
def dbma(lls, alpha=0.99):
    M, n = lls.shape; pi = np.full(M, 1.0 / M); out = np.zeros((n, M))
    for k in range(n):
        pr = pi ** alpha; pr /= pr.sum(); w = pr * np.exp(lls[:, k] - lls[:, k].max()); pi = w / w.sum(); out[k] = pi
    return out
def daily(h):
    h = h.copy(); h["D"] = np.where(np.isfinite(h.tau), h.He, 0.0); h["A"] = np.isfinite(h.tau).astype(float)
    d = h.groupby("day").agg(y=("y", "mean"), H0=("H0", "mean"), D=("D", "mean"), A=("A", "mean"), n=("y", "size"))
    d = d[(d.n >= 12) & d[["y", "H0", "D"]].notna().all(axis=1)]
    for c in ("H0", "D"): s = d[c].std(); d[c] = (d[c] - d[c].mean()) / s if s > 0 else 0.0
    return d
CANDS = {"M0": [], "M1": ["H0"], "M2": ["D"], "M3": ["H0", "D"]}
def analyse(d, alpha):
    y = d.y.values - d.y.values.mean(); lls, info = [], {}
    for m, cols in CANDS.items():
        X = np.column_stack([np.ones(len(d))] + [d[c].values for c in cols]); tot, q, s2, ll = fit(y, X); lls.append(ll); info[m] = dict(logev=round(tot, 2), q=q, s2=round(s2, 4))
    P = dbma(np.array(lls), alpha); return P, info
def main(a):
    rows = []
    for f in sorted(glob.glob("met/hh_transport_hourly_*_v1.csv")):
        tag = os.path.basename(f)[len("hh_transport_hourly_"):-len("_v1.csv")]; h = pd.read_csv(f); d = daily(h)
        if len(d) < 60: print(tag, "too few days", len(d)); continue
        P, info = analyse(d, a.alpha); mean = P[5:].mean(axis=0)
        r = dict(cell=tag, days=len(d), **{f"p_{m}": round(v, 3) for m, v in zip(CANDS, mean)}, **{f"logev_{m}": info[m]["logev"] for m in CANDS})
        r["reading"] = "dose" if mean[2] + mean[3] > 0.5 else ("clock" if mean[1] > 0.5 else ("none" if mean[0] > 0.5 else "mixed")); rows.append(r)
        pd.DataFrame(P, columns=list(CANDS), index=d.index).to_csv(f"met/hh_dbma_probs_{tag}_p0{P0:g}_v1.csv")
    V = pd.DataFrame(rows); V.to_csv(f"met/hh_dbma_exposure_p0{P0:g}_v1.csv", index=False); print("prior variance P0:", P0); pd.set_option("display.width", 220); print(V.to_string(index=False))
def selftest():
    rng = np.random.default_rng(2); n = 300; H0 = rng.normal(0, 1, n); D = 0.3 * H0 + rng.normal(0, 1, n)
    y = 0.8 * D + rng.normal(0, 1, n); d = pd.DataFrame(dict(y=y, H0=H0, D=D)); P, info = analyse(d, 0.99); m = P[50:].mean(axis=0)
    assert m[2] + m[3] > 0.8, (m, info)
    y2 = 0.8 * H0 + rng.normal(0, 1, n); P2, _ = analyse(pd.DataFrame(dict(y=y2, H0=H0, D=D)), 0.99); m2 = P2[50:].mean(axis=0)
    assert m2[1] + m2[3] > 0.8 and m2[1] > m2[2], m2
    print("selftest ok: dose world p(M2+M3) = %.2f; clock world p(M1) = %.2f, p(M2) = %.2f" % (m[2] + m[3], m2[1], m2[2]))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--alpha", type=float, default=0.99); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--p0", type=float, default=10.0); a = ap.parse_args(); P0 = a.p0
    selftest() if a.selftest else main(a)
