r"""hh_ais_pm_2023_v02.py v0.2.4 (S2 second harmonic, H1 holidays) -- v0.2.3 (LF-1 log-wind regime probabilities, Model C) -- v0.2.2 (E1 emission-scaled hotelling, Model B beside Model A) -- v0.2.1 (J1b generic duplicate resolution) -- v0.2 -- 2026-10-20 CEAR v1.0.32. Daily link ship activity x PM2.5 at 1002, beside hh_ais_pm_2023.py v0.1.1 (kept, not deleted).
What changes and why (METHOD_NOTES FY; each is a rule fixed before the run):
  J1  the daily PM table is not one row per day. AQS dailyData "may include more than one entry per monitor ... for different (1) sample
      durations, (2) pollutant standards" (AQS API documentation, Daily Summary Data). v0.1.1 joined 696 rows of 2023 onto 365 AIS days and
      reported n = 686; v0.2 filters one sample_duration and one pollutant_standard (--standard, default the most frequent), then asserts
      one row per date_local and prints the duplicate structure before any fit.
  J2  day boundary. AQS daily summaries are midnight to midnight in local (standard) time; AIS and KSAV are UTC. v0.2 converts both hourly
      inputs to the fixed offset Etc/GMT+5 (local standard time, the AQS convention) before the day aggregation, so the join key is one
      calendar day on both sides; the --shift sensitivity of v0.1.1 (a 24-hour lag) is retained only as a lag test, not as a boundary repair.
  J3  units. Exposure is vessel-hours by mode from hh_ais_bulk_v02 (vh_transit, vh_hotel, vh_unknown per hour x class). If the input is
      the v0.1 message-count file (columns points, moving_points) the script runs but labels every output MSGUNITS and refuses to write a
      verdict column: counts of position reports are not time in mode (U1).
  J4  hour 0 is kept; the hour-0 share of vessel-hours is printed against 1/24 so rule V4 of v0.1 is tested rather than assumed.
  V2, V3, V5 of v0.1.1 unchanged (log PM, Bayesian bootstrap over calendar weeks or two-week blocks, grading rule Pr >= 0.95 / <= 0.05).
  V6 of v0.1.1 ("ships keep no week") is demoted to a hypothesis: the weekday dummies stay in the model and their contrast is reported, but
      the day-of-week pattern of vh_transit itself is also printed, so the discriminator claim is checked on the exposure, not asserted.
Usage: python hh_ais_pm_2023_v02.py --ais met\ais_vh_hourly_2023_v2.csv --daily met\aqs_daily\d_1999_2026_plus_epd_v1.csv --ksav met\ksav_2023.csv --out met [--standard "PM25 24-hour 2012"] [--shift 0]
       python hh_ais_pm_2023_v02.py --selftest
"""
import os, sys, argparse
import numpy as np, pandas as pd
LST = "Etc/GMT+5"
def ais_daily(A):
    A = A.copy(); A["hour"] = pd.to_datetime(A["hour"], utc=True, errors="coerce"); A = A.dropna(subset=["hour"])
    loc = A.hour.dt.tz_convert(LST); A["date"] = loc.dt.tz_localize(None).dt.normalize(); A["h"] = loc.dt.hour
    legacy = "vh_transit" not in A
    if legacy:
        A["vh_transit"] = pd.to_numeric(A.get("moving_points", 0), errors="coerce").fillna(0); A["vh_hotel"] = pd.to_numeric(A["points"], errors="coerce") - A["vh_transit"]; A["vh_unknown"] = 0
    piv = A.pivot_table(index="date", columns="cls", values=["vh_transit", "vh_hotel", "vh_unknown"], aggfunc="sum", fill_value=0)
    D = pd.DataFrame(index=piv.index)
    for c in ["cargo", "tanker", "tugtow"]:
        for m in ["vh_transit", "vh_hotel", "vh_unknown"]: D[f"{c}_{m[3:]}"] = piv[m].get(c, 0)
    D["hours_present"] = A.groupby("date").h.nunique()
    h0 = A[A.h == 0][["vh_transit", "vh_hotel"]].sum().sum(); hall = A[["vh_transit", "vh_hotel"]].sum().sum()
    print(f"hour-0 share of vessel-hours {h0 / max(hall, 1):.4f} against uniform {1/24:.4f} (J4){'  MSGUNITS: input is message counts, not vessel-hours (J3)' if legacy else ''}")
    return D[D.hours_present >= 20], legacy
