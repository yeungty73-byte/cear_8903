"""hh_model_ym.py v0.1 -- CEAR CS 8903, 2026-10-11 (chat v1.0.14). hh_model v3 for the two-year pre-period.
Purpose. With thirteen months of pre-opening data the sector x post interaction of eq:site is identified from a few summer-against-summer
contrasts, and fictitious opening dates return 'significant' interactions of both signs (met/hh_placebo_tau_v1.csv). The PurpleAir
back-pull to 2024-06 doubles the pre-period. This script asks the question that data can answer: does the port-sector x post interaction
survive when the time effects are freed from the calendar-month structure, and does the true opening date stand out against every other
month as a fictitious opening date?
Model. y_st = gamma + f_s(sector x speed x stability) + phi_s xi_t + kappa post_t + delta_s Port_s(t) post_t + psi smoke_t + e_st, with
  gamma = 'cm' : hour-of-day x calendar-month (hh_model.py's specification; post main effect kept), or
  gamma = 'ym' : hour-of-day x calendar-month PLUS year-month level effects (post main effect dropped -- it is absorbed; delta_s is then the
                 change in the within-month port-minus-other contrast at tau, which no year-level shift can mimic).
  CR1 day-clustered SE, as in hh_model.fit_site. Wind = KSAV aligned to the PM hour (hh_hourly_join.py v3).
Placebo grid. For every first-of-month tau' from --grid-start to --grid-end, the model is fitted on data before the TRUE opening with
  post' = 1{t >= tau'}. Summary per site x gamma: the true-tau delta, the grid's mean and sd, the rank of |delta_true| among |delta'|, the
  share of fictitious dates whose interval excludes zero (either sign), and a randomisation p = share of |delta'| >= |delta_true|.
Reading rule. The design dates the difference to tau only if the true date ranks at or near the top of the grid under gamma = 'ym' AND the
  grid's excluding-zero share is small. A grid that excludes zero on many dates, in either sign, is evidence against the design.
Inputs:  hh_hourly_v2.csv (v3 join; the 2024-06..2025-06 PurpleAir files must be on disk before the join is re-run);
         optional met/aqs_hourly/h_88101_*.csv.gz for the T640 as receptor 'la'.
Outputs: met/hh_model_ym_v1.csv, met/hh_placebo_grid_v1.csv, met/hh_placebo_grid_summary_v1.csv
Usage:   python hh_model_ym.py [hh_hourly_v2.csv] [--grid-start 2024-08-01] [--grid-end 2026-04-01] [--xi tybee]   |   python hh_model_ym.py selftest
"""
import argparse, glob, os, sys, numpy as np, pandas as pd
TZ = "America/New_York"; OPEN = pd.Timestamp("2026-07-15", tz=TZ); HALF = 30.0; P = (32.1300, -81.1450)
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223),
         "tybee": (31.994675, -80.84849), "la": (32.090779, -81.130222)}
RECEPTORS = ["ogeecheeton", "woodville", "hudson", "la"]
def bearing(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    x = np.sin(lo2 - lo1) * np.cos(la2); y = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1)
    return (np.degrees(np.arctan2(x, y)) + 360) % 360
