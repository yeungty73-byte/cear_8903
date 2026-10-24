r"""hh_ais_event_dc.py v0.1 -- 2026-10-20 CEAR v1.0.32 (turn 13). Event-based concentration enhancement of hourly PM2.5 at 1002 around cargo
hotelling increases, conditioned on wind sector -- the design of Kotrikla et al. (2025, J. Mar. Sci. Eng.; READING_NOTES GJ Q1): for each
ship docking, PM during docking against the preceding 3 h background, %dC, by wind sector. Here the event is read from the vessel-hour table
(no port schedule needed, GPA dropped): an hour in which cargo hotelling vessel-hours rise by >= --jump (default 2) over the previous hour.
Rules (K1-K4, fixed before the run):
  K1  background = mean hourly PM over the --pre hours (default 3) before the event hour; response = mean over --post hours (default 3) from
      the event hour; dC = response - background; pct = 100 dC / background (background floored at 1 ug/m3).
  K2  sector = KSAV wind direction at the event hour in [--sector] (default 315-45, the port sector of hh_ais_pm_2023_v02); events with
      calm wind (sknt < 2) are 'calm'; all others 'other'. Each stratum gets its own BB posterior; the contrast downwind minus other is the
      verdict term (Pr >= 0.95 SUPPORTED by tab:programme).
  K3  Bayesian bootstrap over events (Dirichlet(1) weights), 4000 draws; events within --pre + --post hours of one another are merged into one
      block so overlapping windows are not double-counted.
  K4  the hourly PM file's header is printed first; its time and value columns are --timecol/--pmcol; if the default guesses fail the script
      stops with the header shown (I1).
Usage: python hh_ais_event_dc.py --ais met\ais_vh_hourly_2023_v2.csv --ksav met\ksav_2023.csv --pm <hourly pm csv> [--pmcol sample_measurement]
       [--timecol datetime_utc] [--jump 2] [--pre 3] [--post 3] --out met | --selftest
"""
import os, sys, argparse
import numpy as np, pandas as pd
def load_pm(path, pmcol=None, timecol=None):
    P = pd.read_csv(path, low_memory=False); print("hourly PM header:", list(P.columns))
    tc = timecol or next((c for c in ["datetime_utc", "hour_utc", "time_utc", "datetime", "hour"] if c in P), None)
    if tc is None and {"date_gmt", "time_gmt"} <= set(P.columns): P["datetime_utc"] = pd.to_datetime(P.date_gmt + " " + P.time_gmt, utc=True); tc = "datetime_utc"
    vc = pmcol or next((c for c in ["sample_measurement", "pm25", "value", "mean"] if c in P), None)
    if tc is None or vc is None: raise SystemExit(f"K4: cannot find time/value columns; pass --timecol and --pmcol (header above)")
    if "site" in P and (P.site.astype(str) == "1002").any(): P = P[P.site.astype(str) == "1002"]
    t = pd.to_datetime(P[tc], utc=True, errors="coerce"); S = pd.Series(pd.to_numeric(P[vc], errors="coerce").values, index=t).dropna()
    return S.groupby(S.index.floor("h")).mean()
def events(A, cls="cargo", jump=2):
    A = A.copy(); A["hour"] = pd.to_datetime(A.hour, utc=True); H = A[A.cls == cls].set_index("hour").vh_hotel.sort_index()
    H = H.reindex(pd.date_range(H.index.min(), H.index.max(), freq="h", tz="UTC")); d = H.diff()
    return list(d[d >= jump].index)
def wind_at(K, hours):
    K = K.copy(); K["t"] = pd.to_datetime(K["valid"], utc=True, errors="coerce"); K = K.dropna(subset=["t"]).set_index("t")
    wd = pd.to_numeric(K["drct"], errors="coerce").groupby(K.index.floor("h")).mean(); ws = pd.to_numeric(K["sknt"], errors="coerce").groupby(K.index.floor("h")).mean()
    return wd.reindex(hours), ws.reindex(hours)
def dc_table(S, ev, wd, ws, pre=3, post=3, lo=315, hi=45):
    rows = []; last = None
    for h in ev:
        if last is not None and (h - last) < pd.Timedelta(hours=pre + post): continue
        b = S.reindex(pd.date_range(h - pd.Timedelta(hours=pre), periods=pre, freq="h")).mean(); r = S.reindex(pd.date_range(h, periods=post, freq="h")).mean()
        if np.isnan(b) or np.isnan(r): continue
        d = wd.get(h, np.nan); s = ws.get(h, np.nan)
        strat = "calm" if (not np.isnan(s) and s < 2) else ("downwind" if (not np.isnan(d) and ((d >= lo) or (d <= hi))) else "other")
        rows.append(dict(hour=h, background=b, response=r, dC=r - b, pct=100 * (r - b) / max(b, 1.0), stratum=strat)); last = h
    return pd.DataFrame(rows)
