#!/usr/bin/env python
"""hh_sbc_pool.py v0.1 (2026-10-15, CEAR v1.0.25) -- simulation-based calibration (Talts, Betancourt, Simpson, Vehtari, Gelman 2018,
arXiv:1804.06788) of the partial-pooling sampler behind the Network-shift reading (hh_network_shift.gibbs) and, generically, of any
y_s ~ N(theta_s, se_s^2), theta_s ~ N(mu, tau^2) hierarchy on a fixed se design.  Procedure (Talts Alg. 1): draw (mu, tau) from the prior,
theta from N(mu, tau^2), y from N(theta, se^2); run the sampler on y; thin to L posterior draws; record the rank of the true value among
the L draws.  Under a correct sampler the ranks are discrete-uniform on {0..L}; departures are read by a chi-square over B bins and the
largest ECDF deviation.  Two samplers are scored side by side: the repository Gibbs (hh_network_shift.gibbs v0.1.5: flat mu, half-Cauchy(0.25)
tau sampled on a 400-point log-spaced grid with weights proportional to the density) and the same Gibbs with the log-grid Jacobian
(lp += log tau).  A log-spaced grid is denser where tau is small, so density-proportional weights tilt the conditional by tau^-1 and pull
tau down; the Jacobian removes the tilt.  mu is simulated from N(0, mu_sd^2); the flat-mu sampler is scored against it (mu_sd >> se, tau).
Outputs: met/hh_sbc_pool_ranks_v1.csv (one row per simulation), met/hh_sbc_pool_summary_v1.csv (design x sampler x parameter: chi2, p,
ECDF gap, rank mean, verdict).  Reading rule fixed before the run (METHOD_NOTES CP): a parameter is calibrated when p_chi2 > 0.05 and the
ECDF gap < 1.36/sqrt(N); tau failing without the Jacobian and passing with it is the grid tilt, and v0.1.6 of hh_network_shift adopts it.
Usage: python hh_sbc_pool.py [--N 300] [--L 99] [--draws 600] [--burn 200] [--mu_sd 0.5]    python hh_sbc_pool.py --selftest
"""
import os, argparse, numpy as np, pandas as pd
from math import lgamma, exp as mexp
GRID = np.exp(np.linspace(np.log(1e-3), np.log(3.0), 400))
def gibbs(y, se, draws=600, burn=200, scale=0.25, seed=0, jacobian=False, mu_sd=None):
    """hh_network_shift.gibbs re-stated with two switches: jacobian adds log(grid) to the tau conditional; mu_sd puts N(0, mu_sd^2) on mu."""
    rng = np.random.default_rng(seed); n = len(y); v = se ** 2; th = y.copy(); mu = y.mean(); tau2 = max(np.var(y) - v.mean(), 0.01); out = []
    for it in range(draws + burn):
        pv = 1 / (1 / v + 1 / tau2); th = rng.normal(pv * (y / v + mu / tau2), np.sqrt(pv))
        if mu_sd is None: mu = rng.normal(th.mean(), np.sqrt(tau2 / n))
        else:
            prec = n / tau2 + 1 / mu_sd ** 2; mu = rng.normal((th.sum() / tau2) / prec, np.sqrt(1 / prec))
        ss = np.sum((th - mu) ** 2); lp = -n * np.log(GRID) - ss / (2 * GRID ** 2) + np.log(1 / (1 + (GRID / scale) ** 2))
        if jacobian: lp = lp + np.log(GRID)
        p = np.exp(lp - lp.max()); tau2 = float(rng.choice(GRID, p=p / p.sum())) ** 2
        if it >= burn: out.append(np.r_[th, mu, np.sqrt(tau2)])
    return np.array(out)
def draw_prior_tau(rng, scale=0.25):
    while True:
        t = abs(scale * rng.standard_cauchy())
        if GRID[0] <= t <= GRID[-1]: return t
