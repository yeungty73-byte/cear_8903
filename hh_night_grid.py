r"""hh_night_grid.py v0.1 -- 2026-10-14 CEAR v1.0.20. F17 candidate: heavy traffic on the residential grid outside gate hours.
Layout of record (TL header dump, 2026-10-14 00:03 CDT): one row per station x direction x day; columns Site ID, Site Name, Direction,
Statistic (the date, or 'Total Count'), Coverage, 24 hourly ALL-VEHICLE volumes '00:00'..'23:00', '24hr Total', 'Invalid', F1..F15 DAILY
class counts, speed statistics. Class is daily, volume is hourly: the night share of HEAVY traffic is therefore the day's heavy count (F8-F13)
times the day's night share of volume -- a volume-weighted proxy, labelled so in every output (hh_tada_dose.py allocates class to hours the
same way).
Statistics, weekdays only, per station, direction and window (summer24, ctrl25, pre26, post26 = 15 Jul..1 Oct of each year, pre26 = 27 Apr..14 Jul 2026):
  night_share  = sum(volume 18:00-05:59) / 24hr Total, mean over days, weekly-block bootstrap 95% interval (blocks = ISO week, B = 2000);
  heavy_night  = mean over days of (F8..F13) x night_share   [proxy];
  post26 - ctrl25 difference of night_share with its block-bootstrap interval;
  hourly profile = mean volume by hour, normalised to the day, per window (for the figure).
Outputs: met/hh_night_grid_v1.csv (summary), met/hh_night_profile_v1.csv (24 x window x station), fig_night_grid.pdf/.png under hh_style if
importable (7.0 x 2.7 in, white, legend on its own row). No model, no attribution: the dose link runs through tab:pgclass and is stated there.
Usage: python hh_night_grid.py "<dbx_cear>\drakewell\0000*.csv" [stations...]     default stations 510107 510649 511113 510700 510129
       python hh_night_grid.py --selftest
"""
import sys, os, glob, re, argparse
import numpy as np, pandas as pd
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
HOURS = [f"{h:02d}:00" for h in range(24)]; NIGHT = [f"{h:02d}:00" for h in list(range(18, 24)) + list(range(0, 6))]
HEAVY = [f"F{i}" for i in range(8, 14)]
WIN = {"summer24": ("2024-07-15", "2024-10-01"), "ctrl25": ("2025-07-15", "2025-10-01"), "pre26": ("2026-04-27", "2026-07-14"), "post26": ("2026-07-15", "2026-10-01")}
NAMES = {"510107": "Brampton Rd E of Main", "510649": "Louisville Rd", "511113": "Grange Rd", "510700": "Jimmy DeLoach Pkwy", "510129": "I-516 W of SR 25 Conn", "510138": "I-516 S of SR 204"}
def load(f):
    d = pd.read_csv(f, dtype=str)
    need = ["Site ID", "Direction", "Statistic", "24hr Total"] + HOURS + HEAVY
    if any(c not in d.columns for c in need): return None
    d = d[d.Statistic.str.match(r"^\d{4}-\d{2}-\d{2}$", na=False)].copy(); d["date"] = pd.to_datetime(d.Statistic)
    for c in HOURS + HEAVY + ["24hr Total"]: d[c] = pd.to_numeric(d[c], errors="coerce")
    d["station"] = d["Site ID"].str[-6:]; d["dir"] = d.Direction.str.strip("[]")
    d = d[(d.date.dt.dayofweek < 5) & (d["24hr Total"] > 0)]
    d["night_share"] = d[NIGHT].sum(axis=1) / d["24hr Total"]; d["heavy"] = d[HEAVY].sum(axis=1); d["heavy_night"] = d.heavy * d.night_share
    d["week"] = d.date.dt.isocalendar().week.astype(int) + 100 * d.date.dt.isocalendar().year.astype(int)
    return d
def window(d):
    w = pd.Series("", index=d.index)
    for k, (a, b) in WIN.items(): w[(d.date >= a) & (d.date <= b)] = k
    return w
def block_boot(x, blocks, B=2000, seed=11):
    rng = np.random.default_rng(seed); ub = np.unique(blocks); out = []
    for _ in range(B):
        pick = rng.choice(ub, size=len(ub), replace=True); out.append(np.concatenate([x[blocks == b] for b in pick]).mean())
    return np.percentile(out, [2.5, 97.5]), np.array(out)
