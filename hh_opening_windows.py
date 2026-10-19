#!/usr/bin/env python
r"""hh_opening_windows.py v0.1 (2026-10-18, CEAR v1.0.30) -- periodise every port-road opening by quarters before and after, and fit the
spike-and-refractory form that the network-shift work found (a short rise, then a long settling below the pre level).
Events (verified 2026-10-18; sources in METHOD_NOTES FD): 2015 SR 307 widening two to four lanes (date to the year only; not fitted);
2016-05-27 Jimmy DeLoach Connector (SR 21 Alt), GCT to I-95, 3.1 mi; 2022-08-31 Jimmy DeLoach Parkway extension to I-16 fully open (late
August 2022; the day is the month's last day by convention, flagged); 2023-07-26 I-16 / SR 307 Dean Forest diverging-diamond interchange
complete; 2026-07-15 Brampton Road Connector, Gate 3 to I-16.
Model, fixed before the run (Graham 2015 p. 11: a Bayesian-bootstrap draw of a regression is weighted least squares with Gamma(1,1)
weights): for a daily series y_t within K quarters either side of an opening T,
    y_t = a + s_{m(t)} + b * 1[t >= T] + c * exp(-(t - T) / tau) * 1[t >= T] + e_t,
with s a month-of-year term (12 levels, sum to zero), b the long-run shift, c the spike at opening, tau on the grid {14, 30, 60, 90, 180}
days chosen by the profile least-squares criterion inside each draw; weights are Gamma(1,1) per calendar week (week blocks, as in
hh_l1_bb). Reported: Pr(c > 0) spike, Pr(b < 0) refractory below the pre level, posterior of tau, and the quarter means relative to the
pre-period mean, q = -K ... +K. Rule (dr:grade): SPIKE when Pr(c > 0) >= 0.95; REFRACTORY when Pr(b < 0) >= 0.95; both -> SPIKE-REFRACTORY.
Checks: W1 at least 2 quarters with >= 50 days on each side, else TOO-THIN; W2 adjacent-week residual correlation <= 0.2 or blocks go to
two weeks; W3 no other event inside the window (listed events only), else the window is cut at the nearer event and flagged.
Usage: python hh_opening_windows.py --daily FILE --date-col date --value-col value [--site-col site] [--K 4] [--draws 2000] --tag pm25
       python hh_opening_windows.py --selftest"""
import argparse, os, sys, numpy as np, pandas as pd
EVENTS = [("2016-05-27", "Jimmy DeLoach Connector (SR 21 Alt) opens, GCT-I-95"), ("2022-08-31", "Jimmy DeLoach Parkway extension to I-16 fully open (late Aug 2022)"),
          ("2023-07-26", "I-16 / SR 307 Dean Forest DDI complete"), ("2026-07-15", "Brampton Road Connector opens, Gate 3-I-16")]
TAUS = (14, 30, 60, 90, 180); RNG = np.random.default_rng(11)
def design(d, T, tau):
    t = (d - T).dt.days.values.astype(float); post = (t >= 0).astype(float); m = d.dt.month.values
    M = np.zeros((len(d), 11))
    for j in range(1, 12): M[:, j - 1] = (m == j).astype(float) - (m == 12).astype(float)
    return np.c_[np.ones(len(d)), M, post, post * np.exp(-np.clip(t, 0, None) / tau)]
def fit_w(X, y, w):
    Xw = X * w[:, None]; b = np.linalg.lstsq(Xw.T @ X, Xw.T @ y, rcond=None)[0]; r = y - X @ b; return b, float((w * r * r).sum())
def window(D, T, K):
    lo, hi = T - pd.Timedelta(days=91 * K), T + pd.Timedelta(days=91 * K); W = D[(D.date >= lo) & (D.date < hi)].copy()
    cut = [pd.Timestamp(e) for e, _ in EVENTS if pd.Timestamp(e) != T and lo < pd.Timestamp(e) < hi]
    if cut:
        for e in cut: W = W[(W.date < e) if e > T else (W.date >= e)]
    return W, cut
