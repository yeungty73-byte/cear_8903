"""hh_window_bayes.py v0.1 -- CEAR CS 8903, 2026-10-14 (chat v1.0.23). The window contrast as a Bayesian object, so the count side speaks
the language of Sections 5--8 (normal--gamma DLMs, Bayes factors, posterior probabilities) and not a t table.
Model, per station and baseline window b in {pre26, ctrl25, summer24}: on the weekday heavy series of the two windows in calendar order,
    y_t = mu + delta * 1[t in post26] + e_t,   e_t = rho e_{t-1} + eps_t,   eps_t ~ N(0, sigma^2),
with the AR(1) error carrying the 8--16-business-day memory hh_metric_screen.py found (READING_NOTES AP.1). The gap between the two windows
is a break in the chain: the first observation of each window is treated as stationary-start (Prais--Winsten weight sqrt(1-rho^2)).
Priors. (mu, sigma^2): reference, p(mu, sigma^2) ~ 1/sigma^2. delta: Zellner g-prior, delta | sigma^2 ~ N(0, g sigma^2 / x'x) with g = n
(unit-information), which makes the Bayes factor for H1: delta != 0 against H0: delta = 0 closed-form (Liang et al. 2008 form with fixed g).
rho: uniform on a grid over (-0.95, 0.95); for each rho the transformed model is conjugate, so the posterior over rho is exact up to the
grid, and the posterior of delta is a mixture of Student-t densities over that grid. Nothing is sampled; nothing is approximated beyond
the grid. With g -> infinity the delta posterior is the reference one and its 95 percent interval coincides with the frequentist
AR(1)-effective-n t interval of hh_ar1_interval.py, which is why that interval was admissible as a stopgap and why this replaces it.
Reported, per station x baseline: posterior mean and 95 percent credible interval of delta (g = n), Pr(delta < 0), posterior mean and
90 percent interval of rho, log10 BF10 (step vs no step), and the reference-prior interval beside it.
Output: met/hh_window_bayes_v1.csv. Usage: python hh_window_bayes.py [--src GLOB] [--selftest]
Pedigree: West & Harrison (1997) ch. 9 for AR components in the DLM; Robert (2007) ch. 4 and Liang et al. (2008, JASA 103:410) for the
g-prior and its Bayes factor; Prais & Winsten (1954) for the stationary-start transform.
"""
import argparse, glob, os, sys
import numpy as np, pandas as pd
from scipy import stats, special
RHO = np.linspace(-0.95, 0.95, 191)
def transform(y, X, rho, starts):
    """Prais--Winsten: rows at a window start get weight sqrt(1-rho^2); others y_t - rho y_{t-1}."""
    yt = y.copy(); Xt = X.copy(); w = np.sqrt(1 - rho ** 2)
    for i in range(len(y)):
        if i in starts: yt[i] = w * y[i]; Xt[i] = w * X[i]
        else: yt[i] = y[i] - rho * y[i - 1]; Xt[i] = X[i] - rho * X[i - 1]
    return yt, Xt
def fit_given_rho(yt, Xt, g):
    """Reference prior on (mu, sigma2); g-prior on delta (column 1). Returns dict with marginal-likelihood pieces and delta posterior."""
    n, p = Xt.shape
    # H0: delta = 0, flat mu
    x0 = Xt[:, :1]; b0 = np.linalg.lstsq(x0, yt, rcond=None)[0]; r0 = yt - x0 @ b0; ss0 = float(r0 @ r0)
    # H1 with g-prior on delta: standard result -- posterior for delta shrinks OLS by g/(1+g) in the component orthogonal to mu
    b1, *_ = np.linalg.lstsq(Xt, yt, rcond=None); r1 = yt - Xt @ b1; ss1 = float(r1 @ r1)
    XtX = Xt.T @ Xt; XtXi = np.linalg.inv(XtX)
    shrink = g / (1 + g); dpost_mean = shrink * b1[1]
    # Bayes factor BF10 for fixed g (Liang et al. 2008 eq. for one extra regressor), R^2 relative to the mu-only model
    R2 = 1 - ss1 / ss0; k = 1; nu = n - 1
    log_bf10 = (nu - k) / 2 * 0 + (-(k) / 2) * np.log(1 + g) + (-(nu) / 2) * np.log(1 - shrink * R2) + (nu / 2) * np.log(1.0)  # placeholder structure
    log_bf10 = -(k / 2) * np.log(1 + g) - (nu / 2) * np.log(1 - shrink * R2)
    # posterior of delta under H1 with g-prior: Student-t with nu dof, scale from the g-shrunk residual sum of squares
    ssg = ss0 - shrink * (ss0 - ss1); s2 = ssg / nu; var_d = shrink * s2 * XtXi[1, 1]
    # reference-prior (g -> inf) companion
    s2r = ss1 / (n - 2); var_ref = s2r * XtXi[1, 1]
    # marginal likelihood of the data under H1 (for the rho posterior), flat mu, g-prior delta, 1/sigma2: up to a rho-free constant
    sign, logdet = np.linalg.slogdet(XtX); log_ml = -0.5 * np.log(XtX[0, 0]) - 0.5 * np.log(1 + g) - (nu / 2) * np.log(ssg)
    return dict(dmean=dpost_mean, dvar=var_d, nu=nu, log_bf10=log_bf10, log_ml=log_ml, dref=b1[1], vref=var_ref, nuref=n - 2)
