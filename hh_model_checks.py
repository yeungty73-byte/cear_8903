#!/usr/bin/env python3
"""hh_model_checks.py v1 -- model checks M1-M3 on the fitted laws (report section 7.6).

M1  Gaussian daily observation law of the local-level DLM on the exact inputs
    (hh_dlm_t_exact_paths_v1.csv): standardised innovations r_d = (dh - sm)/sqrt(v_d + P_d),
    skew, excess kurtosis, share |r|>2, Jarque-Bera, KS vs N(0,1), Ljung-Box(7).
    v_d is recovered from the nu=3 weights: r^2 = (nu+1)/w - nu, v_d = (dh-sm)^2/r^2 - P_d.
M2  Student-t_nu observation law: KS of the t-fit's standardised innovations against t_nu.
M3  Hierarchy N(mu,tau^2), tau ~ HalfCauchy(0,1), flat mu: leave-one-site-out predictive
    PIT and standardised score for each (site, xi), exact grid posterior from the other two
    sites' (delta_hat, se_CR1) pairs (Table model).
Writes hh_model_checks_v1.csv. No network, no credentials.
"""
import argparse
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
ROOT = Path(__file__).resolve().parent
# (delta_hat, se_CR1) from Table model; override with --model-csv site,xi,delta,se if available
TABLE_MODEL = {"none": {"ogeecheeton": (-1.257, .488), "woodville": (-0.989, .494), "hudson": (-0.168, .560)},
               "tybee": {"ogeecheeton": (-0.798, .297), "woodville": (-0.529, .312), "hudson": (0.129, .423)},
               "loo": {"ogeecheeton": (-0.575, .164), "woodville": (-0.239, .178), "hudson": (0.300, .355)}}

def ljung_box(x, lags=7):
    x = np.asarray(x) - np.mean(x); n = len(x); acf = [np.sum(x[k:] * x[:-k]) / np.sum(x * x) for k in range(1, lags + 1)]
    q = n * (n + 2) * np.sum([a * a / (n - k) for k, a in enumerate(acf, 1)]); return 1 - stats.chi2.cdf(q, lags)

def grid_post(data, mu_g, tau_g):
    d = np.array([v[0] for v in data]); se = np.array([v[1] for v in data])
    M, T = np.meshgrid(mu_g, tau_g, indexing="ij"); V = T ** 2 + se[:, None, None] ** 2
    lp = np.sum(-0.5 * np.log(2 * np.pi * V) - 0.5 * (d[:, None, None] - M) ** 2 / V, axis=0) + np.log(2 / (np.pi * (1 + T ** 2)))
    w = np.exp(lp - lp.max()); return w / w.sum(), M, T

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--paths", default="hh_dlm_t_exact_paths_v1.csv"); ap.add_argument("--model-csv", default=None)
    a = ap.parse_args(); P = pd.read_csv(ROOT / a.paths)
    tm = TABLE_MODEL
    if a.model_csv:
        m = pd.read_csv(ROOT / a.model_csv); tm = {xi: {r.site: (r.delta, r.se) for r in g.itertuples()} for xi, g in m.groupby("xi")}
    mu_g = np.linspace(-4, 4, 801); tau_g = np.linspace(0.001, 6, 600); rows = []
    for (site, xi), g in P.groupby(["site", "xi"], sort=False):
        G = g[g.model == "gaussian_exact"].sort_values("date"); T3 = g[(g.model == "student_t_exact") & (g.nu == 3)].sort_values("date")
        w = T3.weight.values; r2 = 4 / w - 3; vh = (T3.delta_hat.values - T3.delta_sm.values) ** 2 / np.maximum(r2, 1e-12) - T3.se_sm.values ** 2
        vh = np.where(r2 > 1e-6, vh, np.nan); rg = (G.delta_hat.values - G.delta_sm.values) / np.sqrt(vh + G.se_sm.values ** 2); rg = rg[np.isfinite(rg)]
        row = dict(site=site, xi=xi, n=len(rg), skew=stats.skew(rg), excess_kurt=stats.kurtosis(rg), frac_abs_gt2=float(np.mean(np.abs(rg) > 2)),
                   jb_p=stats.jarque_bera(rg).pvalue, ks_norm_p=stats.kstest(rg, "norm").pvalue, lb7_p=ljung_box(rg, 7))
        for nu in (3, 4, 6):
            Tn = g[(g.model == "student_t_exact") & (g.nu == nu)].sort_values("date"); wn = Tn.weight.values
            rt = np.sign(Tn.delta_hat.values - Tn.delta_sm.values) * np.sqrt(np.maximum((nu + 1) / wn - nu, 0)); row[f"ks_t{nu}_p"] = stats.kstest(rt, "t", args=(nu,)).pvalue
        key = xi if xi in tm else {"ty": "tybee"}.get(xi, xi); sites = tm[key]
        others = [v for k, v in sites.items() if k != site]; wpost, M, T = grid_post(others, mu_g, tau_g); d, se = sites[site]; sd = np.sqrt(T ** 2 + se ** 2)
        pit = float(np.sum(wpost * stats.norm.cdf(d, M, sd))); pm = float(np.sum(wpost * M)); pv = float(np.sum(wpost * (sd ** 2 + (M - pm) ** 2)))
        row.update(loo_pit=pit, loo_z=(d - pm) / np.sqrt(pv), loo_pred_mean=pm, loo_pred_sd=np.sqrt(pv)); rows.append(row)
    R = pd.DataFrame(rows); R.to_csv(ROOT / "hh_model_checks_v1.csv", index=False)
    print(R.round(3).to_string(index=False)); print("LOO-PIT KS vs uniform p =", round(stats.kstest(R.loo_pit, "uniform").pvalue, 3)); print("wrote hh_model_checks_v1.csv")

if __name__ == "__main__": main()
