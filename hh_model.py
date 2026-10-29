import os, sys
import numpy as np, pandas as pd
from scipy import stats, optimize

# hh_model v2 - FORMAL MODEL (Section 7 of hh_preliminary_analysis.tex) and TEMPO SOURCE-RECEPTOR FIELD (Section 5 on n).
# Reads derived tables written by hh_hourly_join.py and sat_batch.py; writes hh_model_v2.csv, hh_pool_v2.csv,
# hh_tempo_field_v2.csv, hh_tempo_decay_v2.csv, hh_tempo_placebo_v2.csv under C:\Users\TimothyLeung.
# 1 Site model, s in {og, wv, hh}:
#     y_st = gamma_{hod,month} + f_s(sector x speed x stability) + phi_s xi_t + kappa post_t + delta_s Port_s(t) post_t
#            + psi Smoke_t + e_st,
#   f_s a 13 x 3 x 3 lookup (12 sectors + calm; speed <3, 3-5, >5 m/s; Turner A-B, C-D, E-G): the empirical omega_s.
#   xi_t in {none, Tybee anomaly, leave-one-out mean anomaly of the other three sites}. CR1 SE clustered by day.
#   'none' bounds |delta| above; 'loo' bounds it below (other HH sites also see the port under NNW flow).
# 2 Pooling: delta_hat_s ~ N(delta_s, se_s^2), delta_s ~ N(mu, tau^2), flat mu, half-Cauchy(0,1) tau; exact grid.
# 3 TEMPO field. For a candidate source Q and each good 0.02-deg cell c in FIELD_BOX: Down_c^Q(t) := wind blows from
#   bearing(c -> Q) within 30 deg. Delta_c^Q(w) = E[n | Down, w] - E[n | not Down, not calm, w].
#   Decay fit Delta = A exp(-d/L) on 1-25 km; L at the upper bound means no decay is identified.
#   Near-far contrast NF^Q = mean Delta (d <= 6 km) - mean Delta (15 <= d <= 25 km).
#   Placebo test: NF at P (Garden City Terminal) vs NF at 8 placebo points 10 km from P. P is identified as a resolved
#   point source only if NF^P exceeds every placebo NF.
D = os.path.dirname(os.path.abspath(__file__)) + os.sep
TZ = "America/New_York"
OPEN = "2026-07-15"
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223),
         "tybee": (31.994675, -80.84849)}
HH = ["ogeecheeton", "woodville", "hudson"]
P = (32.1300, -81.1450)  # Garden City Terminal, APPROXIMATE - same constant as hh_hourly_join.py
FIELD_BOX = (31.90, 32.36, -81.42, -80.88)  # S, N, W, E: 25 km around P plus placebo ring
HALF, L_MAX = 30.0, 200.0

def bearing(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    x = np.sin(lo2 - lo1) * np.cos(la2)
    y = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1)
    return (np.degrees(np.arctan2(x, y)) + 360) % 360

