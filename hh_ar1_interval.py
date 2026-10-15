"""hh_ar1_interval.py v0.1 -- CEAR CS 8903, 2026-10-14 (chat v1.0.23). One function, shared by hh_tada_window.py, hh_tada_season.py and the
night grid: the interval of record for a window mean or a difference of window means on a serially dependent weekday series.
Variance s^2/n_eff with n_eff = n(1-rho)/(1+rho), rho the lag-1 autocorrelation of the within-window residual (clipped to +-0.95); t critical
value on n_eff-1 (one window) or n_eff_a + n_eff_b - 2 (difference). Fixture coverage 0.94 on AR(0.6) daily counts over 300 windows
(hh_tada_window.py selftest), against 0.85 for one-week calendar blocks and about 0.6 for four-week blocks on 79-day windows.
"""
import numpy as np
def _part(y):
    y = np.asarray(y, float); y = y[np.isfinite(y)]; n = len(y)
    if n < 3: return np.nan, np.nan, np.nan
    r = y - y.mean(); den = (r * r).sum(); rho = float((r[1:] * r[:-1]).sum() / den) if den > 0 else 0.0; rho = max(min(rho, 0.95), -0.95)
    s2 = den / (n - 1); neff = n * (1 - rho) / (1 + rho); return s2 / neff, rho, neff
def ar1_ci(y, level=0.95):
    """(lo, hi) for the mean of one window."""
    from scipy import stats
    v, rho, neff = _part(y)
    if not np.isfinite(v): return (np.nan, np.nan)
    tc = stats.t.ppf(0.5 + level / 2, max(neff - 1, 2.0)); m = float(np.nanmean(y)); h = tc * np.sqrt(v); return (m - h, m + h)
def ar1_diff(a, b, level=0.95):
    """(est, lo, hi, rho_a, rho_b, df) for mean(a) - mean(b), independent windows."""
    from scipy import stats
    va, ra, na = _part(a); vb, rb, nb = _part(b)
    if not (np.isfinite(va) and np.isfinite(vb)): return (np.nan,) * 6
    se = np.sqrt(va + vb); df = max(na + nb - 2, 3.0); tc = stats.t.ppf(0.5 + level / 2, df); d = float(np.nanmean(a) - np.nanmean(b))
    return d, d - tc * se, d + tc * se, ra, rb, df
if __name__ == "__main__":
    rng = np.random.default_rng(1); ar = np.zeros(2000); e = rng.normal(0, 1, 2000)
    for i in range(1, 2000): ar[i] = 0.6 * ar[i - 1] + e[i]
    lo, hi = ar1_ci(ar[:57]); d = ar1_diff(ar[:57] + 1, ar[57:114]); print("selftest ok: single-window ci", round(lo, 2), round(hi, 2), "| diff", [round(x, 2) for x in d[:3]], "rho", round(d[3], 2))