def angdiff(a, b): return np.abs((a - b + 180) % 360 - 180)
def load(path):
    H = pd.read_csv(path); H["t"] = pd.to_datetime(H.hour_utc, utc=True); loc = H.t.dt.tz_convert(TZ)
    H["date"], H["hod"], H["mon"], H["ym"] = loc.dt.date, loc.dt.hour, loc.dt.month, loc.dt.strftime("%Y-%m")
    H["calm_b"] = H.calm.astype(str).str.lower().isin(["true", "1"])
    H["smoke_b"] = H.smoke.astype(str).str.lower().isin(["true", "1"]).astype(int) if "smoke" in H else 0
    sec = np.floor(((H.drct + 15) % 360) / 30); sec[H.calm_b | H.drct.isna()] = 12
    spd = pd.cut(H.ws_ms, [-1, 3, 5, 99], labels=[0, 1, 2]).astype(float).fillna(0)
    stab = np.where(H.pg_class >= 5, 2, np.where(H.pg_class <= 2, 0, 1))
    H["met_cell"] = (sec * 9 + spd * 3 + stab).astype(int)
    if "pm25_la" not in H and glob.glob("met/aqs_hourly/h_88101_*.csv.gz"):
        from hh_store import read_gz_glob
        a = read_gz_glob("met/aqs_hourly/h_88101_*.csv.gz", dtype={"site": str, "param": str})
        a = a[(a.site == "1002") & (a.duration == "1 HOUR") & (a.poc == 3)]
        fem = pd.Series(pd.to_numeric(a.value, errors="coerce").values, index=pd.to_datetime(a.datetime_gmt, format="%Y-%m-%dT%H", utc=True)).groupby(level=0).mean()
        H["pm25_la"] = H.t.map(fem)
    for s in SITES:
        if f"pm25_{s}" in H: H[f"a_{s}"] = H[f"pm25_{s}"] - H[f"pm25_{s}"].groupby([H.hod, H.mon]).transform("mean")
    return H
def fit(H, s, xname, gamma, tau, upto=None):
    d = H if upto is None else H[H.t < upto]
    if f"pm25_{s}" not in d: return None
    xi = pd.Series(0.0, index=d.index) if xname == "none" else d["a_tybee"]
    post = (d.t >= tau).astype(float)
    port = (~d.calm_b) & (angdiff(d.drct, bearing(SITES[s], P)) <= HALF)
    ok = d[f"pm25_{s}"].notna() & xi.notna() & d.drct.notna() & d.ws_ms.notna()
    d = d[ok]; post = post[ok]; port = port[ok]; xi = xi[ok]
    if post.sum() < 24 or (port & (post == 1)).sum() < 5 or len(d) < 500: return None
    X = pd.DataFrame({"portXpost": (port & (post == 1)).astype(float), "smoke": d.smoke_b}, index=d.index)
    if gamma == "cm": X.insert(0, "post", post)
    if xname != "none": X.insert(0, "xi", xi)
    blocks = [X, pd.get_dummies(d.hod.astype(str) + "_" + d.mon.astype(str), dtype=float), pd.get_dummies(d.met_cell, prefix="m", drop_first=True, dtype=float)]
    if gamma == "ym": blocks.append(pd.get_dummies(d.ym, prefix="ym", drop_first=True, dtype=float))
    X = pd.concat(blocks, axis=1); Xv, yv = X.values, d[f"pm25_{s}"].values
    beta, *_ = np.linalg.lstsq(Xv, yv, rcond=None); e = yv - Xv @ beta
    k = list(X.columns).index("portXpost"); XtXi = np.linalg.pinv(Xv.T @ Xv)
    groups = pd.Series(np.arange(len(d))).groupby(np.asarray(d.date)).apply(np.array)
    a = np.array([XtXi[k] @ (Xv[ix].T @ e[ix]) for ix in groups.values]); G = len(groups); se = float(np.sqrt(G / (G - 1) * np.sum(a ** 2)))
    return dict(site=s, xi=xname, gamma=gamma, tau=str(tau.date()), n=int(len(yv)), days=G, first=str(d.t.min().date()), last=str(d.t.max().date()),
                delta=beta[k], se=se, lo=beta[k] - 1.96 * se, hi=beta[k] + 1.96 * se, port_post_h=int(X.portXpost.sum()), R2=1 - np.var(e) / np.var(yv))