def ksav_daily(K):
    K = K.copy(); K["t"] = pd.to_datetime(K["valid"], errors="coerce", utc=True); K = K.dropna(subset=["t"])
    K["ws"] = pd.to_numeric(K["sknt"], errors="coerce"); K["wd"] = pd.to_numeric(K["drct"], errors="coerce")
    K["port"] = np.where(K.wd.isna(), np.nan, ((K.wd >= 315) | (K.wd <= 45)).astype(float)); K["wet"] = (pd.to_numeric(K["p01i"], errors="coerce").fillna(0) > 0).astype(float)
    day = K.t.dt.tz_convert(LST).dt.tz_localize(None).dt.normalize()
    D = K.groupby(day).agg(ws=("ws", "mean"), port=("port", "mean"), wet=("wet", "max"), n_obs=("ws", "count")); return D[D.n_obs >= 18].drop(columns="n_obs")
def pm_daily(P, standard=None, duration=None, site="1002", poc=3, year=2023, tol=0.1):
    # J1b: one row per date_local, resolved from the file's own columns (patch_ais_pm_v021)
    print("daily file header:", list(P.columns))
    P = P[(P.site.astype(str) == site) & (P.poc == poc) & (P.valid == "Y")].copy(); P["date_local"] = pd.to_datetime(P.date_local)
    P = P[P.date_local.dt.year == year]; print(f"rows for site {site} poc {poc} valid Y in {year}: {len(P)}, distinct dates {P.date_local.nunique()}")
    forced = {"sample_duration": duration, "duration": duration, "pollutant_standard": standard, "standard": standard}
    for col in ["sample_duration", "duration", "pollutant_standard", "standard", "event_type", "method_code", "method", "source", "qualifier"]:
        if not P.date_local.duplicated().any(): break
        if col not in P: continue
        dup = P[P.date_local.duplicated(keep=False)]; vary = [c for c in P.columns if dup.groupby("date_local")[c].nunique().max() > 1]
        print(f"J1b duplicated dates {dup.date_local.nunique()}; columns varying inside a date: {vary}")
        if col not in vary: continue
        keep = forced.get(col) or P[col].value_counts().idxmax(); counts = P[col].value_counts().to_dict(); P = P[P[col] == keep]; print(f"J1b {col} kept: {keep!r} (counts were {counts})")
    if P.date_local.duplicated().any():
        g = P.groupby("date_local")["mean"]; spread = float((g.max() - g.min()).max())
        if spread <= tol: print(f"J1b remaining duplicates agree within {spread:.3f} ug/m3 -> collapsed to one row per date"); P = P.drop_duplicates("date_local")
        else:
            dup = P[P.date_local.duplicated(keep=False)]; vary = [c for c in P.columns if dup.groupby("date_local")[c].nunique().max() > 1]
            raise SystemExit(f"J1b: {int(P.date_local.duplicated().sum())} duplicate dates with means differing up to {spread:.2f}; varying columns {vary}; pass --standard/--duration or add the column to the key list")
    return P.set_index("date_local")["mean"].rename("pm")
