#!/usr/bin/env python3
"""hh_nu_select.py v1 -- degrees of freedom for the Student-t observation law (report M4).

Marginal likelihood p(y_{1:n} | nu, q) of the local-level model with t_nu observation disturbance,
computed exactly up to Monte Carlo error by a Rao-Blackwellised bootstrap particle filter:
lambda_d ~ Gamma(nu/2, nu/2) is sampled per particle, the Gaussian state is Kalman-updated per
particle, and the incremental likelihood is the mean innovation density. nu = inf is the Gaussian
model. Common random numbers across (nu, q) make the profile comparable.
Outputs: profile MLE (nu_hat, q_hat), log-likelihood differences, posterior over nu under the
Juarez-Steel Gamma(2, rate 0.1) prior with a flat prior on log q, and a recovery study that
simulates from the fitted model with known nu and re-estimates it at the same n and v_d.
Inputs: hh_dlm_t_exact_paths_v1.csv (v_d recovered from the nu=3 weights).
Writes hh_nu_select_v1.csv and hh_nu_recovery_v1.csv.
"""
import argparse
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
ROOT = Path(__file__).resolve().parent
NUS = np.array([2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50, np.inf]); QG = 10 ** np.linspace(-5, 1, 13)

def inputs(P, site, xi):
    g = P[(P.site == site) & (P.xi == xi)]
    T3 = g[(g.model == "student_t_exact") & (g.nu == 3)].sort_values("date"); G = g[g.model == "gaussian_exact"].sort_values("date")
    w = T3.weight.values; r2 = 4 / w - 3; vh = (T3.delta_hat.values - T3.delta_sm.values) ** 2 / np.maximum(r2, 1e-12) - T3.se_sm.values ** 2
    ok = (r2 > 1e-6) & np.isfinite(vh) & (vh > 0); return G.delta_hat.values[ok], vh[ok]

def rbpf_ll(y, v, q, nu, N=800, seed=11):
    rng = np.random.default_rng(seed); n = len(y); a = np.zeros(N); Pp = np.full(N, 1e4); ll = 0.0
    for t in range(n):
        lam = np.ones(N) if np.isinf(nu) else rng.gamma(nu / 2, 2 / nu, N)
        Pq = Pp + q; F = Pq + v[t] / lam; inn = y[t] - a
        lw = -0.5 * (np.log(2 * np.pi * F) + inn * inn / F); m = lw.max(); wts = np.exp(lw - m)
        if t > 0: ll += m + np.log(wts.mean())
        K = Pq / F; a_new = a + K * inn; P_new = Pq - K * Pq
        idx = rng.choice(N, N, p=wts / wts.sum()); a, Pp = a_new[idx], P_new[idx]
    return ll

def simulate(v, q, nu, seed):
    rng = np.random.default_rng(seed); n = len(v); d = np.cumsum(rng.normal(0, np.sqrt(q), n)) - 0.5
    lam = np.ones(n) if np.isinf(nu) else rng.gamma(nu / 2, 2 / nu, n); return d + rng.normal(0, np.sqrt(v / lam))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--paths", default="hh_dlm_t_exact_paths_v1.csv"); ap.add_argument("--N", type=int, default=800); ap.add_argument("--reps", type=int, default=20)
    a = ap.parse_args(); P = pd.read_csv(ROOT / a.paths); rows = []
    for site in ["ogeecheeton", "woodville", "hudson"]:
        for xi in ["none", "tybee", "loo"]:
            y, v = inputs(P, site, xi); L = np.array([[rbpf_ll(y, v, q, nu, a.N) for q in QG] for nu in NUS])
            i, j = np.unravel_index(L.argmax(), L.shape); prof = L.max(axis=1); g = L[-1]
            fin = np.isfinite(NUS); lp = np.log(stats.gamma.pdf(NUS[fin], 2, scale=10)); lq = np.log(np.exp(L[fin] - L[fin].max()).sum(axis=1))
            post = np.exp(lp + lq - (lp + lq).max()); post /= post.sum(); cs = np.cumsum(post)
            rows.append(dict(site=site, xi=xi, n=len(y), nu_hat=NUS[i], q_hat_sqrt=np.sqrt(QG[j]), gauss_q_hat_sqrt=np.sqrt(QG[g.argmax()]),
                             dLL_best_t_vs_gauss=L[:-1].max() - g.max(), dLL_nu3_vs_gauss=prof[1] - g.max(), gauss_LL_qhat_minus_floor=g.max() - g[0],
                             post_mean_nu=float(np.sum(post * NUS[fin])), nu_q05=NUS[fin][np.searchsorted(cs, .05)], nu_q95=NUS[fin][min(np.searchsorted(cs, .95), fin.sum() - 1)], P_nu_le6=float(post[NUS[fin] <= 6].sum())))
            print(f"{site:12s} {xi:6s} nu_hat={NUS[i]} q_hat^.5={np.sqrt(QG[j]):.3f} dLL(t3-Gauss)={prof[1]-g.max():+.2f} P(nu<=6)={post[NUS[fin]<=6].sum():.2f}", flush=True)
    R = pd.DataFrame(rows); R.to_csv(ROOT / "hh_nu_select_v1.csv", index=False)
    y, v = inputs(P, "ogeecheeton", "none"); NUS2 = np.array([3, 6, 12, 30, np.inf]); QG2 = 10 ** np.linspace(-5, 1, 7); rec = []
    for nu_true in [3.0, 6.0, 30.0, np.inf]:
        for r in range(a.reps):
            ys = simulate(v, 0.316 ** 2, nu_true, 100 + r); L2 = np.array([[rbpf_ll(ys, v, q, nu, 400, 5) for q in QG2] for nu in NUS2])
            rec.append(dict(nu_true=nu_true, rep=r, nu_hat=NUS2[L2.max(axis=1).argmax()]))
    pd.DataFrame(rec).to_csv(ROOT / "hh_nu_recovery_v1.csv", index=False)
    print(pd.DataFrame(rec).groupby("nu_true").nu_hat.value_counts().unstack(fill_value=0)); print("wrote hh_nu_select_v1.csv, hh_nu_recovery_v1.csv")

if __name__ == "__main__": main()