def bb(x, draws=4000, seed=86):
    rng = np.random.default_rng(seed); x = np.asarray(x, float); n = len(x)
    if n < 3: return np.full(draws, np.nan)
    W = rng.dirichlet(np.ones(n), size=draws); return W @ x
def summarise(T, draws=4000):
    out = []; D = {}
    for s, g in T.groupby("stratum"):
        D[s] = bb(g.dC.values, draws); out.append(dict(stratum=s, n=len(g), dC_median=np.nanmedian(D[s]), lo=np.nanpercentile(D[s], 2.5), hi=np.nanpercentile(D[s], 97.5), Pr_pos=np.nanmean(D[s] > 0), pct_median=float(np.median(g.pct))))
    if "downwind" in D and "other" in D:
        c = D["downwind"] - D["other"]; pr = np.nanmean(c > 0)
        out.append(dict(stratum="downwind minus other", n=int((T.stratum == "downwind").sum() + (T.stratum == "other").sum()), dC_median=np.nanmedian(c), lo=np.nanpercentile(c, 2.5), hi=np.nanpercentile(c, 97.5), Pr_pos=pr, pct_median=np.nan))
    R = pd.DataFrame(out); R["verdict"] = np.where(R.Pr_pos >= 0.95, "SUPPORTED", np.where(R.Pr_pos <= 0.05, "SUPPORTED_NEG", "UNRESOLVED")); return R
def main(a):
    S = load_pm(a.pm, a.pmcol, a.timecol); A = pd.read_csv(a.ais); ev = events(A, jump=a.jump); print(f"events (cargo hotelling +{a.jump} vessel-hours in one hour): {len(ev)}")
    wd, ws = wind_at(pd.read_csv(a.ksav), pd.DatetimeIndex(ev)); T = dc_table(S, ev, wd, ws, a.pre, a.post, *a.sector); R = summarise(T)
    os.makedirs(a.out, exist_ok=True); T.to_csv(os.path.join(a.out, "ais_event_dc_events_v1.csv"), index=False); R.round(4).to_csv(os.path.join(a.out, "ais_event_dc_summary_v1.csv"), index=False)
    print(f"events kept after overlap merge: {len(T)}; strata: {T.stratum.value_counts().to_dict()}"); print(R.round(3).to_string(index=False))
def selftest():
    rng = np.random.default_rng(4); hrs = pd.date_range("2023-01-01", periods=24 * 120, freq="h", tz="UTC")
    hotel = np.full(len(hrs), 8.0); ev_idx = rng.choice(np.arange(10, len(hrs) - 10, 12), 150, replace=False); hotel[ev_idx] += 3
    A = pd.DataFrame(dict(hour=hrs, cls="cargo", vh_transit=2, vh_hotel=hotel, vh_unknown=0, msgs=200))
    wd = rng.choice([0.0, 180.0], len(hrs)); ws = rng.gamma(4, 1.5, len(hrs)); K = pd.DataFrame(dict(station="SAV", valid=hrs.strftime("%Y-%m-%d %H:%M"), drct=wd, sknt=ws, p01i=0.0))
    pm = 8 + rng.normal(0, 1.0, len(hrs))
    for i in ev_idx:
        if wd[i] == 0.0 and ws[i] >= 2: pm[i:i + 3] += 3.0   # planted +3 ug/m3 downwind only
    P = pd.DataFrame(dict(datetime_utc=hrs, sample_measurement=pm, site="1002")); fp = "selftest_pm.csv"; P.to_csv(fp, index=False)
    S = load_pm(fp); ev = events(A); assert len(ev) == 150, len(ev)
    w, s = wind_at(K, pd.DatetimeIndex(ev)); T = dc_table(S, ev, w, s); R = summarise(T, draws=1500).set_index("stratum")
    assert R.loc["downwind", "verdict"] == "SUPPORTED" and 2 < R.loc["downwind", "dC_median"] < 4 and R.loc["other", "verdict"] == "UNRESOLVED" and R.loc["downwind minus other", "verdict"] == "SUPPORTED", R
    os.remove(fp); print("selftest ok: 150 hotelling events found from the vessel-hour table, planted +3 ug/m3 recovered downwind only, contrast SUPPORTED (K1-K3)")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("--ais", required=True); ap.add_argument("--ksav", required=True); ap.add_argument("--pm", required=True); ap.add_argument("--pmcol"); ap.add_argument("--timecol")
    ap.add_argument("--jump", type=float, default=2); ap.add_argument("--pre", type=int, default=3); ap.add_argument("--post", type=int, default=3); ap.add_argument("--sector", nargs=2, type=float, default=[315, 45]); ap.add_argument("--out", default="met")
    main(ap.parse_args())
