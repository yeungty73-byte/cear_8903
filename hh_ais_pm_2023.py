r"""hh_ais_pm_2023.py v0.1.1 -- 2026-10-20 CEAR v1.0.31. Daily link between the Savannah-reach ship traffic (met\ais_hourly_2023_v1.csv,
hh_ais_bulk v0.1.3) and PM2.5 at 1002 (met\aqs_daily\d_1999_2026_plus_epd_v1.csv), with KSAV 2023 wind, 2023 only.
v0.1.1: KSAV is read in its actual form -- the IEM ASOS export in met\ksav_YYYY.csv (station, valid, lon, lat, elevation, tmpf, dwpf,
relh, drct, sknt, gust, p01i, alti, mslp, vsby, skyc1, skyl1, wxcodes); v0.1 guessed column names instead of reading the inventory
(TL's correction, 2026-10-20 04:57 CDT). Rules fixed before the run (METHOD_NOTES FW, FX):
  V1  exposure per day = vessel-hours by class: moving (SOG >= 0.5 kn) and hotelling (SOG < 0.5) cargo and tanker, summed over the
      hour x class rows; a day with fewer than 20 hours present is dropped (receiver gap, A3), never imputed.
  V2  model: log PM = b0 + b_cm z(cargo moving) + b_ch z(cargo hotelling) + b_t z(tanker) + b_w z(wind speed) + b_port port-sector share
      + b_wet 1[precip] + cos + sin (one harmonic) + weekday dummies; Bayesian bootstrap, Dirichlet(1) over calendar weeks (two-week
      blocks if adjacent-week residual correlation > 0.2, EN), 4,000 draws, weighted least squares per draw.
  V3  verdict per term by the grading rule: Pr(b > 0) >= 0.95 SUPPORTED, <= 0.05 SUPPORTED (negative), otherwise UNRESOLVED; the
      hotelling term is the one the vessel-SO2 line (tab:vesselso2) predicts positive.
  V4  the hour-0 dip seen in January (16 vessels at 00h against 35 at 01h-23h) is treated as a file-boundary artefact until the
      vesselday first_in distribution says otherwise; daily sums use hours 1-23 scaled by 24/23 (flagged in the output).
  V5  if moving and hotelling cargo exposure correlate above 0.9 across days, only their sum is interpreted; the correlation is printed.
  V6  (from FW) the weekday dummies are kept as the road-against-ship discriminator: ships keep no week, trucks do.
  V7  day convention: KSAV 'valid' is read as UTC (the IEM default) and the AIS hours are UTC, so both aggregate to the UTC day; the
      1002 daily PM is a local (EST) day. The 5-hour offset is stated beside the result and tested by a one-day shift sensitivity
      (--shift 1) before any verdict is written into the TeX. KSAV days with fewer than 18 hourly observations are dropped.
Usage: python hh_ais_pm_2023.py --ais met\ais_hourly_2023_v1.csv --daily met\aqs_daily\d_1999_2026_plus_epd_v1.csv --ksav met\ksav_2023.csv --out met [--shift 1]
       python hh_ais_pm_2023.py --selftest
"""
import os, sys, argparse
import numpy as np, pandas as pd
def daily_exposure(A):
    A = A.copy(); A["hour"] = pd.to_datetime(A["hour"], utc=True, errors="coerce"); A = A.dropna(subset=["hour"])
    A["date"] = A.hour.dt.tz_convert(None).dt.normalize(); A["h"] = A.hour.dt.hour  # V7: UTC day
    A = A[A.h != 0]  # V4
    A["moving"] = A["moving_points"] if "moving_points" in A else 0; A["hotel"] = A["points"] - A["moving"]
    piv = A.pivot_table(index="date", columns="cls", values=["moving", "hotel", "vessels"], aggfunc="sum", fill_value=0)
    hrs = A.groupby("date").h.nunique(); D = pd.DataFrame(index=piv.index)
    for c in ["cargo", "tanker", "tugtow"]:
        D[f"{c}_moving"] = piv["moving"].get(c, 0) * 24 / 23; D[f"{c}_hotel"] = piv["hotel"].get(c, 0) * 24 / 23
    D["hours_present"] = hrs; return D[D.hours_present >= 20]
def ksav_daily(K):
    """IEM ASOS export: valid (UTC), drct (deg), sknt (kn), p01i (in). Rule V7."""
    K = K.copy(); K["t"] = pd.to_datetime(K["valid"], errors="coerce", utc=True); K = K.dropna(subset=["t"])
    K["ws"] = pd.to_numeric(K["sknt"], errors="coerce"); K["wd"] = pd.to_numeric(K["drct"], errors="coerce")
    K["port"] = np.where(K.wd.isna(), np.nan, ((K.wd >= 315) | (K.wd <= 45)).astype(float))
    K["wet"] = (pd.to_numeric(K["p01i"], errors="coerce").fillna(0) > 0).astype(float)
    D = K.groupby(K.t.dt.tz_convert(None).dt.normalize()).agg(ws=("ws", "mean"), port=("port", "mean"), wet=("wet", "max"), n_obs=("ws", "count"))
    return D[D.n_obs >= 18].drop(columns="n_obs")
