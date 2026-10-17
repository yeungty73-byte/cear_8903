#!/usr/bin/env python
r"""hh_fig_weekend.py v0.2 (2026-10-17, CEAR v1.0.28) -- fig_weekend.pdf: the foundation by the weekly cycle.
Object: adjusted weekday-minus-weekend excess over Tybee, C~_s, against distance to the nearest counted route
(wv 0.6 km to I-516, hh 1.04 km, og 3.4 km); TEMPO NO2 (steep near-road gradient) and PM2.5 (shallow) on separate panels.
Old estimator (raw contrast) as a tint beside the adjusted one (new). PM2.5 ticks mark +-MDI_s.
Rule (METHOD_NOTES DV s.2): SUPPORTED iff lo > 0 and r_H <= 0.7 (filled); NOT-DETECTED iff 0 in interval (hollow).
Assumption block (printed, written to met/fig_weekend_assumptions_v1.csv; filled marks are drawn only if A1-A2 hold):
  A1 instrument relevance  max r_H <= 0.7                                  (heavy weekend drop is real)
  A2 block length          7 d >= L* of the daily anomaly (Tab. acf: 48-61 h -> 3 d)
  A3 weekday balance       chi2 of day-of-week counts, p > 0.05            (needs met/weekend_daily_<p>_v1.csv)
  A4 no multi-week regime  |rho(7 d)| and |rho(14 d)| of adjusted residual < 0.2   (same file)
v0.2: constrained layout, legend row and page-box audit (v0.1 drew axis labels off the page); limits from the data."""
import os, sys, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import hh_palette_v2 as P; P.apply()
DIST = {"woodville": 0.60, "hudson": 1.04, "ogeecheeton": 3.40}; SHORT = {"woodville": "wv", "hudson": "hh", "ogeecheeton": "og"}
def assumptions(tables, Lstar_days=3):
    rows = []
    for tag, D in tables.items():
        rH = float(D.filter(like="rH_").max().max()); rows.append(dict(tracer=tag, check="A1 max r_H <= 0.7", value=round(rH, 3), ok=rH <= 0.7))
        rows.append(dict(tracer=tag, check="A2 block 7 d >= L*", value=Lstar_days, ok=7 >= Lstar_days))
        f = f"met/weekend_daily_{tag}_v1.csv"
        if os.path.exists(f):
            from scipy import stats
            W = pd.read_csv(f, index_col=0, parse_dates=True)
            for s in DIST:
                col = f"r_{s}" if f"r_{s}" in W else f"e_{s}"; x = W[col].dropna(); dow = x.index.dayofweek
                n = np.bincount(dow, minlength=7); p = stats.chisquare(n).pvalue
                rows.append(dict(tracer=tag, check=f"A3 dow balance {SHORT[s]}", value=round(p, 3), ok=p > 0.05))
                y = x.asfreq("D"); m = y - y.mean(); v = (m ** 2).mean()
                rk = [(m * m.shift(k)).mean() / v for k in (7, 14)]
                rows.append(dict(tracer=tag, check=f"A4 |rho7|,|rho14| {SHORT[s]}", value=f"{rk[0]:.2f},{rk[1]:.2f}", ok=max(abs(rk[0]), abs(rk[1])) < 0.2))
        else:
            rows.append(dict(tracer=tag, check="A3-A4", value="daily file absent", ok=None))
    A = pd.DataFrame(rows); A.to_csv("met/fig_weekend_assumptions_v1.csv", index=False); return A
def draw(out="fig_weekend.pdf"):
    N = pd.read_csv("met/weekend_contrast_no2_v1.csv"); M = pd.read_csv("met/weekend_contrast_pm25_v1.csv")
    A = assumptions({"no2": N, "pm25": M}); core = A[A.check.str.startswith(("A1", "A2"))].ok.all()
    fig, (a, b), lg = P.frame(7.0, 3.2, 2, legend_h=0.22)
    for ax, D, col, scale, title in ((a, N, P.NO2, 1e15, r"(a) NO$_2$ column, $10^{15}$ molec cm$^{-2}$"),
                                     (b, M, P.PM, 1.0, r"(b) PM$_{2.5}$, $\mu$g m$^{-3}$")):
        ax.axhline(0, color=P.INK, lw=0.6)
        for s, x in DIST.items():
            for est, dx, c, lw in (("raw", -0.07, P.tint(col), 1.1), ("adj", 0.07, col, 1.8)):
                r = D[(D.receptor == s) & (D.estimator == est)]
                if not len(r): continue
                r = r.iloc[0]; xx = x * (1 + dx); filled = est == "raw" or (core and r.lo > 0)
                ax.plot([xx, xx], [r.lo / scale, r.hi / scale], color=c, lw=lw, solid_capstyle="butt")
                ax.plot(xx, r.C / scale, "o", ms=5, color=c if filled else "white", mec=c, mew=1.3, zorder=3)
                if est == "adj" and ax is b:
                    for sg in (1, -1): ax.plot([xx * 0.95, xx * 1.05], [sg * r.MDI, sg * r.MDI], color=P.INK, lw=0.7)
        ax.set_xscale("log"); ax.set_xticks(list(DIST.values())); ax.set_xticklabels([f"{SHORT[s]} {x:g}" for s, x in DIST.items()])
        ax.minorticks_off(); ax.set_xlim(0.45, 4.6); ax.set_ylabel(r"$\tilde C_s$"); ax.set_title(title, loc="left")
        ax.set_xlabel("km to nearest counted route (log)")
    from matplotlib.ticker import MaxNLocator
    for ax, D, scale in ((a, N, 1e15), (b, M, 1.0)):
        lo = min((D.lo / scale).min(), -(D.MDI / scale).max() if ax is b else 0.0); hi = (D.hi / scale).max(); pad = 0.08 * (hi - lo)
        ax.set_ylim(lo - pad, hi + pad); ax.yaxis.set_major_locator(MaxNLocator(5))
    rH = (float(pd.concat([N, M]).filter(like="rH_").min().min()), float(pd.concat([N, M]).filter(like="rH_").max().max()))
    h = [plt.Line2D([], [], color=P.NO2, marker="o", ms=5, lw=1.8, label=r"adjusted (new); filled: interval $>0$"),
         plt.Line2D([], [], color=P.PM, marker="o", mfc="white", mew=1.3, ms=5, lw=1.8, label=r"adjusted; hollow: interval $\ni 0$"),
         plt.Line2D([], [], color=P.tint(P.INK), marker="o", ms=5, lw=1.1, label="raw contrast (old)"),
         plt.Line2D([], [], color=P.INK, lw=0.7, label=r"$\pm$MDI$_s$ (PM$_{2.5}$)"),
         plt.Line2D([], [], color="none", label=f"heavy weekend:weekday {rH[0]:.2f}-{rH[1]:.2f}")]
    lg.legend(handles=h, loc="center", ncol=3, handlelength=1.6, columnspacing=1.0, frameon=False)
    return save_and_report(fig, out, A)
def save_and_report(fig, out, A):
    bad = P.save(fig, out); print(A.to_string(index=False)); return bad
if __name__ == "__main__":
    bad = draw(); print("fig_weekend.pdf", "QA clean" if not bad else "QA FLAGGED: " + "; ".join(bad)); sys.exit(1 if bad else 0)
