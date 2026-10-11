"""hh_east_envelope.py v0.1 -- CEAR CS 8903, 2026-10-11 (chat v1.0.15). The port-sector series at the east-side PurpleAir cluster, 2020-2026.
Why this and not a two-source split. From Bahati (46383; 32.051420, -81.08988) the Garden City terminal lies at 329 deg and the Ocean Terminal
wharf at 342 deg; from Victory (113462; 32.051453, -81.09577) at 332 and 349 deg. Thirteen to seventeen degrees apart, the two wedges cannot
be separated from here (met/hh_source_geometry_v1.csv does that from the west side). What these two sensors have that the west-side cluster
lacks is depth: Bahati has recorded since January 2020 and Victory since July 2021, so the port-sector excess at an independent PurpleAir
cluster 4.7 km from the wharf can be placed in its own four-to-six-winter envelope (CHECKPOINT v15 rule), which is the test the one-winter
Ogeecheeton contrast of v15 could not have. One combined port wedge per sensor: the union of the GCT wedge and the OT wedge, each +-HALF deg.
Data. purpleair/pa_<id>_*.csv from purpleair_pull.py (time_stamp, pm2.5_cf_1_a/b, pm2.5_atm_a/b, humidity_a, temperature_a, time_utc,
sensor_index), concatenated and de-duplicated per sensor. Hour screen as the EPA/Barkjohn A-B rule: keep the hour if |A-B| <= 5 ug/m3 or
|A-B| <= 0.70 x mean(A,B), both channels present and within 0..1000. Bases: 'raw' = mean(cf_1 A, B) (the tab:model basis); 'loc' = the
US-wide correction 0.524 x raw - 0.0862 x RH + 5.75 (Barkjohn et al. 2021). Wind: met/ksav_hourly.csv (column 'hour' labels the END of the
averaging hour; shifted -1 h here, as hh_hourly_join.py v3 does); drct, ws_ms; calm = ws < 0.5 m/s; stability proxy from hour-of-day and
speed only (no cloud here): met cell = 30-deg sector x speed class (<3, 3-5, >=5) x day/night. No Tybee covariate before 2023-11, so xi = none
throughout; the regional level is carried by the year-month effects.
Model (gamma = ym, as hh_model_ym.py): y_t = gamma_{hod x mon} + ym_t + m(cell) + b port_t + d port_t post_t + e_t, CR1 day clusters.
  true dates: 2025-09-11 19:00 ET and 2026-07-15; placebo grid of first-of-month tau' from --grid-start to --grid-end on data before 2026-07-15.
Descriptive: monthly port-sector excess = mean anomaly (hod x calendar-month demeaned over the sensor's whole record) in port hours minus other
  hours, per sensor x year-month, with hour counts; and the calendar-month envelope: for each calendar month, the 2025-26 value against the
  min/max/mean/sd of the earlier years at that sensor.
Outputs (met/): east_port_excess_monthly_v1.csv, east_envelope_v1.csv, east_model_v1.csv, east_grid_v1.csv, east_grid_summary_v1.csv, east_coverage_v1.csv
Usage: python hh_east_envelope.py <purpleair_dir> [met/ksav_hourly.csv] [--grid-start 2021-01-01] [--grid-end 2026-04-01]   |   python hh_east_envelope.py selftest
"""
import argparse, glob, os, sys, numpy as np, pandas as pd
TZ = "America/New_York"; HALF = 30.0
T_LAY = pd.Timestamp("2025-09-11 19:00", tz=TZ); T_CONN = pd.Timestamp("2026-07-15", tz=TZ)
GCT = (32.1300, -81.1450); OT = (32.0925, -81.1053)
SENSORS = {"bahati": (46383, 32.051420, -81.08988), "victory": (113462, 32.051453, -81.09577)}
def bearing(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    x = np.sin(lo2 - lo1) * np.cos(la2); y = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1)
    return (np.degrees(np.arctan2(x, y)) + 360) % 360