def contrast(y_post, y_base, g=None):
    y = np.concatenate([y_base, y_post]).astype(float); n = len(y); X = np.column_stack([np.ones(n), np.r_[np.zeros(len(y_base)), np.ones(len(y_post))]])
    starts = {0, len(y_base)}; g = n if g is None else g; fits = []
    for rho in RHO:
        yt, Xt = transform(y, X, rho, starts); f = fit_given_rho(yt, Xt, g)
        f["log_ml"] += len(starts) * 0.5 * np.log(1 - rho ** 2)  # Jacobian of the stationary-start rows
        fits.append(f)
    lml = np.array([f["log_ml"] for f in fits]); w = np.exp(lml - lml.max()); w /= w.sum()
    # mixture-of-t posterior for delta: evaluate on a grid for mean, quantiles, Pr(<0)
    dm = np.array([f["dmean"] for f in fits]); ds = np.sqrt([f["dvar"] for f in fits]); nu = fits[0]["nu"]
    lo = (dm - 6 * ds).min(); hi = (dm + 6 * ds).max(); grid = np.linspace(lo, hi, 4001)
    pdf = sum(wi * stats.t.pdf(grid, nu, loc=m, scale=s) for wi, m, s in zip(w, dm, ds)); cdf = np.cumsum(pdf); cdf /= cdf[-1]
    q = lambda p: float(np.interp(p, cdf, grid)); p_neg = float(np.interp(0.0, grid, cdf))
    dr = np.array([f["dref"] for f in fits]); sr = np.sqrt([f["vref"] for f in fits]); nur = fits[0]["nuref"]
    pdfr = sum(wi * stats.t.pdf(grid, nur, loc=m, scale=s) for wi, m, s in zip(w, dr, sr)); cdfr = np.cumsum(pdfr); cdfr /= cdfr[-1]
    qr = lambda p: float(np.interp(p, cdfr, grid))
    log_bf = np.array([f["log_bf10"] for f in fits]); bf10 = float(np.log10(np.sum(w * np.exp(log_bf - log_bf.max()))) + log_bf.max() / np.log(10))
    rho_mean = float((w * RHO).sum()); rc = np.cumsum(w); rho_lo = float(np.interp(0.05, rc, RHO)); rho_hi = float(np.interp(0.95, rc, RHO))
    return dict(n=n, delta_mean=float((w * dm).sum()), delta_lo=q(.025), delta_hi=q(.975), p_delta_neg=p_neg, rho_mean=rho_mean, rho_lo90=rho_lo, rho_hi90=rho_hi,
                log10_bf10=bf10, ref_lo=qr(.025), ref_hi=qr(.975), ols_delta=float(np.mean(y_post) - np.mean(y_base)))
def load_station(f):
    d = pd.read_csv(f)
    if "F8" not in d.columns or "Statistic" not in d.columns: return None
    d = d[d.Statistic.astype(str).str.match(r"\d{4}-\d{2}-\d{2}")].copy(); d["date"] = pd.to_datetime(d.Statistic)
    cols = [f"F{i}" for i in range(8, 14)]
    for c in cols: d[c] = pd.to_numeric(d[c], errors="coerce")
    d["heavy"] = d[cols].sum(axis=1, min_count=1); g = d.groupby("date").heavy.sum(min_count=1); return g[g.index.dayofweek < 5].dropna()
def windows():
    try:
        from hh_count_septest import WIN; return dict(WIN)
    except Exception: return {"summer24": ("2024-07-15", "2024-10-01"), "ctrl25": ("2025-07-15", "2025-10-01"), "pre26": ("2026-04-27", "2026-07-14"), "post26": ("2026-07-15", "2026-10-01")}
