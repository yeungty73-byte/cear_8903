#!/usr/bin/env python3
"""hh_ramp_power.py v1 -- what would identify a four-week adoption ramp (remedy R11 for S11).

Simulates post-opening daily inputs with the observed daily variances v_d of Ogeecheeton (none, loo),
under a step (constant level) and under a 28-day linear ramp to the same level, and applies two detectors:
(a) the local-level DLM test, LL(q_hat) - LL(q at floor) > 2; (b) the parametric ramp-vs-step
weighted-least-squares likelihood-ratio test at the 5% level. Varies the number of post days n and the
daily variance scale (1, 1/2, 1/4), the latter standing for 2x and 4x the port-sector hours per day.
Writes hh_ramp_power_v1.csv. Inputs: hh_dlm_t_exact_paths_v1.csv.
"""
import numpy as np, pandas as pd
from pathlib import Path
from scipy import stats
ROOT = Path(__file__).resolve().parent; QG = 10 ** np.linspace(-5, 1, 25)

def inputs(P, site, xi):
    g = P[(P.site == site) & (P.xi == xi)]
    T3 = g[(g.model == "student_t_exact") & (g.nu == 3)].sort_values("date"); G = g[g.model == "gaussian_exact"].sort_values("date")
    w = T3.weight.values; r2 = 4 / w - 3; vh = (T3.delta_hat.values - T3.delta_sm.values) ** 2 / np.maximum(r2, 1e-12) - T3.se_sm.values ** 2
    ok = (r2 > 1e-6) & np.isfinite(vh) & (vh > 0); return G.delta_hat.values[ok], vh[ok]

def kf_ll(y, v, q):
    a, Pp, ll = 0.0, 1e4, 0.0
    for t in range(len(y)):
        Pq = Pp + q; F = Pq + v[t]; inn = y[t] - a
        if t > 0: ll += -0.5 * (np.log(2 * np.pi * F) + inn * inn / F)
        K = Pq / F; a = a + K * inn; Pp = Pq - K * Pq
    return ll

def lr_ramp(y, v, L=28):
    d = np.arange(len(y)); w = 1 / v; g = np.minimum(1, d / L)
    def wrss(X): b = np.linalg.solve(X.T @ (X * w[:, None]), X.T @ (w * y)); r = y - X @ b; return np.sum(w * r * r)
    return wrss(np.ones((len(y), 1))) - wrss(np.column_stack([np.ones(len(y)), g - 1]))

def main():
    P = pd.read_csv(ROOT / "hh_dlm_t_exact_paths_v1.csv"); rng = np.random.default_rng(2); rows = []
    for site, xi in [("ogeecheeton", "none"), ("ogeecheeton", "loo")]:
        _, v0 = inputs(P, site, xi)
        for n in [59, 120, 365]:
            for vlabel, fac in [("1", 1.0), ("1/2", 0.5), ("1/4", 0.25)]:
                for truth, amp in [("step", -0.6), ("ramp28", -0.6), ("ramp28", -1.0)]:
                    dlm = lr = 0; R = 300
                    for r in range(R):
                        v = rng.choice(v0, n) * fac; d = np.arange(n); mu = np.full(n, amp) if truth == "step" else amp * np.minimum(1, d / 28)
                        y = mu + rng.normal(0, np.sqrt(v))
                        L = np.array([kf_ll(y, v, q) for q in QG]); dlm += (L.max() - L[0]) > 2.0
                        lr += lr_ramp(y, v) > stats.chi2.ppf(.95, 1)
                    rows.append(dict(site=site, xi=xi, n=n, var_scale=vlabel, truth=truth, amp=amp, P_detect_dlm=dlm / R, P_detect_lr=lr / R))
                    print(site, xi, n, vlabel, truth, amp, round(dlm / R, 2), round(lr / R, 2), flush=True)
    pd.DataFrame(rows).to_csv(ROOT / "hh_ramp_power_v1.csv", index=False); print("wrote hh_ramp_power_v1.csv")

if __name__ == "__main__": main()