def angdiff(a, b): return np.abs((a - b + 180) % 360 - 180)
def load_pa(pa_dir, sid):
    fs = sorted(glob.glob(os.path.join(pa_dir, f"pa_{sid}_*.csv")))
    if not fs: return None
    d = pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)
    d["t"] = pd.to_datetime(d.time_utc, utc=True) if "time_utc" in d else pd.to_datetime(d.time_stamp, unit="s", utc=True)
    d = d.drop_duplicates("t").sort_values("t").set_index("t")
    a, b = pd.to_numeric(d["pm2.5_cf_1_a"], errors="coerce"), pd.to_numeric(d["pm2.5_cf_1_b"], errors="coerce")
    ok = a.between(0, 1000) & b.between(0, 1000); diff = (a - b).abs(); m = (a + b) / 2
    ok &= (diff <= 5) | (diff <= 0.70 * m)
    rh = pd.to_numeric(d["humidity_a"], errors="coerce").clip(0, 100)
    out = pd.DataFrame({"raw": m.where(ok), "rh": rh}); out["loc"] = 0.524 * out.raw - 0.0862 * out.rh + 5.75
    out["screen_share"] = float(ok.mean()); out["n_files"] = len(fs)
    return out
def load_ksav(path):
    k = pd.read_csv(path); k["hour"] = pd.to_datetime(k.hour, utc=True)
    k = k.set_index("hour")[["drct", "ws_ms"]].apply(pd.to_numeric, errors="coerce")
    k.index = k.index - pd.Timedelta(hours=1)   # END-of-hour label -> START of the averaging hour (hh_hourly_join.py v3 convention)
    return k[~k.index.duplicated()]
def frame(pa, k, lat, lon):
    H = pa.join(k, how="inner"); H = H[H.raw.notna() & H.drct.notna() & H.ws_ms.notna()].copy()
    loc = H.index.tz_convert(TZ); H["date"], H["hod"], H["mon"], H["ym"] = loc.date, loc.hour, loc.month, loc.strftime("%Y-%m")
    H["calm"] = H.ws_ms < 0.5; bg, bo = bearing((lat, lon), GCT), bearing((lat, lon), OT)
    H["port"] = (~H.calm) & ((angdiff(H.drct, bg) <= HALF) | (angdiff(H.drct, bo) <= HALF))
    sec = np.floor(((H.drct + 15) % 360) / 30); sec[H.calm] = 12
    spd = pd.cut(H.ws_ms, [-1, 3, 5, 99], labels=[0, 1, 2]).astype(float).fillna(0); night = ((H.hod < 7) | (H.hod >= 19)).astype(int)
    H["cell"] = (sec * 6 + spd * 2 + night).astype(int)
    for b_ in ("raw", "loc"): H[f"a_{b_}"] = H[b_] - H[b_].groupby([H.hod, H.mon]).transform("mean")
    H.attrs["bearing_gct"], H.attrs["bearing_ot"] = bg, bo
    return H
def fit(H, basis, tau, upto=None):
    d = H if upto is None else H[H.index < upto]
    post = (d.index >= tau).astype(float); X = pd.DataFrame({"portXpost": d.port.astype(float) * post, "port": d.port.astype(float)}, index=d.index)
    if post.sum() < 24 or X.portXpost.sum() < 5 or len(d) < 500: return None
    X = pd.concat([X, pd.get_dummies(d.hod.astype(str) + "_" + d.mon.astype(str), dtype=float), pd.get_dummies(d.cell, prefix="m", drop_first=True, dtype=float),
                   pd.get_dummies(d.ym, prefix="ym", drop_first=True, dtype=float)], axis=1)
    Xv, yv = X.values, d[basis].values; beta, *_ = np.linalg.lstsq(Xv, yv, rcond=None); e = yv - Xv @ beta
    k = 0; XtXi = np.linalg.pinv(Xv.T @ Xv); days = np.asarray(d.date).astype(str); order = np.argsort(days, kind="stable")
    sc = (Xv @ XtXi[k]) * e; sc = sc[order]; dsorted = days[order]; starts = np.r_[0, np.flatnonzero(dsorted[1:] != dsorted[:-1]) + 1]
    a = np.add.reduceat(sc, starts); G = len(starts); se = float(np.sqrt(G / (G - 1) * np.sum(a ** 2)))
    return dict(basis=basis, tau=str(tau.date()), n=int(len(yv)), days=G, first=str(d.index.min().date()), last=str(d.index.max().date()),
                delta=beta[k], se=se, lo=beta[k] - 1.96 * se, hi=beta[k] + 1.96 * se, port_post_h=int(X.portXpost.sum()), R2=1 - np.var(e) / np.var(yv))
def monthly(H, s):
    rows = []
    for ym, g in H.groupby("ym"):
        p, o = g[g.port], g[~g.port]
        rows.append(dict(site=s, ym=ym, n_h=len(g), n_port=len(p), n_other=len(o), port_share=len(p) / len(g),
                         excess_raw=p.a_raw.mean() - o.a_raw.mean() if len(p) >= 10 and len(o) >= 10 else np.nan,
                         excess_loc=p.a_loc.mean() - o.a_loc.mean() if len(p) >= 10 and len(o) >= 10 else np.nan, mean_raw=g.raw.mean()))
    return pd.DataFrame(rows)