def main(src, stations, outdir="met", fig=True):
    frames = [x for x in (load(f) for f in sorted(glob.glob(src))) if x is not None and len(x)]
    if not frames: raise SystemExit(f"no Drakewell daily files match {src!r}")
    D = pd.concat(frames); D["win"] = window(D); D = D[D.win != ""]; D = D[D.station.isin(stations)]
    if not len(D): raise SystemExit(f"none of {stations} has weekday rows in the design windows; stations found: {sorted(set(pd.concat(frames).station))}")
    rows, prof, draws = [], [], {}
    for (s, dr, w), g in D.groupby(["station", "dir", "win"]):
        ci, bs = block_boot(g.night_share.values, g.week.values); draws[(s, dr, w)] = bs
        rows.append(dict(station=s, name=NAMES.get(s, s), direction=dr, window=w, days=len(g), weeks=g.week.nunique(), heavy_per_day=round(g.heavy.mean(), 1),
                         night_share=round(g.night_share.mean(), 4), ns_lo=round(ci[0], 4), ns_hi=round(ci[1], 4), heavy_night_proxy=round(g.heavy_night.mean(), 1),
                         day_share_0600_1800=round(1 - g.night_share.mean(), 4)))
        p = g[HOURS].div(g["24hr Total"], axis=0).mean(); prof.append(dict(station=s, name=NAMES.get(s, s), direction=dr, window=w, **{h: round(v, 5) for h, v in p.items()}))
    S = pd.DataFrame(rows).sort_values(["station", "direction", "window"]); P = pd.DataFrame(prof)
    diff = []
    for (s, dr), g in S.groupby(["station", "direction"]):
        if ("ctrl25" in set(g.window)) and ("post26" in set(g.window)):
            a, b = draws[(s, dr, "ctrl25")], draws[(s, dr, "post26")]; dd = b[: min(len(a), len(b))] - a[: min(len(a), len(b))]
            diff.append(dict(station=s, name=NAMES.get(s, s), direction=dr, window="post26-ctrl25", days=int(g.set_index("window").loc["post26", "days"]), weeks=0, heavy_per_day=np.nan,
                             night_share=round(float(np.mean(dd)), 4), ns_lo=round(float(np.percentile(dd, 2.5)), 4), ns_hi=round(float(np.percentile(dd, 97.5)), 4), heavy_night_proxy=np.nan, day_share_0600_1800=np.nan))
    S = pd.concat([S, pd.DataFrame(diff)], ignore_index=True)
    os.makedirs(outdir, exist_ok=True); S.to_csv(os.path.join(outdir, "hh_night_grid_v1.csv"), index=False); P.to_csv(os.path.join(outdir, "hh_night_profile_v1.csv"), index=False)
    pd.set_option("display.width", 200); print(S[S.window.isin(["ctrl25", "post26", "post26-ctrl25"])].to_string(index=False))
    if fig: draw(S, P, stations)
    return S, P
