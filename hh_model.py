import os, sys
import numpy as np, pandas as pd
from scipy import stats, optimize

# hh_model v1 - FORMAL MODEL (Section 8 of hh_preliminary_analysis.tex) and TEMPO SOURCE-RECEPTOR FIELD (Section 5 on n).
# Reads only derived tables written by hh_hourly_join.py and sat_batch.py; writes hh_model_v2.csv, hh_pool_v2.csv,
# hh_tempo_field_v2.csv, hh_tempo_decay_v2.csv under C:\Users\TimothyLeung. Run from cear_8903_repo after hh_hourly_join.py.
# 1 Site model, s in {og, wv, hh}:
#     y_st = gamma_{hod,month} + f_s(sector x speed x stability) + phi_s xi_t + kappa post_t + delta_s Port_s(t) post_t
#            + psi Smoke_t + e_st,
#   f_s a 13 x 3 x 3 lookup (12 sectors + calm; speed <3, 3-5, >5 m/s; Turner A-B, C-D, E-G): the empirical omega_s.
#   xi_t in {none, Tybee anomaly, leave-one-out mean anomaly of the other three sites}: the shared regional factor.
#   The port main effect lambda_s is absorbed by f_s. Standard errors clustered by calendar day (CR1).
#   'loo' is a lower bound on |delta|: the other HH sites also see the port under NNW flow, so xi absorbs part of it.
# 2 Pooling: delta_hat_s ~ N(delta_s, se_s^2), delta_s ~ N(mu, tau^2), flat mu, half-Cauchy(0,1) tau; exact grid
#   posterior (no MCMC needed for three sites). Reports E[mu], 95% interval, P(mu<0), site posteriors, P(delta_s<0).
# 3 TEMPO field: every good 0.02-deg cell in FIELD_BOX; Down_c(t) := wind blows from the bearing cell->P within 30 deg
#   (the cell is downwind of the port). Delta_c(w) = E[n | Down_c, w] - E[n | not Down_c, not calm, w]. Decay:
#   Delta_c = A exp(-d_c / L) fitted on downwind-defined cells by window; L is the source-receptor e-folding length.
D = r"C:\Users\TimothyLeung" + "\\"
TZ = "America/New_York"
OPEN = "2026-07-15"
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223),
         "tybee": (31.994675, -80.84849)}
HH = ["ogeecheeton", "woodville", "hudson"]
P = (32.1300, -81.1450)  # Garden City Terminal, APPROXIMATE - same constant as hh_hourly_join.py
FIELD_BOX = (31.98, 32.22, -81.28, -81.00)  # S, N, W, E: port, HH cluster, I-16/I-516 approaches
HALF = 30.0

def bearing(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    x = np.sin(lo2 - lo1) * np.cos(la2)
    y = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1)
    return (np.degrees(np.arctan2(x, y)) + 360) % 360