def fit(M, draws=4000, seed=86, emis=False):
    M = M.dropna(); y = np.log(M.pm.clip(lower=0.5)).values; doy = M.index.dayofyear.values
    if emis: M = M.assign(aux_pm=0.45 * (1776 * 0.22 * M.cargo_hotel + 1985 * 0.26 * M.tanker_hotel))  # E1
    cols = ({"cargo_transit": M.cargo_transit, "aux_pm": M.aux_pm, "tanker_transit": M.tanker_transit, "wind": M.ws, "port": M.port, "wet": M.wet} if emis else
            {"cargo_transit": M.cargo_transit, "cargo_hotel": M.cargo_hotel, "tanker": M.tanker_transit + M.tanker_hotel, "wind": M.ws, "port": M.port, "wet": M.wet})
    X = [np.ones(len(M))] + [((v - v.mean()) / v.std()).values if k in ("cargo_transit", "cargo_hotel", "tanker", "aux_pm", "tanker_transit", "wind") else v.values for k, v in cols.items()]
    hol = np.isin(M.index.strftime("%m-%d"), ["12-24", "12-25", "12-26", "01-01", "07-04", "11-23"]).astype(float)  # H1
    X += [np.cos(2 * np.pi * doy / 365.25), np.sin(2 * np.pi * doy / 365.25), np.cos(4 * np.pi * doy / 365.25), np.sin(4 * np.pi * doy / 365.25), hol] + [np.asarray(M.index.dayofweek == d, dtype=float) for d in range(1, 7)]  # S2
    names = ["intercept"] + list(cols) + ["cos", "sin", "cos2", "sin2", "holiday"] + [f"dow{d}" for d in range(1, 7)]; Xm = np.column_stack(X)
    r = float(np.corrcoef(M.cargo_transit, M.cargo_hotel)[0, 1]); print(f"cargo transit vs hotel across days: r {r:.3f}" + ("  WARNING V5: interpret the sum only" if abs(r) > 0.9 else ""))
    dow = M.groupby(M.index.dayofweek).cargo_transit.mean(); print("V6 check, mean cargo transit vessel-hours by weekday (Mon=0):", dow.round(1).to_dict())
    b0 = np.linalg.lstsq(Xm, y, rcond=None)[0]; res = y - Xm @ b0
    week = ((M.index - M.index.min()).days // 7).values; wk = pd.Series(res).groupby(week).mean(); rho = float(np.corrcoef(wk[:-1], wk[1:])[0, 1]) if len(wk) > 3 else 0.0
    blk = week // (2 if rho > 0.2 else 1); nb = blk.max() + 1; rng = np.random.default_rng(seed); B = []
    for _ in range(draws):
        w = rng.dirichlet(np.ones(nb))[blk] * nb; sw = np.sqrt(w); B.append(np.linalg.lstsq(Xm * sw[:, None], y * sw, rcond=None)[0])
    B = np.array(B); T = pd.DataFrame(dict(term=names, median=np.median(B, 0), lo=np.percentile(B, 2.5, 0), hi=np.percentile(B, 97.5, 0), Pr_pos=(B > 0).mean(0)))
    T["verdict"] = np.where(T.Pr_pos >= 0.95, "SUPPORTED", np.where(T.Pr_pos <= 0.05, "SUPPORTED_NEG", "UNRESOLVED")); T.attrs = dict(n=len(M), blocks=int(nb), rho=rho, r2=float(1 - res.var() / y.var()), draws=B, names=names)
    return T
def main(a):
    D, legacy = ais_daily(pd.read_csv(a.ais)); P = pm_daily(pd.read_csv(a.daily, low_memory=False), a.standard, a.duration); P.index = P.index + pd.Timedelta(days=a.shift); K = ksav_daily(pd.read_csv(a.ksav))
    M = D.join(P, how="inner").join(K, how="inner"); M = M[M.index.year == 2023]
    assert not M.index.duplicated().any(), "J1: joined index has duplicate days"
    print(f"days: AIS {len(D)}, KSAV {len(K)}, PM 2023 distinct dates {int((P.index.year == 2023).sum())}, joined {len(M)} (<= 365 by construction); day = local standard time (J2); PM lag {a.shift} d")
    T = fit(M); tag = ("_MSGUNITS" if legacy else "") + (f"_lag{a.shift}" if a.shift else "")
    TB = fit(M, emis=True); print("Model B (E1 emission-scaled hotelling):"); print(TB.round(3).to_string(index=False))
    MC = M.assign(ws=np.log(M.ws.clip(lower=0.5))); TC = fit(MC); sd = float(MC.ws.std()); bw = TC.attrs["draws"][:, TC.attrs["names"].index("wind")] / sd  # LF-1: per unit log(ws)
    print(f"Model C (LF-1, log wind): b_logws median {np.median(bw):.3f} [{np.percentile(bw, 2.5):.3f}, {np.percentile(bw, 97.5):.3f}]; Pr(b < -0.5) local-source regime = {(bw < -0.5).mean():.3f}; Pr(b > -0.2) background regime = {(bw > -0.2).mean():.3f}")
    pd.DataFrame(dict(stat=["median", "lo", "hi", "Pr_local", "Pr_background"], value=[np.median(bw), np.percentile(bw, 2.5), np.percentile(bw, 97.5), (bw < -0.5).mean(), (bw > -0.2).mean()])).round(4).to_csv(os.path.join(a.out, f"ais_pm_2023_logwind_regime{tag}_v2.csv"), index=False)
    os.makedirs(a.out, exist_ok=True); TB.round(4).to_csv(os.path.join(a.out, f"ais_pm_2023_bb_terms_emis{tag}_v2.csv"), index=False)
    if legacy: T = T.drop(columns="verdict")
    os.makedirs(a.out, exist_ok=True); T.round(4).to_csv(os.path.join(a.out, f"ais_pm_2023_bb_terms{tag}_v2.csv"), index=False); D.round(1).to_csv(os.path.join(a.out, f"ais_daily_exposure_2023{'_MSGUNITS' if legacy else ''}_v2.csv"))
    print(f"blocks {T.attrs['blocks']} adjacent-week rho {T.attrs['rho']:.3f} OLS R2 {T.attrs['r2']:.3f}"); print(T.round(3).to_string(index=False))
def selftest():
    rng = np.random.default_rng(2); hrs = pd.date_range("2023-01-01", "2023-12-31 23:00", freq="h", tz="UTC"); rows = []
    for h in hrs:
        for c in ["cargo", "tanker"]: rows.append(dict(hour=h, cls=c, vh_transit=rng.poisson(6 if c == "cargo" else 2), vh_hotel=rng.poisson(10 if c == "cargo" else 3), vh_unknown=rng.poisson(0.3)))
    A = pd.DataFrame(rows); D, legacy = ais_daily(A); assert not legacy and len(D) >= 360 and "cargo_hotel" in D
    assert D.index[-1] == pd.Timestamp("2023-12-30") and D.index[0] == pd.Timestamp("2023-01-01"), (D.index[0], D.index[-1])   # J2: the last UTC hours fall in LST 2023-12-31 which then has 19 hours and is dropped; 2022-12-31 has 5 and is dropped
    valid = pd.date_range("2023-01-01 00:53", "2023-12-31 23:53", freq="h")
    K = ksav_daily(pd.DataFrame(dict(station="SAV", valid=valid.strftime("%Y-%m-%d %H:%M"), drct=rng.choice([210, 220, 340, 10, 90, np.nan], len(valid)), sknt=rng.gamma(3, 2, len(valid)), p01i=rng.choice([0.0, 0.0, 0.0, 0.05], len(valid)))))
    days = D.index[D.index.year == 2023]; pm = np.exp(1.8 + 0.25 * ((D.loc[days, "cargo_hotel"] - D.cargo_hotel.mean()) / D.cargo_hotel.std()) + rng.normal(0, 0.3, len(days)))
    raw = pd.concat([pd.DataFrame(dict(site="1002", poc=3, valid="Y", date_local=days.strftime("%Y-%m-%d"), sample_duration="24 HOUR", pollutant_standard=s, mean=pm.values)) for s in ["PM25 24-hour 2012", "PM25 Annual 2012"]])
    assert len(raw) == 2 * len(days)
    P = pm_daily(raw); assert len(P) == len(days) and not P.index.duplicated().any()   # J1: 2 rows per day collapse to one
    M = D.join(P, how="inner").join(K, how="inner"); T = fit(M, draws=600).set_index("term")
    assert T.loc["cargo_hotel", "verdict"] == "SUPPORTED" and T.loc["cargo_transit", "verdict"] == "UNRESOLVED", T
    L = A.rename(columns={"vh_transit": "moving_points"}).assign(points=lambda d: d.moving_points + d.vh_hotel).drop(columns=["vh_hotel", "vh_unknown"]); _, leg = ais_daily(L); assert leg
    print("selftest ok: J1 duplicate standards collapse to one row per day, J2 LST day boundary, J3 legacy input flagged MSGUNITS, planted hotelling effect recovered")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("--ais", required=True); ap.add_argument("--daily", required=True); ap.add_argument("--ksav", required=True); ap.add_argument("--out", default="met")
    ap.add_argument("--standard"); ap.add_argument("--duration"); ap.add_argument("--shift", type=int, default=0); main(ap.parse_args())