def fit(M, draws=4000, seed=86):
    M = M.dropna(); y = np.log(M.pm.clip(lower=0.5)).values; doy = M.index.dayofyear.values
    cols = {"cargo_moving": M.cargo_moving, "cargo_hotel": M.cargo_hotel, "tanker": M.tanker_moving + M.tanker_hotel, "wind": M.ws, "port": M.port, "wet": M.wet}
    X = [np.ones(len(M))] + [((v - v.mean()) / v.std()).values if k in ("cargo_moving", "cargo_hotel", "tanker", "wind") else v.values for k, v in cols.items()]
    X += [np.cos(2 * np.pi * doy / 365.25), np.sin(2 * np.pi * doy / 365.25)] + [np.asarray(M.index.dayofweek == d, dtype=float) for d in range(1, 7)]
    names = ["intercept"] + list(cols) + ["cos", "sin"] + [f"dow{d}" for d in range(1, 7)]; Xm = np.column_stack(X)
    rmh = float(np.corrcoef(M.cargo_moving, M.cargo_hotel)[0, 1]); print(f"cargo moving vs hotelling across days: r {rmh:.3f}" + ("  WARNING V5: interpret the sum only" if abs(rmh) > 0.9 else ""))
    b0 = np.linalg.lstsq(Xm, y, rcond=None)[0]; res = y - Xm @ b0
    week = ((M.index - M.index.min()).days // 7).values; wk = pd.Series(res).groupby(week).mean(); rho = float(np.corrcoef(wk[:-1], wk[1:])[0, 1]) if len(wk) > 3 else 0.0
    blk = week // (2 if rho > 0.2 else 1); nb = blk.max() + 1; rng = np.random.default_rng(seed); B = []
    for _ in range(draws):
        w = rng.dirichlet(np.ones(nb))[blk] * nb; sw = np.sqrt(w); B.append(np.linalg.lstsq(Xm * sw[:, None], y * sw, rcond=None)[0])
    B = np.array(B); T = pd.DataFrame(dict(term=names, median=np.median(B, 0), lo=np.percentile(B, 2.5, 0), hi=np.percentile(B, 97.5, 0), Pr_pos=(B > 0).mean(0)))
    T["verdict"] = np.where(T.Pr_pos >= 0.95, "SUPPORTED", np.where(T.Pr_pos <= 0.05, "SUPPORTED_NEG", "UNRESOLVED")); T.attrs = dict(n=len(M), blocks=int(nb), rho=rho, r2=float(1 - res.var() / y.var()), r_moving_hotel=rmh)
    return T
def main(a):
    A = pd.read_csv(a.ais); D = daily_exposure(A); P = pd.read_csv(a.daily); P = P[(P.site.astype(str) == "1002") & (P.poc == 3) & (P.valid == "Y")]
    P = P.assign(date=pd.to_datetime(P.date_local) + pd.Timedelta(days=a.shift)).set_index("date")["mean"].rename("pm"); K = ksav_daily(pd.read_csv(a.ksav))
    M = D.join(P, how="inner").join(K, how="inner"); M = M[M.index.year == 2023]; print(f"days: AIS {len(D)}, KSAV {len(K)}, PM 2023 {int((P.index.year == 2023).sum())}, joined {len(M)}; PM shift {a.shift} d (V7)")
    T = fit(M); tag = f"_shift{a.shift}" if a.shift else ""
    os.makedirs(a.out, exist_ok=True); T.round(4).to_csv(os.path.join(a.out, f"ais_pm_2023_bb_terms{tag}_v1.csv"), index=False); D.round(1).to_csv(os.path.join(a.out, "ais_daily_exposure_2023_v1.csv"))
    print(f"blocks {T.attrs['blocks']} adjacent-week rho {T.attrs['rho']:.3f} OLS R2 {T.attrs['r2']:.3f}"); print(T.round(3).to_string(index=False))
def selftest():
    rng = np.random.default_rng(1); hrs = pd.date_range("2023-01-01", "2023-12-31 23:00", freq="h", tz="UTC"); rows = []
    for h in hrs:
        for c in ["cargo", "tanker"]:
            pts = rng.poisson(2000 if c == "cargo" else 300); mv = int(pts * rng.uniform(0.3, 0.9)); rows.append(dict(hour=h, cls=c, points=pts, vessels=rng.poisson(30), moving_points=mv))
    A = pd.DataFrame(rows); D = daily_exposure(A); assert len(D) >= 360 and "cargo_hotel" in D
    valid = pd.date_range("2023-01-01 00:53", "2023-12-31 23:53", freq="h"); Kraw = pd.DataFrame(dict(station="SAV", valid=valid.strftime("%Y-%m-%d %H:%M"), drct=rng.choice([210, 220, 340, 10, 90, np.nan], len(valid)), sknt=rng.gamma(3, 2, len(valid)), p01i=rng.choice([0.0, 0.0, 0.0, 0.05], len(valid))))
    K = ksav_daily(Kraw); assert {"ws", "port", "wet"} <= set(K.columns) and len(K) >= 360 and K.port.between(0, 1).all(), K.head()
    days = D.index; pm = np.exp(1.8 + 0.25 * (D.cargo_hotel - D.cargo_hotel.mean()) / D.cargo_hotel.std() + rng.normal(0, 0.3, len(D)))
    M = D.join(pd.Series(pm, index=days, name="pm")).join(K); T = fit(M, draws=600)
    r = T.set_index("term"); assert r.loc["cargo_hotel", "verdict"] == "SUPPORTED" and r.loc["cargo_moving", "verdict"] == "UNRESOLVED", T
    print("selftest ok: IEM-shaped KSAV (valid, drct, sknt, p01i) to UTC days, AIS hour x class to UTC days (V1, V4, V7), BB over weeks recovers the planted hotelling effect")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("--ais", required=True); ap.add_argument("--daily", required=True); ap.add_argument("--ksav", required=True); ap.add_argument("--out", default="met"); ap.add_argument("--shift", type=int, default=0)
    main(ap.parse_args())