def sbc(se, N=300, L=99, draws=600, burn=200, mu_sd=0.5, scale=0.25, seed=1, jacobian=False, flat_mu=True):
    rng = np.random.default_rng(seed); n = len(se); rows = []
    for i in range(N):
        mu = rng.normal(0, mu_sd); tau = draw_prior_tau(rng, scale); th = rng.normal(mu, tau, n); y = rng.normal(th, se)
        S = gibbs(y, se, draws, burn, scale, seed=10_000 + i, jacobian=jacobian, mu_sd=None if flat_mu else mu_sd)
        idx = np.linspace(0, len(S) - 1, L).astype(int); P = S[idx]
        rows.append(dict(sim=i, mu_true=mu, tau_true=tau, rank_mu=int((P[:, n] < mu).sum()), rank_tau=int((P[:, n + 1] < tau).sum()),
                         rank_theta1=int((P[:, 0] < th[0]).sum()), post_tau_med=float(np.median(P[:, n + 1]))))
    return pd.DataFrame(rows)
def chi2_sf(x, k):
    """survival function of chi-square(k) by the regularised lower gamma series."""
    if x <= 0: return 1.0
    x, a = x / 2.0, k / 2.0; s = term = 1.0 / a
    for j in range(1, 500): term *= x / (a + j); s += term
    return float(max(0.0, min(1.0, 1.0 - mexp(-x + a * np.log(x) - lgamma(a)) * s)))
def uniformity(r, L, B=10):
    r = np.asarray(r); N = len(r); edges = np.linspace(0, L + 1, B + 1); obs = np.histogram(r + 0.5, bins=edges)[0]; exp = N / B
    chi2 = float(((obs - exp) ** 2 / exp).sum()); p = chi2_sf(chi2, B - 1)
    ecdf = np.arange(1, N + 1) / N; u = np.sort((r + 0.5) / (L + 1)); gap = float(np.max(np.abs(ecdf - u)))
    return chi2, p, gap, float(r.mean() / L)
def summarise(R, L, tag, design):
    N = len(R); out = []
    for par in ("mu", "tau", "theta1"):
        chi2, p, gap, rel = uniformity(R[f"rank_{par}"].values, L)
        out.append(dict(design=design, sampler=tag, parameter=par, N=N, L=L, chi2_10bins=round(chi2, 2), p_chi2=round(p, 4), ecdf_gap=round(gap, 4),
                        ecdf_crit=round(1.36 / np.sqrt(N), 4), rank_mean_over_L=round(rel, 3), calibrated=bool(p > 0.05 and gap < 1.36 / np.sqrt(N))))
    return pd.DataFrame(out)
def se_designs(path="met/hh_network_shift_v1.csv"):
    if os.path.exists(path):
        D = pd.read_csv(path, dtype={"station": str}); return {b: g.se.values for b, g in D.groupby("baseline")}
    return {"ctrl25": np.array([0.028, 0.02, 0.027, 0.015, 0.03, 0.03, 0.028, 0.039, 0.022, 0.034, 0.064])}
def main(a):
    os.makedirs("met", exist_ok=True); allR, allS = [], []
    for b, se in se_designs().items():
        for tag, jac in (("gibbs_v015", False), ("gibbs_jacobian", True)):
            R = sbc(se, a.N, a.L, a.draws, a.burn, a.mu_sd, jacobian=jac, flat_mu=True); R["design"] = b; R["sampler"] = tag; allR.append(R)
            Sm = summarise(R, a.L, tag, b); allS.append(Sm); print(Sm.to_string(index=False))
    pd.concat(allR).to_csv("met/hh_sbc_pool_ranks_v1.csv", index=False); S = pd.concat(allS); S.to_csv("met/hh_sbc_pool_summary_v1.csv", index=False)
    print(f"ranks: {len(pd.concat(allR))} rows; summary: {len(S)} rows -> met/hh_sbc_pool_summary_v1.csv")
def selftest():
    se = np.full(8, 0.03); R = sbc(se, N=150, L=49, draws=300, burn=100, jacobian=True, seed=3); S = summarise(R, 49, "jac", "planted")
    assert S.set_index("parameter").loc["theta1", "p_chi2"] > 0.01, S
    bad = R.copy(); bad["rank_tau"] = np.minimum(bad.rank_tau + 15, 49); Sb = summarise(bad, 49, "shifted", "planted")
    assert Sb.set_index("parameter").loc["tau", "p_chi2"] < 0.01, Sb
    print("selftest ok:", S[["parameter", "p_chi2", "ecdf_gap", "calibrated"]].to_string(index=False))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--N", type=int, default=300); ap.add_argument("--L", type=int, default=99); ap.add_argument("--draws", type=int, default=600)
    ap.add_argument("--burn", type=int, default=200); ap.add_argument("--mu_sd", type=float, default=0.5); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
