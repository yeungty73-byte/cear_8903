"""hh_tada_window.py v0.1 -- CEAR CS 8903, 2026-10-14 (chat v1.0.23). The tab:tadawin bootstrap, rebuilt with a block-length argument.
Forensic note. tab:tadawin cites met/tada_extract_window_summary_v1.csv, written by hh_tada_extract_summary.py v0.1 on 2026-10-09 and
lost with that sandbox; v0.2 of that script reconstructs the monthly and weekly tables only. hh_metric_screen.py (AP.1) finds the
residual independence lag on the legacy heavy series at 8--16 business days, longer than the one-week block the lost run used, so the
table's intervals are owed at block lengths of one, two and four weeks side by side. This script is that re-run.
Estimand. Weekday (Mon--Fri) FHWA class 8--13 vehicles per day, all directions summed per calendar day, per station, in each window
of hh_count_septest.WIN (summer24, ctrl25, pre26, post26). Contrasts: post26 - pre26 and post26 - ctrl25 (and post26 - summer24),
difference of window means. Interval: calendar-block bootstrap of weekdays within each window (blocks of 1/2/4 ISO weeks, labelled
by week start), B draws (default 2000, seed 8905), independent draws between windows; 2.5/97.5 percentiles; n_blocks reported so a
three-block interval can be seen for what it is.
Inputs: Drakewell daily files (one per station, 'Statistic' = date rows, F1..F15, '24hr Total'), default glob from hh_count_septest.DEFAULT.
Output: met/tada_window_blocks_v1.csv (station, window/contrast, block_weeks, n_weekdays, n_blocks, estimate, lo, hi).
Usage: python hh_tada_window.py [--src GLOB] [--draws 2000] [--selftest]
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
    iso = idx.isocalendar(); wk = (iso.year.astype(int) * 100 + iso.week.astype(int)).values
    first = wk.min(); return ((wk - first) // weeks)
def block_mean_draws(y, labels, B, seed):
    rng = np.random.default_rng(seed); labs = np.unique(labels); groups = [y[labels == l] for l in labs]; k = len(groups)
    if k == 0: return np.full(B, np.nan), 0
    out = np.empty(B)
    for b in range(B):
        pick = rng.integers(0, k, k); out[b] = np.concatenate([groups[p] for p in pick]).mean()
    return out, k
def compute(H, WIN, B=2000, blocks=(1, 2, 4), seed=8905):
    rows = []
    for s, g in H.items():
        win = {w: g[(g.index >= a) & (g.index <= b)].dropna() for w, (a, b) in WIN.items()}
        for weeks in blocks:
            draws = {}
            for j, (w, y) in enumerate(win.items()):
                if len(y) < 5: continue
                d, k = block_mean_draws(y.values, block_labels(y.index, weeks), B, seed + 10 * weeks + j)
                draws[w] = d; rows.append(dict(station=s, window=w, block_weeks=weeks, n_weekdays=len(y), n_blocks=k, estimate=y.mean(), lo=np.quantile(d, .025), hi=np.quantile(d, .975)))
            for base in ("pre26", "ctrl25", "summer24"):
                if "post26" in draws and base in draws:
                    diff = draws["post26"] - draws[base]
                    rows.append(dict(station=s, window=f"post26-{base}", block_weeks=weeks, n_weekdays=len(win["post26"]) + len(win[base]),
                                     n_blocks=min(np.unique(block_labels(win["post26"].index, weeks)).size, np.unique(block_labels(win[base].index, weeks)).size),
                                     estimate=win["post26"].mean() - win[base].mean(), lo=np.quantile(diff, .025), hi=np.quantile(diff, .975)))
    return pd.DataFrame(rows)
def main(a):
    H = {}
    for f in sorted(glob.glob(a.src)):
        g = load_station(f)
        if g is not None and len(g): H[os.path.basename(f)[6:12]] = g
    if not H: sys.exit(f"no Drakewell daily files match {a.src}")
    R = compute(H, windows(), a.draws); os.makedirs("met", exist_ok=True); R.round(3).to_csv("met/tada_window_blocks_v1.csv", index=False)
    pd.set_option("display.width", 220)
    key = R[R.station.isin(["510107", "510649", "510129", "511113", "510700"]) & R.window.str.startswith("post26-")]
    print("== legacy and approach stations, contrasts by block length (weekday heavy/day):"); print(key.round(1).to_string(index=False))
    print(f"wrote met/tada_window_blocks_v1.csv ({len(R)} rows, {len(H)} stations)")
def selftest():
    rng = np.random.default_rng(3); idx = pd.date_range("2024-01-01", "2026-10-05", freq="D"); H = {}
    for s, (lvl, step) in {"510649": (300.0, 30.0), "519999": (1000.0, 0.0)}.items():
        ar = np.zeros(len(idx)); e = rng.normal(0, 25, len(idx))
        for i in range(1, len(idx)): ar[i] = 0.6 * ar[i - 1] + e[i]
        y = lvl + ar + step * (idx >= "2026-07-15"); H[s] = pd.Series(y, index=idx)[idx.dayofweek < 5]
    R = compute(H, FALLBACK_WIN, B=400)
    r = R[(R.station == "510649") & (R.window == "post26-pre26")].set_index("block_weeks")
    assert all(r.lo < 30 < r.hi) and all(r.lo > 0), r
    w = R[(R.station == "510649") & (R.window == "post26-pre26")].set_index("block_weeks")
    assert (w.hi - w.lo).loc[2] >= (w.hi - w.lo).loc[1] * 0.8, "two-week interval collapsed"
    assert R[(R.station == "519999") & (R.window == "post26-ctrl25")].pipe(lambda x: (x.lo < 0) & (x.hi > 0)).all()
    nb = R[(R.window == "post26") & (R.block_weeks == 4)].n_blocks.iloc[0]; assert nb <= 4, nb
    print("selftest ok: planted +30 recovered at blocks 1/2/4 (%s); null station crosses zero; four-week window has %d blocks" % (r.estimate.round(1).tolist(), nb))
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--src", default=None); p.add_argument("--draws", type=int, default=2000); p.add_argument("--selftest", action="store_true"); a = p.parse_args()
    if a.selftest: selftest()
    else:
        if a.src is None:
            try:
                from hh_count_septest import DEFAULT; a.src = DEFAULT
            except Exception: a.src = "tada_raw/drakewell/0000*.csv"
        main(a)