def draw(S, P, stations):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    col = {"ctrl25": "#6b8e23", "post26": "#2b3a67", "pre26": "#b5651d"}
    try:
        import hh_style
        if hasattr(hh_style, "apply"): hh_style.apply()
        pal = getattr(hh_style, "PALETTE", None) or getattr(hh_style, "COLORS", None)
        if isinstance(pal, dict):
            col = {"ctrl25": pal.get("sage", col["ctrl25"]), "post26": pal.get("indigo", col["post26"]), "pre26": pal.get("rust", col["pre26"])}
    except Exception: pass
    fig, ax = plt.subplots(1, 2, figsize=(7.0, 2.7), dpi=200, facecolor="white"); plt.rcParams.update({"font.size": 7.5})
    for s, ls in (("510107", "-"), ("510649", "--")):
        for w in ("ctrl25", "post26"):
            g = P[(P.station == s) & (P.window == w)]
            if len(g): ax[0].plot(range(24), g[HOURS].mean().values, ls, color=col[w], lw=1.2, label=f"{NAMES.get(s, s)} {w}")
    ax[0].axvspan(6, 18, color="#eeeeee", zorder=0); ax[0].set_xlabel("hour of day (local)", fontsize=7.5); ax[0].set_ylabel("share of the day's volume", fontsize=7.5); ax[0].set_xticks(range(0, 24, 6)); ax[0].tick_params(labelsize=7.5)
    ax[0].set_title("(a) weekday hourly profile, both directions", fontsize=8)
    G = S[(S.window.isin(["ctrl25", "post26"]))].groupby(["station", "window"], as_index=False).agg(night_share=("night_share", "mean"), lo=("ns_lo", "mean"), hi=("ns_hi", "mean"))
    xs = [s for s in stations if s in set(G.station)]; x = np.arange(len(xs)); wd = 0.36
    for k, w in enumerate(("ctrl25", "post26")):
        v = [G[(G.station == s) & (G.window == w)].night_share.mean() for s in xs]; lo = [G[(G.station == s) & (G.window == w)].lo.mean() for s in xs]; hi = [G[(G.station == s) & (G.window == w)].hi.mean() for s in xs]
        ax[1].bar(x + (k - 0.5) * wd, v, wd, color=col[w], label=w, yerr=[np.array(v) - np.array(lo), np.array(hi) - np.array(v)], capsize=2, error_kw=dict(lw=0.8))
    ax[1].set_xticks(x); ax[1].set_xticklabels([NAMES.get(s, s).split(" ")[0] for s in xs], fontsize=7.5); ax[1].set_ylabel("night share 18:00-06:00", fontsize=7.5); ax[1].tick_params(labelsize=7.5)
    ax[1].set_title("(b) night share by window, weekly-block 95%", fontsize=8)
    h0, l0 = ax[0].get_legend_handles_labels(); h1, l1 = ax[1].get_legend_handles_labels()
    fig.legend(h0 + h1, l0 + l1, loc="lower center", ncol=3, fontsize=7, frameon=False, bbox_to_anchor=(0.5, -0.02))
    fig.tight_layout(rect=(0, 0.12, 1, 1)); fig.savefig("fig_night_grid.pdf", facecolor="white"); fig.savefig("fig_night_grid.png", facecolor="white"); print("wrote fig_night_grid.pdf/.png")
def selftest():
    import tempfile
    d = tempfile.mkdtemp(); rng = np.random.default_rng(3)
    cols = ["Site ID", "Site Name", "Direction", "Statistic", "Coverage"] + HOURS + ["24hr Total", "Invalid"] + [f"F{i}" for i in range(1, 16)] + ["Mean Speed MPH"]
    for sid, night_ctrl, night_post in (("000000510107", 0.12, 0.06), ("000000510649", 0.10, 0.10)):
        rows = [[sid, "x", "[E]", "Total Count", "98%"] + [0] * 24 + [0, 0] + [0] * 15 + [37]]
        for day in pd.date_range("2025-07-01", "2026-10-05", freq="D"):
            ns = night_post if day >= pd.Timestamp("2026-07-15") else night_ctrl
            tot = 600 if day.dayofweek < 5 else 250; night = rng.binomial(tot, ns); dayv = tot - night
            hv = [0] * 24
            for h in list(range(18, 24)) + list(range(0, 6)): hv[h] = night // 12
            for h in range(6, 18): hv[h] = dayv // 12
            cls = [0] * 15; cls[1] = int(tot * 0.6); cls[8] = int(tot * 0.2)
            rows.append([sid, "x", "[E]", day.strftime("%Y-%m-%d"), "100%"] + hv + [sum(hv), 0] + cls + [37])
        pd.DataFrame(rows, columns=cols).to_csv(os.path.join(d, f"{sid}-051-0107.csv"), index=False)
    S, P = main(os.path.join(d, "0000*.csv"), ["510107", "510649"], outdir=os.path.join(d, "met"), fig=False)
    b = S[(S.station == "510107") & (S.window == "post26-ctrl25")].iloc[0]; l = S[(S.station == "510649") & (S.window == "post26-ctrl25")].iloc[0]
    assert b.ns_hi < 0, f"Brampton night share should fall: {b.to_dict()}"
    assert l.ns_lo < 0 < l.ns_hi, f"Louisville should be null: {l.to_dict()}"
    assert set(S.window) >= {"ctrl25", "pre26", "post26"} and (S.days > 0).all()
    print("\nselftest passed:", d)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--selftest": selftest(); sys.exit()
    src = a[0] if a else r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR\drakewell\0000*.csv"
    main(src, a[1:] or ["510107", "510649", "511113", "510700", "510129"])