def fit_event(D, T, K, draws, block_weeks=1):
    W, cut = window(D, T, K)
    if W.empty: return dict(event=T.date(), verdict="TOO-THIN", n=0)
    W["q"] = np.floor((W.date - T).dt.days / 91).astype(int); W["wk"] = ((W.date - T).dt.days // (7 * block_weeks)).astype(int)
    n_pre = W[W.q < 0].groupby("q").size(); n_post = W[W.q >= 0].groupby("q").size()
    if (n_pre >= 50).sum() < 2 or (n_post >= 50).sum() < 2: return dict(event=T.date(), verdict="TOO-THIN", n=len(W), cut=len(cut))
    y = W.value.values.astype(float); wk = W.wk.values; uwk, inv = np.unique(wk, return_inverse=True)
    X0 = design(W.date, T, 30.0); b0, _ = fit_w(X0, y, np.ones(len(y))); r0 = y - X0 @ b0
    rw = pd.Series(r0).groupby(wk).mean(); acf1 = float(np.corrcoef(rw.values[:-1], rw.values[1:])[0, 1]) if len(rw) > 3 else 0.0
    if acf1 > 0.2 and block_weeks == 1: return fit_event(D, T, K, draws, block_weeks=2)
    B, C, TAU = [], [], []
    for _ in range(draws):
        w = RNG.gamma(1.0, 1.0, len(uwk))[inv]; best = None
        for tau in TAUS:
            b, sse = fit_w(design(W.date, T, tau), y, w)
            if best is None or sse < best[0]: best = (sse, b, tau)
        B.append(best[1][-2]); C.append(best[1][-1]); TAU.append(best[2])
    B, C, TAU = map(np.array, (B, C, TAU)); pb, pc = (B < 0).mean(), (C > 0).mean()
    pre = W[W.q < 0].value.mean(); qm = (W.groupby("q").value.mean() - pre).round(3).to_dict()
    v = "SPIKE-REFRACTORY" if (pc >= .95 and pb >= .95) else ("SPIKE" if pc >= .95 else ("REFRACTORY" if pb >= .95 else "unresolved"))
    return dict(event=T.date(), n=len(W), block_weeks=block_weeks, acf1_weeks=round(acf1, 3), cut_by_other_event=len(cut), b_med=np.median(B), b_lo=np.quantile(B, .025), b_hi=np.quantile(B, .975), Pr_b_neg=pb,
                c_med=np.median(C), c_lo=np.quantile(C, .025), c_hi=np.quantile(C, .975), Pr_c_pos=pc, tau_mode=int(pd.Series(TAU).mode()[0]), tau_share=float((TAU == pd.Series(TAU).mode()[0]).mean()), verdict=v, quarter_means=qm)
def run(path, dcol, vcol, scol, K, draws, tag):
    D = pd.read_csv(path, low_memory=False); D = D.rename(columns={dcol: "date", vcol: "value"}); D["date"] = pd.to_datetime(D.date)
    groups = D.groupby(scol) if scol else [("all", D)]; rows = []
    for s, g in groups:
        g = g.dropna(subset=["value"]).groupby("date", as_index=False).value.mean().sort_values("date")
        for e, name in EVENTS:
            r = fit_event(g, pd.Timestamp(e), K, draws); r.update(site=s, name=name); rows.append(r); print(s, e, r.get("verdict"), {k: r[k] for k in ("n", "Pr_c_pos", "Pr_b_neg", "tau_mode") if k in r})
    R = pd.DataFrame(rows); os.makedirs("met", exist_ok=True); R.to_csv(f"met/opening_windows_{tag}_v1.csv", index=False); return R
def selftest():
    d = pd.date_range("2015-01-01", "2017-12-31", freq="D"); T = pd.Timestamp("2016-05-27"); t = (d - T).days.values
    y = 10 + 1.5 * np.sin(2 * np.pi * d.dayofyear / 365.25) + np.where(t >= 0, -0.8, 0) + np.where(t >= 0, 3.0 * np.exp(-np.clip(t, 0, None) / 30), 0) + RNG.normal(0, 1.0, len(d))
    D = pd.DataFrame(dict(date=d, value=y)); r = fit_event(D, T, 4, 300)
    assert r["verdict"] == "SPIKE-REFRACTORY" and r["tau_mode"] in (14, 30, 60), r
    flat = pd.DataFrame(dict(date=d, value=10 + RNG.normal(0, 1, len(d)))); r2 = fit_event(flat, T, 4, 300); assert r2["verdict"] == "unresolved", r2
    thin = D[D.date < "2016-08-01"]; r3 = fit_event(thin, T, 4, 50); assert r3["verdict"] == "TOO-THIN"
    print("selftest ok: planted spike (3.0, tau 30) and refractory (-0.8) recovered as SPIKE-REFRACTORY; flat series unresolved; thin post-period TOO-THIN; tau mode", r["tau_mode"])
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("--daily", required=True); ap.add_argument("--date-col", default="date"); ap.add_argument("--value-col", default="value"); ap.add_argument("--site-col")
    ap.add_argument("--K", type=int, default=4); ap.add_argument("--draws", type=int, default=2000); ap.add_argument("--tag", default="series"); a = ap.parse_args()
    run(a.daily, a.date_col, a.value_col, a.site_col, a.K, a.draws, a.tag)
