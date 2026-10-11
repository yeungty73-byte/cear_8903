"""hh_wind_audit.py v0.1 -- CEAR CS 8903, 2026-10-11 (chat v1.0.14)
Can scaling, timing, offset or accuracy account for the KSAV vs AQS-1002 wind differences?  Raw AQS sample JSON (61103 knots, 61104
degrees, qualifiers) + met/ksav_hourly.csv (ISD, 2-min ob at HH:53) + met/ksav_1min_hourly_v1.csv (IEM one-minute, hour mean, label = hour start).
Findings this script reproduces (2024-01..2026-08, n = 22,554 common hours):
  TIMING   ISD(t) agrees best with 1002(t-1) and with 1-min(t-1): ksav_hourly's label is the END of the AQS averaging hour (HH:53 ob rounded
           up), while AQS and the 1-min file label the START. Every KSAV x AQS and KSAV x PurpleAir join so far is offset by one hour.
           Aligned on the 1-min hour mean, 1002 direction is within 30 deg of KSAV in 94.5% of non-calm hours (median 8.4 deg).
  OFFSET   No north misalignment: circular mean 1002 - KSAV = +0.8 deg; every 30-deg sector within +-7 deg; circular sd 16 deg.
  SCALING  Speed is not a constant ratio: 1002 = 0.34 + 0.34 x KSAV (r2 0.52); 0021 = 0.55 + 0.34 x KSAV. The ratio is SECTOR-dependent at 1002:
           0.55-0.61 from N-E, 0.24-0.37 from S-SW (150-240), 0.46-0.56 from W-N (port sector 330-000: 0.52-0.56) -> an obstruction south-west of
           the mast, not a gain error. Lowest at night 18-05 (0.36-0.43) and in leaf season JJA (0.40) -> sheltering, stable-layer decoupling.
  CALM     KSAV reports nothing between 0 and 3 kt (ASOS convention); in those 2,898 'calm' hours 1002 averages 0.51 m/s, 0021 0.67 m/s.
  QUALITY  SX 'Does Not Meet Siting Criteria' on 71/84/99.9% of 1002 wind hours in 2024/25/26 (0021: 0/54/99.9%). Method unchanged (RM Young 81000).
  CO-MOVE  r of hourly changes 0.56; same-sign 81% when |dKSAV| > 1 m/s; P(1002 top decile | KSAV top decile) 0.60.
  LABEL    Port_s on the aligned hour mean: kappa la 0.76, og 0.80, hh 0.71 (v0.1's 0.51-0.65 was depressed by the hour offset + 2-min sampling).
  SO2      42401 MDL = 2 ppb at both sites, method 060 all years: the 2026 'flat' series (median 1.1 / 0.1) lies entirely below MDL; what changed
           is the share of hours above MDL (1002: 13% -> 9% -> 2%), not the instrument. Below-MDL medians are zero-drift, uninformative.
Outputs: met/wind_audit_lag_v1.csv, met/wind_audit_sector_v1.csv, met/wind_audit_calibration_v1.csv, met/wind_audit_qualifiers_v1.csv,
         met/so2_mdl_v1.csv
Usage:   python hh_wind_audit.py  (expects open_data/aqs/sample_{61103,61104,42401}_*.json, met/ksav_hourly.csv, met/ksav_1min_hourly_v1.csv)
         python hh_wind_audit.py selftest
"""
import glob, json, os, sys, numpy as np, pandas as pd
KT = 0.514444; TZ = "America/New_York"
def angd(a, b): return (a - b + 180) % 360 - 180
def circ_mean(d): return float(np.degrees(np.arctan2(np.sin(np.radians(d)).mean(), np.cos(np.radians(d)).mean())))
def load(prefix, root="open_data/aqs"):
    fs = sorted(glob.glob(os.path.join(root, prefix + "_*.json")) + glob.glob(prefix + "_*.json"))
    d = pd.concat([pd.DataFrame(json.load(open(f))["Data"]) for f in fs], ignore_index=True)
    d = d.drop_duplicates(["site_number", "poc", "date_gmt", "time_gmt"])
    d["t"] = pd.to_datetime(d.date_gmt + " " + d.time_gmt, utc=True); d["v"] = pd.to_numeric(d.sample_measurement, errors="coerce"); d["year"] = d.date_gmt.str[:4]
    return d