def envelope(m):
    m = m.assign(year=m.ym.str[:4].astype(int), mon=m.ym.str[5:].astype(int)); rows = []
    for (s, mo), g in m.groupby(["site", "mon"]):
        g = g.dropna(subset=["excess_raw"]); cur = g[g.year == (2026 if mo <= 8 else 2025)]; prev = g[g.year < (2026 if mo <= 8 else 2025)]
        rows.append(dict(site=s, month=mo, n_prior_years=len(prev), prior_min=prev.excess_raw.min(), prior_max=prev.excess_raw.max(), prior_mean=prev.excess_raw.mean(),
                         prior_sd=prev.excess_raw.std(), latest_year=int(cur.year.iloc[0]) if len(cur) else np.nan, latest=cur.excess_raw.iloc[0] if len(cur) else np.nan,
                         inside_prior_range=bool(len(cur) and len(prev) and prev.excess_raw.min() <= cur.excess_raw.iloc[0] <= prev.excess_raw.max()),
                         z_vs_prior=((cur.excess_raw.iloc[0] - prev.excess_raw.mean()) / prev.excess_raw.std()) if len(cur) and len(prev) > 1 else np.nan))
    return pd.DataFrame(rows)
def run(frames, grid_start, grid_end, bases=("raw", "loc")):
    true, grid, summ, mon, cov = [], [], [], [], []
    for s, H in frames.items():
        cov.append(dict(site=s, sensor=SENSORS[s][0], first=str(H.index.min().date()), last=str(H.index.max().date()), hours=len(H), screen_share=round(float(H.raw.notna().mean()), 3),
                        bearing_gct=round(H.attrs["bearing_gct"], 1), bearing_ot=round(H.attrs["bearing_ot"], 1), port_share=round(float(H.port.mean()), 3)))
        mon.append(monthly(H, s))
        for b_ in bases:
            for lab, tau, upto in (("lay", T_LAY, None), ("conn", T_CONN, None)):
                r = fit(H, b_, tau, upto)
                if r: r.update(site=s, spec=lab); true.append(r)
            for tp in pd.date_range(grid_start, grid_end, freq="MS", tz=TZ):
                r = fit(H, b_, tp, upto=T_CONN)
                if r: r.update(site=s, tau_fake=str(tp.date())); grid.append(r)
    true, grid, mon = pd.DataFrame(true), pd.DataFrame(grid), pd.concat(mon, ignore_index=True)
    for (s, b_), gg in grid.groupby(["site", "basis"]):
        for lab in ("lay", "conn"):
            tr = true[(true.site == s) & (true.basis == b_) & (true.spec == lab)]
            if not len(tr): continue
            dt = float(tr.delta.iloc[0]); excl = (gg.lo > 0) | (gg.hi < 0)
            summ.append(dict(site=s, basis=b_, spec=lab, delta_true=dt, se_true=float(tr.se.iloc[0]), n_fake=len(gg), grid_mean=gg.delta.mean(), grid_sd=gg.delta.std(),
                             rank_signed_le=int((gg.delta <= dt).sum()) + 1, p_fake_le_true=float((gg.delta <= dt).mean()), share_fake_excl=float(excl.mean()),
                             share_fake_neg_excl=float((gg.hi < 0).mean()), share_fake_pos_excl=float((gg.lo > 0).mean()), most_neg_fake=str(gg.loc[gg.delta.idxmin(), "tau_fake"])))
    return true, grid, pd.DataFrame(summ), mon, envelope(mon), pd.DataFrame(cov)