def dist_km(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    h = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371.0 * np.arcsin(np.sqrt(h))

def offset(p, km, brg):
    la, lo, b = np.radians(p[0]), np.radians(p[1]), np.radians(brg)
    r = km / 6371.0
    la2 = np.arcsin(np.sin(la) * np.cos(r) + np.cos(la) * np.sin(r) * np.cos(b))
    lo2 = lo + np.arctan2(np.sin(b) * np.sin(r) * np.cos(la), np.cos(r) - np.sin(la) * np.sin(la2))
    return float(np.degrees(la2)), float(np.degrees(lo2))

def angdiff(a, b):
    return np.abs((a - b + 180) % 360 - 180)

def load():
    H = pd.read_csv(D + "hh_hourly_v2.csv")
    H["t"] = pd.to_datetime(H.hour_utc, utc=True)
    loc = H.t.dt.tz_convert(TZ)
    H["date"], H["hod"], H["mon"] = loc.dt.date, loc.dt.hour, loc.dt.month
    H["post"] = (loc >= pd.Timestamp(OPEN, tz=TZ)).astype(int)
    H["calm_b"] = H.calm.astype(str).str.lower().isin(["true", "1"])
    H["smoke_b"] = H.smoke.astype(str).str.lower().isin(["true", "1"]).astype(int) if "smoke" in H else 0
    if "win" not in H:
        H["win"] = "all"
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

def field_for(T, cells, Q, label):
    cd = dist_km((cells.lat.values, cells.lon.values), (np.full(len(cells), Q[0]), np.full(len(cells), Q[1])))
    cb = bearing((cells.lat.values, cells.lon.values), (np.full(len(cells), Q[0]), np.full(len(cells), Q[1])))
    cmap = pd.DataFrame({"cid": cells.cid, "d_km": cd, "b": cb}).set_index("cid")
    d_km, b = cmap.d_km.reindex(T.cid).values, cmap.b.reindex(T.cid).values
    keep = (d_km <= 25) & ~T.calm_b.values
    U = T.loc[keep, ["cid", "win", "no2"]].copy()
    U["down"] = angdiff(T.drct.values[keep], b[keep]) <= HALF
    out = []
    for w, g in list(U.groupby("win")) + [("all", U)]:
        a = g.groupby(["cid", "down"]).no2.agg(["mean", "size"]).unstack("down")
        a.columns = [f"{x}_{'down' if y else 'other'}" for x, y in a.columns]
        if "mean_down" not in a or "mean_other" not in a:
            continue
        a = a.dropna()
        a = a[(a["size_down"] >= 15) & (a["size_other"] >= 15)].reset_index()
        a["delta"], a["win"], a["source"] = a.mean_down - a.mean_other, w, label
        a["d_km"] = cmap.d_km.reindex(a.cid).values
        out.append(a)
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()

def decay(F):
    rows = []
    for (src, w), g in F.groupby(["source", "win"]):
        g = g[g.d_km.between(1, 25)]
        near, far = g[g.d_km <= 6].delta.mean(), g[g.d_km >= 15].delta.mean()
        A = L = seA = seL = np.nan
        if len(g) >= 8:
            try:
                (A, L), cov = optimize.curve_fit(lambda d, A, L: A * np.exp(-d / L), g.d_km, g.delta,
                                                 p0=[1.0, 5.0], bounds=([0, 0.2], [20, L_MAX]))
                seA, seL = np.sqrt(np.diag(cov))
            except Exception:
                pass
        rows.append({"source": src, "win": w, "cells": len(g), "A_1e15": A, "A_se": seA, "L_km": L, "L_se": seL,
                     "L_at_bound": bool(np.isfinite(L) and L >= 0.99 * L_MAX),
                     "delta_near_le6km": near, "delta_far_15_25km": far, "near_minus_far": near - far})
    return pd.DataFrame(rows)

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
    T = T.join(H.set_index("t")[["drct", "calm_b", "win"]], on="hour").dropna(subset=["drct"])
    T["calm_b"] = T.calm_b.astype(bool)
    T["no2"] = T.no2_trop / 1e15
    cells = T[["lat", "lon"]].drop_duplicates().reset_index(drop=True)
    cells["cid"] = np.arange(len(cells))
    T = T.merge(cells, on=["lat", "lon"])
    sources = {"P": P}
    sources.update({f"placebo_{int(bb):03d}": offset(P, 10.0, bb) for bb in range(0, 360, 45)})
    F = pd.concat([field_for(T, cells, Q, k) for k, Q in sources.items()], ignore_index=True)
    F = F.merge(cells, on="cid")
    F.to_csv(D + "hh_tempo_field_v2.csv", index=False)
    Dk = decay(F)
    Dk.to_csv(D + "hh_tempo_decay_v2.csv", index=False)
    print("\nTEMPO field: Delta_c^Q = E[n|cell downwind of Q] - E[n|other non-calm], 1e15 molec/cm2")
    print("  source P (Garden City Terminal), by window:")
    print(Dk[Dk.source == "P"].round(2).to_string(index=False))
    pl = Dk[Dk.win == "all"].set_index("source").near_minus_far
    rank = int((pl.drop("P") >= pl["P"]).sum())
    print(f"\n  placebo test (window 'all'): near-far at P = {pl['P']:.2f}; placebos >= P: {rank} of {len(pl) - 1}")
    print(pl.round(2).to_string())
    pd.DataFrame({"source": pl.index, "near_minus_far": pl.values, "P_rank_ge": rank}).to_csv(D + "hh_tempo_placebo_v2.csv", index=False)
    for s in HH:
        la, lo = SITES[s]
        c = F[(F.win == "all") & (F.source == "P")].assign(dd=lambda x: (x.lat - la) ** 2 + (x.lon - lo) ** 2).nsmallest(1, "dd")
        if len(c):
            print(f"  {s:12s} cell {c.lat.iloc[0]:.2f},{c.lon.iloc[0]:.2f} d={c.d_km.iloc[0]:.1f} km  Delta={c.delta.iloc[0]:.2f}")

def main():
    H = load()
    R = pd.DataFrame([fit_site(H, s, x) for s in HH for x in ("none", "tybee", "loo")])
    R.to_csv(D + "hh_model_v2.csv", index=False)
    print("Section 7 site model: delta_s = Port_s x post, f_s lookup (13x3x3), hod x month FE, day-clustered SE")
    print(R.round(3).to_string(index=False))
    Pq = pd.DataFrame([pool(R[R.xi == x]) for x in ("none", "tybee", "loo")])
    Pq.to_csv(D + "hh_pool_v2.csv", index=False)
    print("\nhierarchical pooling across og/wv/hh (normal-normal, half-Cauchy(0,1) on tau, exact grid):")
    print(Pq.round(3).T.to_string(header=False))
    tempo_field(H)
    print("\nwrote hh_model_v2.csv, hh_pool_v2.csv, hh_tempo_field_v2.csv, hh_tempo_decay_v2.csv, hh_tempo_placebo_v2.csv")

if __name__ == "__main__":
    main()