def wide(ws, wd):
    return pd.DataFrame({"ws1002": ws[ws.site_number == "1002"].groupby("t").v.mean() * KT, "ws0021": ws[ws.site_number == "0021"].groupby("t").v.mean() * KT,
                         "wd1002": wd[wd.site_number == "1002"].groupby("t").v.mean(), "wd0021": wd[wd.site_number == "0021"].groupby("t").v.mean()})
def lag_table(k, W, m):
    J = k.join(W, how="inner"); rows = []
    for lag in range(-3, 4):
        s = J.ws1002.shift(lag); dd = np.abs(angd(J.wd1002.shift(lag), J.drct)); ok = (J.ws_ms >= 1.5) & (s >= 0.5)
        rows.append(dict(pair="ISD_vs_1002", lag_h=lag, n=int(ok.sum()), r_speed=J.ws_ms.corr(s), within30=(dd[ok] <= 30).mean(), median_absdiff=np.nanmedian(dd[ok])))
    if m is not None:
        jj = k.join(m, how="inner")
        for lag in (-1, 0, 1):
            s = jj.ws_vec_ms.shift(lag); dd = np.abs(angd(jj.wd_vector.shift(lag), jj.drct)); ok = (jj.ws_ms >= 1.5) & (s >= 0.5)
            rows.append(dict(pair="ISD_vs_1min", lag_h=lag, n=int(ok.sum()), r_speed=jj.ws_ms.corr(s), within30=(dd[ok] <= 30).mean(), median_absdiff=np.nanmedian(dd[ok])))
        j3 = m.join(W, how="inner")
        for lag in (-1, 0, 1):
            s = j3.ws1002.shift(lag); dd = np.abs(angd(j3.wd1002.shift(lag), j3.wd_vector)); ok = (j3.ws_vec_ms >= 1.5) & (s >= 0.5)
            rows.append(dict(pair="1min_vs_1002", lag_h=lag, n=int(ok.sum()), r_speed=j3.ws_vec_ms.corr(s), within30=(dd[ok] <= 30).mean(), median_absdiff=np.nanmedian(dd[ok])))
    return pd.DataFrame(rows)