def main(a):
    H = {}
    for f in sorted(glob.glob(a.src)):
        g = load_station(f)
        if g is not None and len(g): H[os.path.basename(f)[6:12]] = g
    if not H: sys.exit(f"no Drakewell daily files match {a.src}")
    W = windows(); rows = []
    for s, g in H.items():
        win = {w: g[(g.index >= lo) & (g.index <= hi)] for w, (lo, hi) in W.items()}
        if len(win["post26"]) < 10: continue
        for base in ("pre26", "ctrl25", "summer24"):
            if len(win[base]) < 10: continue
            r = contrast(win["post26"].values, win[base].values); r.update(station=s, contrast=f"post26-{base}"); rows.append(r)
    R = pd.DataFrame(rows)[["station", "contrast", "n", "ols_delta", "delta_mean", "delta_lo", "delta_hi", "p_delta_neg", "rho_mean", "rho_lo90", "rho_hi90", "log10_bf10", "ref_lo", "ref_hi"]]
    os.makedirs("met", exist_ok=True); R.round(3).to_csv("met/hh_window_bayes_v1.csv", index=False); pd.set_option("display.width", 230)
    print("== Bayesian window contrasts (weekday heavy/day; g-prior g=n; AR(1) rho integrated on a grid):")
    print(R[R.station.isin(["510107", "510649", "510129", "511113", "510700"])].round(2).to_string(index=False)); print(f"wrote met/hh_window_bayes_v1.csv ({len(R)} rows)")
def selftest():
    rng = np.random.default_rng(3); idx = pd.date_range("2024-01-01", "2026-10-05", freq="D"); ar = np.zeros(len(idx)); e = rng.normal(0, 25, len(idx))
    for i in range(1, len(idx)): ar[i] = 0.6 * ar[i - 1] + e[i]
    y = pd.Series(300 + ar + 30 * (idx >= "2026-07-15"), index=idx)[idx.dayofweek < 5]
    post = y["2026-07-15":"2026-10-01"].values; pre = y["2026-04-27":"2026-07-14"].values; r = contrast(post, pre)
    assert r["delta_lo"] < 30 < r["delta_hi"] and 28 <= r["ref_hi"] - r["ref_lo"] <= 48, r
    assert 0.2 < r["rho_mean"] < 0.8 and r["log10_bf10"] > 1.0 and r["p_delta_neg"] < 0.01, r
    # null: no step -> BF favours H0 (log10 BF10 < 0) and the interval covers zero
    y0 = pd.Series(300 + ar, index=idx)[idx.dayofweek < 5]; r0 = contrast(y0["2026-07-15":"2026-10-01"].values, y0["2026-04-27":"2026-07-14"].values)
    assert r0["delta_lo"] < 0 < r0["delta_hi"] and r0["log10_bf10"] < 0, r0
    # coverage of the reference interval over 120 Monte Carlo windows
    cov = 0
    for s in range(120):
        rg = np.random.default_rng(s); a2 = np.zeros(len(idx)); e2 = rg.normal(0, 25, len(idx))
        for i in range(1, len(idx)): a2[i] = 0.6 * a2[i - 1] + e2[i]
        yy = pd.Series(300 + a2 + 30 * (idx >= "2026-07-15"), index=idx)[idx.dayofweek < 5]
        rr = contrast(yy["2026-07-15":"2026-10-01"].values, yy["2026-04-27":"2026-07-14"].values); cov += rr["ref_lo"] < 30 < rr["ref_hi"]
    assert cov / 120 >= 0.88, cov / 120
    print("selftest ok: delta %.1f [%.1f, %.1f] (truth 30), rho %.2f [%.2f, %.2f] (truth 0.6 daily, weaker over weekend gaps), log10 BF10 %.2f; null log10 BF10 %.2f; reference-interval coverage %.3f over 120 windows"
          % (r["delta_mean"], r["delta_lo"], r["delta_hi"], r["rho_mean"], r["rho_lo90"], r["rho_hi90"], r["log10_bf10"], r0["log10_bf10"], cov / 120))
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--src", default=None); p.add_argument("--selftest", action="store_true"); a = p.parse_args()
    if a.selftest: selftest()
    else:
        if a.src is None:
            try:
                from hh_count_septest import DEFAULT; a.src = DEFAULT
            except Exception: a.src = "tada_raw/drakewell/0000*.csv"
        main(a)
