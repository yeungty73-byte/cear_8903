"""hh_tada_window.py v0.1.1 -- CEAR CS 8903, 2026-10-14 (chat v1.0.23). The tab:tadawin bootstrap, rebuilt with a block-length argument and
the interval of record. v0.1.1 replaces the v0.1 on main (30877ff), whose selftest carried a pandas truth-value error and which wrote only the
calendar-block rows; its calendar rows reproduce the published tab:tadawin (510107 +3.9/+40.4, 510649 +33.9/-42.3, Parkway +340.5, Grange +379.0).
Forensic note. tab:tadawin cites met/tada_extract_window_summary_v1.csv, written by hh_tada_extract_summary.py v0.1 on 2026-10-09 and lost with
that sandbox; v0.2 of that script reconstructs the monthly and weekly tables only. hh_metric_screen.py (READING_NOTES AP.1) finds the residual
independence lag on the legacy heavy series at 8--16 business days, longer than the one-week block the lost run used.
Estimand. Weekday (Mon--Fri) FHWA class 8--13 vehicles per day, all directions summed per calendar day, per station, in each window of
hh_count_septest.WIN (summer24, ctrl25, pre26, post26). Contrasts: post26 minus pre26, ctrl25, summer24.
Intervals, three schemes per contrast, written side by side:
  calendar  -- non-overlapping ISO-week blocks of 1/2/4 weeks (the published form), B draws, independent between windows, 2.5/97.5 pct;
  moving    -- Kunsch moving-block bootstrap, overlapping blocks of L = 5/10/20 business days, ceil(n/L) blocks per draw;
  ar1_neff  -- the interval of record: difference of means with variance s^2/n_eff per window, n_eff = n(1-rho)/(1+rho) from the lag-1
               autocorrelation of the within-window residual, t critical value on n_eff(post)+n_eff(base)-2 (hh_ar1_interval.py).
Why: a 79-day window holds 57 weekdays, i.e. three four-week blocks; a three-block resample has ten distinct outcomes and a variance biased
down by (k-1)/k, and the moving scheme still draws only ceil(n/L) blocks, so BOTH block schemes narrow as L grows (fixture, AR(0.6), planted
+30, Monte Carlo truth 37.9: calendar 34.1/25.6/17.3, moving 28.7/24.5/18.6). ar1_neff gives 38.4 on the same fixture and coverage 0.94
over 300 Monte Carlo windows. The block rows are sensitivity; ar1_neff is cited.
Output: met/tada_window_blocks_v1.csv (station, window or contrast, scheme, block_weeks, n_weekdays, n_blocks [df for ar1_neff], estimate, lo, hi,
rho_post, rho_base). Usage: python hh_tada_window.py [--src GLOB] [--draws 2000] [--selftest]
"""
import argparse, glob, os, sys
import numpy as np, pandas as pd
FALLBACK_WIN = {"summer24": ("2024-07-15", "2024-10-01"), "ctrl25": ("2025-07-15", "2025-10-01"), "pre26": ("2026-04-27", "2026-07-14"), "post26": ("2026-07-15", "2026-10-01")}
def windows():
    try:
        from hh_count_septest import WIN; return dict(WIN)
    except Exception: return FALLBACK_WIN
def load_station(f):
    d = pd.read_csv(f)
    if "F8" not in d.columns or "Statistic" not in d.columns: return None
    d = d[d.Statistic.astype(str).str.match(r"\d{4}-\d{2}-\d{2}")].copy(); d["date"] = pd.to_datetime(d.Statistic)
    cols = [f"F{i}" for i in range(8, 14)]
    for c in cols: d[c] = pd.to_numeric(d[c], errors="coerce")
    d["heavy"] = d[cols].sum(axis=1, min_count=1)
    g = d.groupby("date").heavy.sum(min_count=1); return g[g.index.dayofweek < 5]