def sector_table(ref_ws, ref_wd, W):
    A = pd.concat([ref_ws.rename("rws"), ref_wd.rename("rwd")], axis=1).join(W, how="inner").dropna(subset=["rws", "rwd", "ws1002", "wd1002"])
    A = A[(A.rws >= 1.5) & (A.ws1002 >= 0.5)]; A["dd"] = angd(A.wd1002, A.rwd); A["sec"] = (((A.rwd + 15) % 360) // 30).astype(int) * 30
    g = A.groupby("sec").apply(lambda x: pd.Series(dict(n=len(x), circ_offset_1002_minus_ref=circ_mean(x.dd), within30=(x.dd.abs() <= 30).mean(), speed_ratio_1002=x.ws1002.mean() / x.rws.mean(),
                                                     speed_ratio_0021=x.ws0021.mean() / x.rws.mean() if x.ws0021.notna().any() else np.nan)), include_groups=False).reset_index()
    tot = dict(sec="all", n=len(A), circ_offset_1002_minus_ref=circ_mean(A.dd), within30=(A.dd.abs() <= 30).mean(), speed_ratio_1002=A.ws1002.mean() / A.rws.mean(), speed_ratio_0021=A.ws0021.mean() / A.rws.mean())
    lab = []
    for nm, b in [("la", 342.3), ("og", 349.6), ("hh", 332.9), ("wv", 356.7)]:
        pk = np.abs(angd(A.rwd, b)) <= 30; pl = np.abs(angd(A.wd1002, b)) <= 30; po = (pk == pl).mean(); pe = pk.mean() * pl.mean() + (1 - pk.mean()) * (1 - pl.mean())
        lab.append(dict(site=nm, bearing=b, n=len(A), port_share_ref=pk.mean(), port_share_1002=pl.mean(), confirmed=(pk & pl).sum() / max(pk.sum(), 1), kappa=(po - pe) / (1 - pe)))
    return pd.concat([g, pd.DataFrame([tot])], ignore_index=True), pd.DataFrame(lab)
def calibration_table(k, W):
    J = k.join(W, how="inner"); rows = []
    for site in ("ws1002", "ws0021"):
        ok = J[["ws_ms", site]].dropna(); b, a = np.polyfit(ok.ws_ms, ok[site], 1)
        rows.append(dict(site=site, kind="ols_all", group="all", n=len(ok), intercept=a, slope=b, ratio=ok[site].mean() / ok.ws_ms.mean(), r=ok.ws_ms.corr(ok[site])))
        cls = pd.cut(J.ws_ms, [-0.1, 0.4, 1.6, 3, 5, 8, 99], labels=["ksav_calm", "le1.5", "1.5-3", "3-5", "5-8", "gt8"])
        for c, g in J.groupby(cls, observed=True):
            rows.append(dict(site=site, kind="speed_class", group=str(c), n=len(g), intercept=np.nan, slope=np.nan, ratio=g[site].mean() / g.ws_ms.mean() if g.ws_ms.mean() > 0 else np.nan, r=g[site].corr(g.ws_ms), mean_site=g[site].mean(), mean_ksav=g.ws_ms.mean()))
        lt = J.index.tz_convert(TZ)
        for c, g in J.groupby(pd.cut(lt.hour, [-1, 5, 11, 17, 23], labels=["00-05", "06-11", "12-17", "18-23"]), observed=True):
            rows.append(dict(site=site, kind="hour_block", group=str(c), n=len(g), intercept=np.nan, slope=np.nan, ratio=g[site].mean() / g.ws_ms.mean(), r=g[site].corr(g.ws_ms)))
        for c, g in J.groupby(pd.cut(lt.month, [0, 2, 5, 8, 11, 12], labels=["JF", "MAM", "JJA", "SON", "D"]), observed=True):
            rows.append(dict(site=site, kind="season", group=str(c), n=len(g), intercept=np.nan, slope=np.nan, ratio=g[site].mean() / g.ws_ms.mean(), r=g[site].corr(g.ws_ms)))
    B = J.dropna(subset=["ws_ms", "ws1002"]); dk = B.ws_ms.diff(); d2 = B.ws1002.diff(); q = B.ws_ms.quantile(.9); q2 = B.ws1002.quantile(.9)
    rows.append(dict(site="ws1002", kind="co-movement", group="r_hourly_changes", n=len(B), ratio=dk.corr(d2)))
    rows.append(dict(site="ws1002", kind="co-movement", group="same_sign_given_absdKSAV_gt1", n=int((dk.abs() > 1).sum()), ratio=(np.sign(dk) == np.sign(d2))[dk.abs() > 1].mean()))
    rows.append(dict(site="ws1002", kind="co-movement", group="P_top_decile_given_KSAV_top_decile", n=int((B.ws_ms >= q).sum()), ratio=((B.ws1002 >= q2) & (B.ws_ms >= q)).sum() / (B.ws_ms >= q).sum()))
    return pd.DataFrame(rows)
def qualifier_table(ws, wd, so):
    rows = []
    for nm, d in [("61103", ws), ("61104", wd), ("42401", so)]:
        d = d.copy(); d["q"] = d.qualifier.fillna("").str[:2]
        for (s, y), g in d.groupby(["site_number", "year"]):
            rows.append(dict(param=nm, site=s, year=y, n=len(g), n_value=int(g.v.notna().sum()), share_SX=(g.q == "SX").mean(), share_MD=(g.q == "MD").mean(), other=";".join(sorted(set(g.q) - {"SX", "MD", ""})),
                             method_code=";".join(sorted(g.method_code.astype(str).unique())), detection_limit=";".join(sorted(g.detection_limit.astype(str).unique())), first=g.date_gmt.min(), last=g.date_gmt.max()))
    return pd.DataFrame(rows)
def so2_mdl_table(so):
    rows = []
    for (s, y), g in so.groupby(["site_number", "year"]):
        v = g.v.dropna(); mdl = pd.to_numeric(g.detection_limit, errors="coerce").median()
        rows.append(dict(site=s, year=y, n=len(v), mdl_ppb=mdl, share_ge_mdl=(v >= mdl).mean(), share_gt_2x_mdl=(v >= 2 * mdl).mean(), median=v.median(), p90=v.quantile(.9), p99=v.quantile(.99),
                         mean_above_mdl=v[v >= mdl].mean() if (v >= mdl).any() else np.nan, basis="hourly 42401; MDL from the AQS detection_limit field"))
    return pd.DataFrame(rows)
def main():
    ws, wd, so = load("sample_61103"), load("sample_61104"), load("sample_42401"); W = wide(ws, wd)
    k = pd.read_csv("met/ksav_hourly.csv", usecols=["hour", "drct", "ws_ms"]); k["hour"] = pd.to_datetime(k.hour, utc=True); k = k[k.hour >= W.index.min()].drop_duplicates("hour").set_index("hour")
    m = None
    if os.path.exists("met/ksav_1min_hourly_v1.csv"):
        m = pd.read_csv("met/ksav_1min_hourly_v1.csv"); m["hour"] = pd.to_datetime(m.hour, utc=True); m = m[m.qc_ok.astype(bool)].set_index("hour")
        m["ws_vec_ms"] = m.ws_vector * KT   # the v0.3 reducer left ws_* in knots; converted here, fix pending in hh_grab_met_inputs.py
    L = lag_table(k, W, m); L.round(4).to_csv("met/wind_audit_lag_v1.csv", index=False)
    if m is not None: S, lab = sector_table(m.ws_vec_ms, m.wd_vector, W)
    else: S, lab = sector_table(k.ws_ms.shift(-1), k.drct.shift(-1), W)
    S.round(3).to_csv("met/wind_audit_sector_v1.csv", index=False); lab.round(4).to_csv("met/wind_audit_portlabel_aligned_v1.csv", index=False)
    C = calibration_table(k, W); C.round(4).to_csv("met/wind_audit_calibration_v1.csv", index=False)
    Q = qualifier_table(ws, wd, so); Q.round(4).to_csv("met/wind_audit_qualifiers_v1.csv", index=False)
    M = so2_mdl_table(so); M.round(4).to_csv("met/so2_mdl_v1.csv", index=False)
    pd.set_option("display.width", 250)
    for nm, df in [("LAG", L), ("SECTOR", S), ("PORT LABEL (aligned)", lab), ("CALIBRATION", C), ("QUALIFIERS", Q), ("SO2 MDL", M)]:
        print("\n==", nm); print(df.round(3).to_string(index=False))
def selftest():
    r = np.random.default_rng(3); t = pd.date_range("2025-01-01", periods=24 * 120, freq="h", tz="UTC"); n = len(t)
    wdir = r.uniform(0, 360, n); wsp = r.gamma(2, 1.6, n)
    def mk(param, site, vals, q="SX - Does Not Meet Siting Criteria.", dl="0.1", mc="066"):
        return pd.DataFrame(dict(site_number=site, parameter_code=param, date_gmt=t.strftime("%Y-%m-%d"), time_gmt=t.strftime("%H:%M"), sample_measurement=vals, qualifier=q, detection_limit=dl, method_code=mc))
    ws = pd.concat([mk("61103", "1002", wsp * 0.45 / KT), mk("61103", "0021", wsp * 0.5 / KT)]); wd = pd.concat([mk("61104", "1002", (wdir + r.normal(0, 12, n)) % 360), mk("61104", "0021", (wdir + r.normal(0, 15, n)) % 360)])
    so = pd.concat([mk("42401", "1002", r.gamma(1, 1.2, n), q="MD - Value less than MDL.", dl="2.0", mc="060"), mk("42401", "0021", r.gamma(1, .6, n), q="", dl="2.0", mc="060")])
    for d in (ws, wd, so): d["t"] = pd.to_datetime(d.date_gmt + " " + d.time_gmt, utc=True); d["v"] = pd.to_numeric(d.sample_measurement); d["year"] = d.date_gmt.str[:4]
    W = wide(ws, wd); k = pd.DataFrame(dict(drct=np.roll(wdir, 1), ws_ms=np.roll(wsp, 1)), index=t); k.index.name = "hour"   # ISD label one hour late, as observed
    L = lag_table(k, W, None); best = L.loc[L.r_speed.idxmax(), "lag_h"]; assert best == 1, best
    S, lab = sector_table(k.ws_ms.shift(-1), k.drct.shift(-1), W); assert abs(S[S.sec == "all"].circ_offset_1002_minus_ref.iloc[0]) < 3 and lab.kappa.min() > 0.6
    C = calibration_table(k, W); Q = qualifier_table(ws, wd, so); M = so2_mdl_table(so)
    assert len(C) and Q.share_SX.max() > 0.9 and (M.mdl_ppb == 2).all(); print("selftest ok", len(L), len(S), len(lab), len(C), len(Q), len(M))
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
