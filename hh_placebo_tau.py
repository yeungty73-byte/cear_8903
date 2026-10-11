"""hh_placebo_tau.py v0.1 -- CEAR CS 8903, 2026-10-10 (chat v1.0.13)
Placebo opening dates for the sector x post interaction of eq:site. The exact fit_site() of hh_model.py (raw PurpleAir; met-cell and
hour x month fixed effects; smoke; xi in {none, Tybee anomaly}; CR1 by day) is run on data BEFORE the true opening (hour_utc < 2026-07-15)
with fake tau in {2025-07-15, 2025-09-01, 2025-11-01, 2026-01-15, 2026-04-01}, for og, wv and the AQS T640 at 13-051-1002 (fem1002), and
compared with the true-tau fit on the full span. Inputs: hh_hourly_v2.csv; T640 hourly from met/aqs_hourly/h_88101_*.csv.gz (or the wide
met/aqs_hourly_chatham_v1.csv). Output: met/hh_placebo_tau_v1.csv.
Result (10-10): fake tau 2025-11-01 gives fem1002 -1.15 +- 0.43 and og -0.70 +- 0.30 (both CIs exclude 0), the same size and sign as the
true-tau estimates (-1.19 +- 0.55; -0.80 +- 0.30); fake 2025-09-01 gives og -0.72 +- 0.37. With a 13-month pre-period the post dummy for a
late-2025 fake tau is identified from Jun-Jul 2026 vs Jun-Jul 2025 inside the calendar-month effects: the port-sector excess was already
lower in early summer 2026 than in 2025, before the connector opened. The interaction therefore does not date the change to tau.
"""
import glob, os, sys, numpy as np, pandas as pd
TZ = "America/New_York"; HALF = 30.0; TRUE_TAU = "2026-07-15"
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223), "tybee": (31.994675, -80.84849), "fem1002": (32.090779, -81.130222)}
P = (32.1300, -81.1450)
def bearing(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1])); x = np.sin(lo2 - lo1) * np.cos(la2); y = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1); return (np.degrees(np.arctan2(x, y)) + 360) % 360
def angdiff(a, b): return np.abs((a - b + 180) % 360 - 180)
def load_fem():
    fs = sorted(glob.glob("met/aqs_hourly/h_88101_*.csv.gz"))
    if fs:
        a = pd.concat([pd.read_csv(f, dtype={"site": str, "param": str}) for f in fs]); a = a[(a.duration == "1 HOUR") & (a.site == "1002")]
        return a.assign(t=pd.to_datetime(a.datetime_gmt, utc=True)).set_index("t")["value"].astype(float)
    a = pd.read_csv("met/aqs_hourly_chatham_v1.csv", dtype={"site": str, "param": str}); a = a[(a.param == "88101") & (a.duration == "1 HOUR") & (a.site == "1002")]
    return a.assign(t=pd.to_datetime(a.datetime_gmt, utc=True)).set_index("t")["value"].astype(float)
def prep(path="hh_hourly_v2.csv"):
    H = pd.read_csv(path); H["t"] = pd.to_datetime(H.hour_utc, utc=True); H["pm25_fem1002"] = H.t.map(load_fem())
    loc = H.t.dt.tz_convert(TZ); H["date"], H["hod"], H["mon"] = loc.dt.date, loc.dt.hour, loc.dt.month
    H["calm_b"] = H.calm.astype(str).str.lower().isin(["true", "1"]); H["smoke_b"] = H.smoke.astype(str).str.lower().isin(["true", "1"]).astype(int)
    sec = np.floor(((H.drct + 15) % 360) / 30); sec[H.calm_b | H.drct.isna()] = 12
    spd = pd.cut(H.ws_ms, [-1, 3, 5, 99], labels=[0, 1, 2]).astype(float).fillna(0); stab = np.where(H.pg_class >= 5, 2, np.where(H.pg_class <= 2, 0, 1))
    H["met_cell"] = (sec * 9 + spd * 3 + stab).astype(int)
    for q in SITES: x = H[f"pm25_{q}"]; H[f"a_{q}"] = x - x.groupby([H.hod, H.mon]).transform("mean")
    return H
def fit(D, s, xname, tau):
    D = D.copy(); D["post"] = (D.t.dt.tz_convert(TZ) >= pd.Timestamp(tau, tz=TZ)).astype(int)
    xi = pd.Series(0.0, index=D.index) if xname == "none" else D["a_tybee"]
    port = (~D.calm_b) & (angdiff(D.drct, bearing(SITES[s], P)) <= HALF)
    ok = D[f"pm25_{s}"].notna() & xi.notna() & D.drct.notna() & D.ws_ms.notna(); d = D[ok]
    X = pd.DataFrame({"post": d.post, "portXpost": (port[ok] & (d.post == 1)).astype(float), "smoke": d.smoke_b}, index=d.index)
    if xname != "none": X.insert(0, "xi", xi[ok])
    X = pd.concat([X, pd.get_dummies(d.hod.astype(str) + "_" + d.mon.astype(str), dtype=float), pd.get_dummies(d.met_cell, prefix="m", drop_first=True, dtype=float)], axis=1)
    Xv, yv = X.values, d[f"pm25_{s}"].values; beta, *_ = np.linalg.lstsq(Xv, yv, rcond=None); e = yv - Xv @ beta
    k = list(X.columns).index("portXpost"); XtXi = np.linalg.pinv(Xv.T @ Xv)
    groups = pd.Series(np.arange(len(d))).groupby(np.asarray(d.date)).apply(np.array)
    aa = np.array([XtXi[k] @ (Xv[ix].T @ e[ix]) for ix in groups.values]); G = len(groups); se = float(np.sqrt(G / (G - 1) * np.sum(aa ** 2)))
    return dict(site=s, xi=xname, tau=tau, n=len(yv), days=G, delta=beta[k], se=se, lo=beta[k] - 1.96 * se, hi=beta[k] + 1.96 * se, port_post_h=int(X.portXpost.sum()))
if __name__ == "__main__":
    H = prep(sys.argv[1] if len(sys.argv) > 1 else "hh_hourly_v2.csv"); pre = H[H.t < pd.Timestamp(TRUE_TAU, tz="UTC")]; rows = []
    for tau in ["2025-07-15", "2025-09-01", "2025-11-01", "2026-01-15", "2026-04-01"]:
        for s in ["fem1002", "ogeecheeton", "woodville"]:
            for x in ["none", "tybee"]: rows.append(dict(kind="placebo_pre_only", **fit(pre, s, x, tau)))
    for s in ["fem1002", "ogeecheeton", "woodville"]:
        for x in ["none", "tybee"]: rows.append(dict(kind="true", **fit(H, s, x, TRUE_TAU)))
    R = pd.DataFrame(rows); os.makedirs("met", exist_ok=True); R.round(4).to_csv("met/hh_placebo_tau_v1.csv", index=False); print(R.round(3).to_string())