def block_labels(idx, weeks):
    iso = idx.isocalendar(); wk = (iso.year.astype(int) * 100 + iso.week.astype(int)).values; return (wk - wk.min()) // weeks
def calendar_draws(y, labels, B, seed):
    rng = np.random.default_rng(seed); labs = np.unique(labels); groups = [y[labels == l] for l in labs]; k = len(groups); out = np.empty(B)
    for b in range(B):
        pick = rng.integers(0, k, k); out[b] = np.concatenate([groups[p] for p in pick]).mean()
    return out, k
def mbb_draws(y, L, B, seed):
    rng = np.random.default_rng(seed); n = len(y); L = max(1, min(L, n)); nb = n - L + 1; m = int(np.ceil(n / L))
    starts = rng.integers(0, nb, (B, m)); idx = (starts[:, :, None] + np.arange(L)[None, None, :]).reshape(B, -1)[:, :n]; return y[idx].mean(axis=1), nb
def ar1_interval(a, b):
    try:
        from hh_ar1_interval import ar1_diff; return ar1_diff(a, b)
    except Exception: pass
    from scipy import stats
    def part(y):
        y = np.asarray(y, float); n = len(y); r = y - y.mean(); den = (r * r).sum(); rho = float((r[1:] * r[:-1]).sum() / den) if den > 0 else 0.0
        rho = max(min(rho, 0.95), -0.95); return den / (n - 1) / (n * (1 - rho) / (1 + rho)), rho, n * (1 - rho) / (1 + rho)
    va, ra, na = part(a); vb, rb, nb = part(b); se = np.sqrt(va + vb); df = max(na + nb - 2, 3.0); tc = stats.t.ppf(0.975, df); d = np.mean(a) - np.mean(b)
    return d, d - tc * se, d + tc * se, ra, rb, df
def compute(H, WIN, B=2000, blocks=(1, 2, 4), seed=8905, calendar=False):
    rows = []; scheme = "calendar" if calendar else "moving"
    for s, g in H.items():
        win = {w: g[(g.index >= a) & (g.index <= b)].dropna() for w, (a, b) in WIN.items()}
        for weeks in blocks:
            draws, nblk = {}, {}
            for j, (w, y) in enumerate(win.items()):
                if len(y) < 5: continue
                d, k = (calendar_draws(y.values, block_labels(y.index, weeks), B, seed + 10 * weeks + j) if calendar else mbb_draws(y.values, 5 * weeks, B, seed + 10 * weeks + j))
                draws[w] = d; nblk[w] = k
                rows.append(dict(station=s, window=w, scheme=scheme, block_weeks=weeks, n_weekdays=len(y), n_blocks=k, estimate=y.mean(), lo=np.quantile(d, .025), hi=np.quantile(d, .975)))
            for base in ("pre26", "ctrl25", "summer24"):
                if "post26" in draws and base in draws:
                    diff = draws["post26"] - draws[base]
                    rows.append(dict(station=s, window=f"post26-{base}", scheme=scheme, block_weeks=weeks, n_weekdays=len(win["post26"]) + len(win[base]), n_blocks=min(nblk["post26"], nblk[base]),
                                     estimate=win["post26"].mean() - win[base].mean(), lo=np.quantile(diff, .025), hi=np.quantile(diff, .975)))
        if not calendar:
            for base in ("pre26", "ctrl25", "summer24"):
                if len(win.get("post26", [])) >= 5 and len(win.get(base, [])) >= 5:
                    d, lo, hi, ra, rb, df = ar1_interval(win["post26"].values, win[base].values)
                    rows.append(dict(station=s, window=f"post26-{base}", scheme="ar1_neff", block_weeks=0, n_weekdays=len(win["post26"]) + len(win[base]), n_blocks=round(df, 1),
                                     estimate=d, lo=lo, hi=hi, rho_post=ra, rho_base=rb))
    return pd.DataFrame(rows)