def dist_km(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    h = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371.0 * np.arcsin(np.sqrt(h))

def angdiff(a, b):
    return np.abs((a - b + 180) % 360 - 180)

def load():
    H = pd.read_csv(D + "hh_hourly_v2.csv")
    H["t"] = pd.to_datetime(H.hour_utc, utc=True)
    loc = H.t.dt.tz_convert(TZ)
    H["date"], H["hod"], H["mon"] = loc.dt.date, loc.dt.hour, loc.dt.month
    H["post"] = (loc >= pd.Timestamp(OPEN, tz=TZ)).astype(int)
    H["calm_b"] = H.calm.astype(str).str.lower().isin(["true", "1"])
    if "smoke" in H:
        H["smoke_b"] = H.smoke.astype(str).str.lower().isin(["true", "1"]).astype(int)
    else:
        H["smoke_b"] = 0
    sec = np.floor(((H.drct + 15) % 360) / 30)
    sec[H.calm_b | H.drct.isna()] = 12
    spd = pd.cut(H.ws_ms, [-1, 3, 5, 99], labels=[0, 1, 2]).astype(float).fillna(0)
    stab = np.where(H.pg_class >= 5, 2, np.where(H.pg_class <= 2, 0, 1))
    H["met_cell"] = (sec * 9 + spd * 3 + stab).astype(int)
    for s in SITES:
        x = H[f"pm25_{s}"]
        H[f"a_{s}"] = x - x.groupby([H.hod, H.mon]).transform("mean")
    return H

def fit_site(H, s, xname):
    if xname == "none":
        xi = pd.Series(0.0, index=H.index)
    elif xname == "tybee":
        xi = H["a_tybee"]
    else:
        xi = H[[f"a_{o}" for o in SITES if o != s]].mean(axis=1, skipna=True)
    port = (~H.calm_b) & (angdiff(H.drct, bearing(SITES[s], P)) <= HALF)
    ok = H[f"pm25_{s}"].notna() & xi.notna() & H.drct.notna() & H.ws_ms.notna()
    d = H[ok]
    X = pd.DataFrame({"post": d.post, "portXpost": (port[ok] & (d.post == 1)).astype(float), "smoke": d.smoke_b}, index=d.index)
    if xname != "none":
        X.insert(0, "xi", xi[ok])
    X = pd.concat([X, pd.get_dummies(d.hod.astype(str) + "_" + d.mon.astype(str), dtype=float),
                   pd.get_dummies(d.met_cell, prefix="m", drop_first=True, dtype=float)], axis=1)
    Xv, yv = X.values, d[f"pm25_{s}"].values
    beta, *_ = np.linalg.lstsq(Xv, yv, rcond=None)
    e = yv - Xv @ beta
    k = list(X.columns).index("portXpost")
    XtXi = np.linalg.pinv(Xv.T @ Xv)
    groups = pd.Series(np.arange(len(d))).groupby(np.asarray(d.date)).apply(np.array)
    a = np.array([XtXi[k] @ (Xv[ix].T @ e[ix]) for ix in groups.values])
    G = len(groups)
    se = float(np.sqrt(G / (G - 1) * np.sum(a ** 2)))
    return {"site": s, "xi": xname, "n": int(len(yv)), "days": G, "delta": beta[k], "se": se,
            "lo": beta[k] - 1.96 * se, "hi": beta[k] + 1.96 * se,
            "phi": beta[list(X.columns).index("xi")] if xname != "none" else np.nan,
            "R2": 1 - np.var(e) / np.var(yv), "port_post_h": int(X.portXpost.sum())}

def pool(r):
    d, s = r.delta.values, r.se.values
    taus, mus = np.linspace(1e-3, 3, 600), np.linspace(-5, 4, 900)
    T, M = np.meshgrid(taus, mus, indexing="ij")
    lp = stats.halfcauchy.logpdf(T, scale=1.0)
    for di, si in zip(d, s):
        lp = lp + stats.norm.logpdf(di, M, np.sqrt(T ** 2 + si ** 2))
    p = np.exp(lp - lp.max()); p /= p.sum()
    pm = p.sum(0); cdf = np.cumsum(pm)
    out = {"xi": r.xi.iloc[0], "mu": float((pm * mus).sum()), "mu_lo": float(mus[np.searchsorted(cdf, .025)]),
           "mu_hi": float(mus[np.searchsorted(cdf, .975)]), "P_mu_neg": float(pm[mus < 0].sum()),
           "tau_median": float(taus[np.searchsorted(np.cumsum(p.sum(1)), .5)])}
    rng = np.random.default_rng(8903)
    idx = rng.choice(p.size, 20000, p=p.ravel())
    Tf, Mf = T.ravel()[idx], M.ravel()[idx]
    for di, si, site in zip(d, s, r.site):
        V = 1 / (1 / si ** 2 + 1 / Tf ** 2)
        draw = rng.normal(V * (di / si ** 2 + Mf / Tf ** 2), np.sqrt(V))
        out[f"{site}_post"] = float(draw.mean())
        out[f"{site}_lo"], out[f"{site}_hi"] = map(float, np.percentile(draw, [2.5, 97.5]))
        out[f"{site}_P_neg"] = float((draw < 0).mean())
    return out

def tempo_field(H):
    f = D + "sat_tempo\\pixels.csv.gz"
    if not os.path.exists(f):
        print("  (no sat_tempo\\pixels.csv.gz; TEMPO field skipped)")
        return
    S_, N_, W_, E_ = FIELD_BOX
    parts = []
    for ch in pd.read_csv(f, compression="gzip", usecols=["time_utc", "lat", "lon", "no2_trop", "good"], chunksize=500_000):
        ch = ch[ch.good.astype(str).str.lower().isin(["true", "1"]) & ch.lat.between(S_, N_) & ch.lon.between(W_, E_)]
        if len(ch):
            parts.append(ch)
    T = pd.concat(parts, ignore_index=True)
    T["hour"] = pd.to_datetime(T.time_utc, format="mixed", utc=True).dt.floor("h")
    met = H.set_index("t")[["drct", "calm_b", "win"]] if "win" in H else H.set_index("t")[["drct", "calm_b"]]
    T = T.join(met, on="hour").dropna(subset=["drct"])
    T["no2"] = T.no2_trop / 1e15
    cells = T[["lat", "lon"]].drop_duplicates().reset_index(drop=True)
    cells["d_km"] = dist_km((cells.lat.values, cells.lon.values), (np.full(len(cells), P[0]), np.full(len(cells), P[1])))
    cells["b_cell_to_P"] = bearing((cells.lat.values, cells.lon.values), (np.full(len(cells), P[0]), np.full(len(cells), P[1])))
    T = T.merge(cells, on=["lat", "lon"])
    T["down"] = (~T.calm_b.astype(bool)) & (angdiff(T.drct, T.b_cell_to_P) <= HALF)
    T["win"] = T["win"].fillna("other") if "win" in T else "all"
    rows = []
    for w, g in list(T.groupby("win")) + [("all", T)]:
        a = g[~g.calm_b.astype(bool)].groupby(["lat", "lon", "down"]).no2.agg(["mean", "size"]).unstack("down")
        a.columns = [f"{x}_{'down' if y else 'other'}" for x, y in a.columns]
        a = a.dropna()
        a = a[(a["size_down"] >= 15) & (a["size_other"] >= 15)].reset_index()
        a["delta"] = a.mean_down - a.mean_other
        a["win"] = w
        rows.append(a)
    F = pd.concat(rows, ignore_index=True).merge(cells, on=["lat", "lon"])
    F.to_csv(D + "hh_tempo_field_v2.csv", index=False)
    dec = []
    for w, g in F.groupby("win"):
        g = g[g.d_km.between(1, 25)]
        if len(g) < 8:
            continue
        fn = lambda d, A, L: A * np.exp(-d / L)
        try:
            (A, L), cov = optimize.curve_fit(fn, g.d_km, g.delta, p0=[1.0, 5.0], bounds=([0, 0.2], [20, 200]))
            seA, seL = np.sqrt(np.diag(cov))
        except Exception:
            A = L = seA = seL = np.nan
        near = g[g.d_km <= 6].delta.mean()
        far = g[g.d_km >= 15].delta.mean()
        dec.append({"win": w, "cells": len(g), "A_1e15": A, "A_se": seA, "L_km": L, "L_se": seL,
                    "delta_near_le6km": near, "delta_far_ge15km": far})
    Dk = pd.DataFrame(dec)
    Dk.to_csv(D + "hh_tempo_decay_v2.csv", index=False)
    print("\nTEMPO source-receptor field: Delta_c = E[n|cell downwind of P] - E[n|other non-calm], 1e15 molec/cm2;")
    print("  decay Delta_c = A exp(-d/L) over cells 1-25 km from P:")
    print(Dk.round(2).to_string(index=False))
    for s in HH:
        la, lo = SITES[s]
        c = F[(F.win == "all")].assign(dd=lambda x: (x.lat - la) ** 2 + (x.lon - lo) ** 2).nsmallest(1, "dd")
        if len(c):
            print(f"  {s:12s} cell {c.lat.iloc[0]:.2f},{c.lon.iloc[0]:.2f} d={c.d_km.iloc[0]:.1f} km  Delta={c.delta.iloc[0]:.2f}")

def main():
    H = load()
    if "win" not in H:
        H["win"] = "all"
    rows = [fit_site(H, s, x) for s in HH for x in ("none", "tybee", "loo")]
    R = pd.DataFrame(rows)
    R.to_csv(D + "hh_model_v2.csv", index=False)
    print("Section 8 site model: delta_s = Port_s x post, f_s lookup (13x3x3), hod x month FE, day-clustered SE")
    print(R.round(3).to_string(index=False))
    Pq = pd.DataFrame([pool(R[R.xi == x]) for x in ("none", "tybee", "loo")])
    Pq.to_csv(D + "hh_pool_v2.csv", index=False)
    print("\nhierarchical pooling across og/wv/hh (normal-normal, half-Cauchy(0,1) on tau, exact grid):")
    print(Pq.round(3).T.to_string(header=False))
    tempo_field(H)
    print("\nwrote hh_model_v2.csv, hh_pool_v2.csv, hh_tempo_field_v2.csv, hh_tempo_decay_v2.csv")

if __name__ == "__main__":
    main()