def run(H, grid_start, grid_end, xis=("none", "tybee")):
    rows = [r for s in RECEPTORS for x in xis for g in ("cm", "ym") if (r := fit(H, s, x, g, OPEN))]
    true = pd.DataFrame(rows)
    dates = pd.date_range(grid_start, grid_end, freq="MS", tz=TZ); grid = []
    for s in RECEPTORS:
        for g in ("cm", "ym"):
            for tp in dates:
                r = fit(H, s, "tybee", g, tp, upto=OPEN)
                if r: r["kind"] = "placebo_pre_only"; grid.append(r)
    grid = pd.DataFrame(grid); summ = []
    for (s, g), gg in grid.groupby(["site", "gamma"]):
        tr = true[(true.site == s) & (true.gamma == g) & (true.xi == "tybee")]
        if not len(tr): continue
        dt = float(tr.delta.iloc[0]); excl = ((gg.lo > 0) | (gg.hi < 0))
        summ.append(dict(site=s, gamma=g, delta_true=dt, se_true=float(tr.se.iloc[0]), n_fake_dates=len(gg), grid_mean=gg.delta.mean(), grid_sd=gg.delta.std(),
                         rank_abs_true=int((gg.delta.abs() >= abs(dt)).sum()) + 1, p_randomisation=float((gg.delta.abs() >= abs(dt)).mean()),
                         share_fake_excluding_zero=float(excl.mean()), share_fake_neg_excl=float((gg.hi < 0).mean()), share_fake_pos_excl=float((gg.lo > 0).mean()),
                         most_negative_fake=str(gg.loc[gg.delta.idxmin(), "tau"]), most_positive_fake=str(gg.loc[gg.delta.idxmax(), "tau"])))
    return true, grid, pd.DataFrame(summ)
def main(a):
    H = load(a.path); pre = H[H.t < OPEN]
    print(f"rows {len(H)}; pre-opening span {pre.t.min().date()} .. {pre.t.max().date()}; receptors with data:", [s for s in RECEPTORS if f"pm25_{s}" in H and H[f"pm25_{s}"].notna().any()])
    true, grid, summ = run(H, a.grid_start, a.grid_end)
    os.makedirs("met", exist_ok=True)
    true.round(4).to_csv("met/hh_model_ym_v1.csv", index=False); grid.round(4).to_csv("met/hh_placebo_grid_v1.csv", index=False); summ.round(4).to_csv("met/hh_placebo_grid_summary_v1.csv", index=False)
    pd.set_option("display.width", 250)
    print("\n== TRUE TAU"); print(true.round(3).to_string(index=False)); print("\n== PLACEBO GRID SUMMARY"); print(summ.round(3).to_string(index=False))
    print("\n== GRID (xi = tybee)"); print(grid.pivot_table(index="tau", columns=["site", "gamma"], values="delta").round(2).to_string())
def selftest():
    r = np.random.default_rng(5); t = pd.date_range("2024-06-01", "2026-09-30 23:00", freq="h", tz="UTC"); n = len(t)
    drct = r.uniform(0, 360, n); ws = r.gamma(2, 1.6, n); loc = t.tz_convert(TZ)
    port_og = (angdiff(drct, bearing(SITES["ogeecheeton"], P)) <= HALF) & (ws >= 0.5); post = np.asarray(t >= OPEN)
    base = 6 + 1.5 * np.sin(2 * np.pi * loc.dayofyear / 365) + r.normal(0, 1.5, n)
    H = pd.DataFrame(dict(hour_utc=t, drct=drct, ws_ms=ws, calm=ws < 0.5, smoke=False, pg_class=r.integers(1, 7, n)))
    H["pm25_tybee"] = base + r.normal(0, 0.5, n); H["pm25_ogeecheeton"] = base + 1.0 * port_og - 1.2 * port_og * post + r.normal(0, 1, n)
    H["pm25_woodville"] = base + r.normal(0, 1, n); H["pm25_hudson"] = np.nan
    H.to_csv("/tmp/_h.csv", index=False); H2 = load("/tmp/_h.csv")
    true, grid, summ = run(H2, "2024-09-01", "2026-04-01", xis=("tybee",))
    og = true[(true.site == "ogeecheeton")]; assert (og.delta < -0.6).all(), og
    so = summ[summ.site == "ogeecheeton"]; assert (so.rank_abs_true <= 2).all() and (so.p_randomisation < 0.1).all(), so
    print("selftest ok", len(true), len(grid), len(summ), "og delta cm/ym:", og.delta.round(2).tolist(), "rank:", so.rank_abs_true.tolist())
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "selftest": selftest()
    else:
        ap = argparse.ArgumentParser(); ap.add_argument("path", nargs="?", default="hh_hourly_v2.csv"); ap.add_argument("--grid-start", default="2024-08-01"); ap.add_argument("--grid-end", default="2026-04-01")
        main(ap.parse_args())