def main(a):
    H = {}
    for f in sorted(glob.glob(a.src)):
        g = load_station(f)
        if g is not None and len(g): H[os.path.basename(f)[6:12]] = g
    if not H: sys.exit(f"no Drakewell daily files match {a.src}")
    W = windows(); R = pd.concat([compute(H, W, a.draws), compute(H, W, a.draws, calendar=True)], ignore_index=True)
    os.makedirs("met", exist_ok=True); R.round(3).to_csv("met/tada_window_blocks_v1.csv", index=False); pd.set_option("display.width", 230)
    key = R[R.station.isin(["510107", "510649", "510129", "511113", "510700"]) & R.window.str.startswith("post26-")].sort_values(["station", "window", "scheme", "block_weeks"])
    print("== legacy and approach stations, contrasts by scheme (weekday heavy/day); ar1_neff is the interval of record, its n_blocks column holds df:")
    print(key.round(2).to_string(index=False)); print(f"wrote met/tada_window_blocks_v1.csv ({len(R)} rows, {len(H)} stations)")
def selftest():
    rng = np.random.default_rng(3); idx = pd.date_range("2024-01-01", "2026-10-05", freq="D"); H = {}
    for s, (lvl, step) in {"510649": (300.0, 30.0), "519999": (1000.0, 0.0)}.items():
        ar = np.zeros(len(idx)); e = rng.normal(0, 25, len(idx))
        for i in range(1, len(idx)): ar[i] = 0.6 * ar[i - 1] + e[i]
        y = lvl + ar + step * (idx >= "2026-07-15"); H[s] = pd.Series(y, index=idx)[idx.dayofweek < 5]
    R = compute(H, FALLBACK_WIN, B=600); C = compute(H, FALLBACK_WIN, B=600, calendar=True)
    r = R[(R.station == "510649") & (R.window == "post26-pre26") & (R.scheme == "moving")].set_index("block_weeks"); wr = r.hi - r.lo
    assert (r.lo > 0).all() and (r.lo < 38.5).all() and (r.hi > 38.5).all(), r   # 38.4 is this realisation's sample contrast of the planted +30
    assert wr.loc[4] < wr.loc[2] < wr.loc[1], ("the small-m narrowing with L is the documented artefact and should reproduce", wr.round(1).to_dict())
    c = C[(C.station == "510649") & (C.window == "post26-pre26")].set_index("block_weeks"); wc = c.hi - c.lo
    assert c.n_blocks.loc[4] <= 4 and wc.loc[4] < 0.8 * wc.loc[1], ("calendar four-week collapse not reproduced", wc.round(1).to_dict())
    assert R[(R.station == "519999") & (R.window == "post26-ctrl25")].pipe(lambda x: ((x.lo < 0) & (x.hi > 0)).all())
    q = R[(R.station == "510649") & (R.window == "post26-pre26") & (R.scheme == "ar1_neff")].iloc[0]; wq = q.hi - q.lo
    assert q.lo < 30 < q.hi and 30 <= wq <= 48, ("ar1_neff width off the Monte Carlo truth of about 38", wq)
    print("selftest ok: planted +30 recovered (sample contrast %.1f); moving widths L=5/10/20 %s; calendar four-week %.1f vs one-week %.1f (the collapse); ar1_neff width %.1f (MC truth ~38, rho %.2f/%.2f, df %.1f); null station crosses zero"
          % (q.estimate, wr.round(1).tolist(), wc.loc[4], wc.loc[1], wq, q.rho_post, q.rho_base, q.n_blocks))
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--src", default=None); p.add_argument("--draws", type=int, default=2000); p.add_argument("--selftest", action="store_true"); a = p.parse_args()
    if a.selftest: selftest()
    else:
        if a.src is None:
            try:
                from hh_count_septest import DEFAULT; a.src = DEFAULT
            except Exception: a.src = "tada_raw/drakewell/0000*.csv"
        main(a)