def main(a):
    k = load_ksav(a.ksav); frames = {}
    for s, (sid, lat, lon) in SENSORS.items():
        pa = load_pa(a.pa_dir, sid)
        if pa is None: print(f"{s}: no pa_{sid}_*.csv in {a.pa_dir}"); continue
        frames[s] = frame(pa, k, lat, lon)
    if not frames: sys.exit("no sensor files found")
    true, grid, summ, mon, env, cov = run(frames, a.grid_start, a.grid_end); os.makedirs("met", exist_ok=True)
    true.round(4).to_csv("met/east_model_v1.csv", index=False); grid.round(4).to_csv("met/east_grid_v1.csv", index=False); summ.round(4).to_csv("met/east_grid_summary_v1.csv", index=False)
    mon.round(4).to_csv("met/east_port_excess_monthly_v1.csv", index=False); env.round(4).to_csv("met/east_envelope_v1.csv", index=False); cov.to_csv("met/east_coverage_v1.csv", index=False)
    pd.set_option("display.width", 240); pd.set_option("display.max_columns", 40)
    print("== COVERAGE"); print(cov.to_string(index=False))
    print("\n== TRUE DATES (gamma = ym, xi = none)"); print(true[["site", "basis", "spec", "tau", "n", "days", "delta", "se", "lo", "hi", "port_post_h"]].round(3).to_string(index=False))
    print("\n== GRID SUMMARY"); print(summ.round(3).to_string(index=False))
    print("\n== ENVELOPE (raw basis; latest year vs earlier years, by calendar month)"); print(env.round(2).to_string(index=False))
    print("\n== MONTHLY PORT EXCESS (raw)"); print(mon.pivot(index="ym", columns="site", values="excess_raw").round(2).to_string())
def selftest():
    import tempfile; td = tempfile.mkdtemp(); pa = os.path.join(td, "pa"); os.makedirs(pa); r = np.random.default_rng(4)
    t = pd.date_range("2023-01-01", "2026-09-30 23:00", freq="h", tz="UTC"); n = len(t); loc = t.tz_convert(TZ)
    drct = r.uniform(0, 360, n); ws = r.gamma(2, 1.6, n); base = 7 + 2 * np.sin(2 * np.pi * loc.dayofyear / 365) + r.normal(0, 2, n)
    k = pd.DataFrame({"hour": t + pd.Timedelta(hours=1), "drct": drct, "ws_ms": ws, "tmpf": 70.0}); k.to_csv(os.path.join(td, "ksav.csv"), index=False)
    for s, (sid, lat, lon) in SENSORS.items():
        bg, bo = bearing((lat, lon), GCT), bearing((lat, lon), OT); port = (ws >= 0.5) & ((angdiff(drct, bg) <= HALF) | (angdiff(drct, bo) <= HALF))
        step = -1.0 if s == "bahati" else 0.0; y = base + 1.2 * port + step * port * (t >= T_LAY) + r.normal(0, 1, n); y = np.clip(y, 0, None)
        pd.DataFrame({"time_stamp": (t.astype("int64") // 10 ** 9), "pm2.5_cf_1_a": y, "pm2.5_cf_1_b": y + r.normal(0, 0.3, n), "pm2.5_atm_a": y, "pm2.5_atm_b": y,
                      "humidity_a": r.uniform(40, 90, n), "temperature_a": 75.0, "time_utc": t.strftime("%Y-%m-%d %H:%M:%S+00:00"), "sensor_index": sid}).to_csv(os.path.join(pa, f"pa_{sid}_2021-01-01_2026-09-30.csv"), index=False)
    kk = load_ksav(os.path.join(td, "ksav.csv")); frames = {s: frame(load_pa(pa, sid), kk, lat, lon) for s, (sid, lat, lon) in SENSORS.items()}
    assert abs(frames["bahati"].index.min() - t[0]) <= pd.Timedelta(hours=1)
    true, grid, summ, mon, env, cov = run(frames, "2024-06-01", "2026-04-01", bases=("raw",))
    tb = true[(true.site == "bahati") & (true.basis == "raw") & (true.spec == "lay")].delta.iloc[0]; tv = true[(true.site == "victory") & (true.basis == "raw") & (true.spec == "lay")].delta.iloc[0]
    assert tb < -0.7 and abs(tv) < 0.3, (tb, tv)
    sb = summ[(summ.site == "bahati") & (summ.basis == "raw") & (summ.spec == "lay")].rank_signed_le.iloc[0]; assert sb <= 3, sb
    e = env[(env.site == "bahati") & (env.month == 12)].iloc[0]; assert e.n_prior_years >= 2
    print("selftest ok", len(true), len(grid), len(mon), len(env), "| bahati lay", round(tb, 2), "victory lay", round(tv, 2), "| rank", int(sb))
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "selftest": selftest()
    else:
        ap = argparse.ArgumentParser(); ap.add_argument("pa_dir"); ap.add_argument("ksav", nargs="?", default="met/ksav_hourly.csv")
        ap.add_argument("--grid-start", default="2021-01-01"); ap.add_argument("--grid-end", default="2026-04-01"); main(ap.parse_args())
