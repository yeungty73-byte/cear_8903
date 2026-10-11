"""hh_local_wind_sector.py v0.2.1 -- CEAR CS 8903, 2026-10-11 (chat v1.0.14)
Every port-sector quantity so far (delta_s, m_s, the sector rose) labels hours with the airport wind, KSAV, 12 km WNW of the
receptors. AQS site 13-051-1002 (L&A pumping station, inside the cluster) has recorded on-site resultant wind since 2014
(61103 speed, 61104 direction) and SO2 since 1998 (42401; EPA monitoring objective 'source oriented').
v0.1 result (met/ tables of 2026-10-11): direction agreement median 12 deg, 86% within 30 deg, no bias; 1002 speed = 0.42 x KSAV;
Port_s kappa 0.51-0.65 over the record; the 1002 refit had 12-16 port x post hours because 1002 wind ends 2026-08-01 -> unidentified,
and the KSAV fits used Aug-Oct hours the 1002 fits never saw. SO2 lost its plume structure at BOTH 1002 and 0021 in 2026 (p99 11.5 ->
2.6 ppb; 8.4 -> 1.2) with a ~1.1 ppb floor at 1002 -- a method/zero question before it is a finding.
v0.2 changes: (a) the refit runs on COMMON hours (1002 wind present) for both anemometers, plus a third label 'agree' (KSAV direction
kept only where the two anemometers agree within 30 deg; disagreeing hours excluded); the full-record KSAV fit is kept as 'ksav_full'.
(b) SO2 is computed from the AQS table alone (windows 2024/ctrl25/post26/pre26 by calendar, pre26 = 27 May-14 Jul), so 2024 exists.
(c) SO2 qualifier/method audit by site x year -> met/so2_qualifier_audit_v1.csv (the check on the 2026 flattening).
v0.2.1: model core (fit_site / bearing / angdiff / SITES / P / HALF) embedded verbatim behind a try-import of hh_model, which on TL's
machine lacked fit_site; the script prints which core ran. No analytic change.
Inputs:  hh_hourly_v2.csv; met/aqs_hourly/h_61103_*.csv.gz, h_61104_*.csv.gz, h_42401_*.csv.gz, h_88101_*.csv.gz (hh_store long form);
         met/aqs_lookup_v1.csv.
Outputs: met/wind_ksav_vs_1002_v1.csv, met/port_label_agreement_v1.csv, met/hh_model_localwind_v2.csv, met/so2_windows_v2.csv,
         met/so2_did_v2.csv, met/so2_qualifier_audit_v1.csv
Usage:   python hh_local_wind_sector.py [hh_hourly_v2.csv]     |     python hh_local_wind_sector.py selftest
Caveats: AQS resultant wind is a vector mean over the hour; KSAV ASOS is a 2-min scalar observation. 61103 is in knots in AQS;
         converted when the lookup says so. The 1002 anemometer height is not in the AQS record; no height correction.
"""
import os, sys, numpy as np, pandas as pd
# --- model core: imported from hh_model.py when it exposes fit_site; otherwise the verbatim copy below is used (TL's local
# --- hh_model.py was found without fit_site on 2026-10-11; the repo copy has it; both must give identical numbers).
import numpy as _np, pandas as _pd
try:
    from hh_model import fit_site, bearing, angdiff, SITES, P, HALF
    CORE = "hh_model"
except ImportError:
    CORE = "embedded"
    SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223), "tybee": (31.994675, -80.84849)}
    P = (32.1300, -81.1450); HALF = 30.0
    def bearing(a, b):
        la1, lo1, la2, lo2 = map(_np.radians, (a[0], a[1], b[0], b[1]))
        x = _np.sin(lo2 - lo1) * _np.cos(la2); y = _np.cos(la1) * _np.sin(la2) - _np.sin(la1) * _np.cos(la2) * _np.cos(lo2 - lo1)
        return (_np.degrees(_np.arctan2(x, y)) + 360) % 360
    def angdiff(a, b): return _np.abs((a - b + 180) % 360 - 180)
    def fit_site(H, s, xname):
        if xname == "none": xi = _pd.Series(0.0, index=H.index)
        elif xname == "tybee": xi = H["a_tybee"]
        else: xi = H[[f"a_{o}" for o in SITES if o != s]].mean(axis=1, skipna=True)
        port = (~H.calm_b) & (angdiff(H.drct, bearing(SITES[s], P)) <= HALF)
        ok = H[f"pm25_{s}"].notna() & xi.notna() & H.drct.notna() & H.ws_ms.notna(); d = H[ok]
        X = _pd.DataFrame({"post": d.post, "portXpost": (port[ok] & (d.post == 1)).astype(float), "smoke": d.smoke_b}, index=d.index)
        if xname != "none": X.insert(0, "xi", xi[ok])
        X = _pd.concat([X, _pd.get_dummies(d.hod.astype(str) + "_" + d.mon.astype(str), dtype=float), _pd.get_dummies(d.met_cell, prefix="m", drop_first=True, dtype=float)], axis=1)
        Xv, yv = X.values, d[f"pm25_{s}"].values; beta, *_ = _np.linalg.lstsq(Xv, yv, rcond=None); e = yv - Xv @ beta
        k = list(X.columns).index("portXpost"); XtXi = _np.linalg.pinv(Xv.T @ Xv)
        groups = _pd.Series(_np.arange(len(d))).groupby(_np.asarray(d.date)).apply(_np.array)
        a = _np.array([XtXi[k] @ (Xv[ix].T @ e[ix]) for ix in groups.values]); G = len(groups); se = float(_np.sqrt(G / (G - 1) * _np.sum(a ** 2)))
        return {"site": s, "xi": xname, "n": int(len(yv)), "days": G, "delta": beta[k], "se": se, "lo": beta[k] - 1.96 * se, "hi": beta[k] + 1.96 * se,
                "phi": beta[list(X.columns).index("xi")] if xname != "none" else _np.nan, "R2": 1 - _np.var(e) / _np.var(yv), "port_post_h": int(X.portXpost.sum())}
TZ = "America/New_York"; OPEN = pd.Timestamp("2026-07-15", tz=TZ); FAKE = pd.Timestamp("2025-11-01", tz=TZ)
LA = (32.090779, -81.130222); SITES["la"] = LA
KT = 0.514444
rng = np.random.default_rng(8905)

def read_gz(pattern):
    from hh_store import read_gz_glob
    return read_gz_glob(pattern, dtype={"site": str, "param": str})

def aqs_wide(a, look=None):
    """long AQS hourly -> wide hourly table: ws_1002, drct_1002, so2_1002, so2_0021, fem (T640 1002 poc 3)."""
    a = a[a.duration == "1 HOUR"].dropna(subset=["value"]).copy()
    a["t"] = pd.to_datetime(a.datetime_gmt, format="%Y-%m-%dT%H", utc=True)
    knots = True
    if look is not None and "unit" in look:
        u = look[(look.param.astype(str) == "61103")].unit.astype(str).str.lower()
        knots = bool(len(u)) and u.str.contains("knot").any()
    out = {}
    def ser(param, site, poc=None):
        s = a[(a.param == param) & (a.site == site)]
        if poc is not None: s = s[s.poc == poc]
        return s.groupby("t").value.mean()
    out["ws_1002"] = ser("61103", "1002") * (KT if knots else 1.0)
    out["drct_1002"] = ser("61104", "1002")
    out["so2_1002"] = ser("42401", "1002"); out["so2_0021"] = ser("42401", "0021")
    fem = a[(a.param == "88101") & (a.site == "1002")]
    fem = fem[fem.poc == 3] if (fem.poc == 3).any() else fem
    out["fem"] = fem.groupby("t").value.mean()
    w = pd.DataFrame(out); w.index.name = "hour_utc"
    w.attrs["ws_unit_knots"] = knots
    return w

def qualifier_audit(a, look=None):
    """SO2 42401 by site x year: n, share of hours with a qualifier, top qualifiers, min / median / p99, share exactly at the mode
    (a constant floor shows as a high modal share), and the method from the lookup."""
    s = a[(a.param == "42401") & (a.duration == "1 HOUR")].copy(); s["year"] = s.datetime_gmt.str[:4]
    rows = []
    for (site, yr), g in s.groupby(["site", "year"]):
        q = g.qualifier.dropna().astype(str); q = q[q.str.strip() != ""]
        v = g.value.dropna(); mode = v.round(1).mode()
        meth = ""
        if look is not None and "method" in look:
            m = look[(look.param.astype(str) == "42401") & (look.site.astype(str).str.zfill(4) == str(site).zfill(4))].method.astype(str).unique()
            meth = " | ".join(m)
        rows.append(dict(site=site, year=yr, n_h=len(g), n_value=len(v), share_qualified=len(q) / max(len(g), 1), top_qualifiers="; ".join(q.value_counts().head(3).index),
                         v_min=v.min(), v_median=v.median(), v_p99=v.quantile(.99), share_le0=(v <= 0).mean(), mode_0p1=mode.iloc[0] if len(mode) else np.nan,
                         share_at_mode=(v.round(1) == mode.iloc[0]).mean() if len(mode) else np.nan, method=meth))
    return pd.DataFrame(rows)

def build(h, wind, basis, tau=OPEN, upto=None):
    """hh_model.load() logic on an in-memory table, with the wind source and PM basis chosen; returns H for fit_site.
    wind: 'ksav' | '1002' | 'agree' (KSAV direction where |KSAV - 1002| <= 30 deg and both non-calm; other hours excluded)."""
    H = h.copy()
    H["t"] = pd.to_datetime(H.hour_utc, utc=True); loc = H.t.dt.tz_convert(TZ)
    if upto is not None: H = H[loc < upto].copy(); loc = loc[loc < upto]
    H["date"], H["hod"], H["mon"] = loc.dt.date, loc.dt.hour, loc.dt.month
    H["post"] = (loc >= tau).astype(int)
    H["smoke_b"] = H.smoke.astype(str).str.lower().isin(["true", "1"]).astype(int) if "smoke" in H else 0
    calm_k = H.calm.astype(str).str.lower().isin(["true", "1"])
    if wind == "1002":
        H["drct"], H["ws_ms"] = H.drct_1002, H.ws_1002
        H["calm_b"] = (H.ws_1002 < 0.5) | H.drct_1002.isna()
    elif wind == "agree":
        calm_l = (H.ws_1002 < 0.5) | H.drct_1002.isna()
        agree = (angdiff(H.drct, H.drct_1002) <= HALF) & ~calm_k & ~calm_l
        both_calm = calm_k & calm_l
        H.loc[~(agree | both_calm), "drct"] = np.nan
        H["calm_b"] = both_calm
    else:
        H["calm_b"] = calm_k
    if basis == "loc":
        for s in ["ogeecheeton", "hudson", "woodville", "tybee"]:
            if f"pm25loc_{s}" in H: H[f"pm25_{s}"] = H[f"pm25loc_{s}"]
    H["pm25_la"] = H.fem
    sec = np.floor(((H.drct + 15) % 360) / 30); sec[H.calm_b | H.drct.isna()] = 12
    spd = pd.cut(H.ws_ms, [-1, 3, 5, 99], labels=[0, 1, 2]).astype(float).fillna(0)
    stab = np.where(H.pg_class >= 5, 2, np.where(H.pg_class <= 2, 0, 1))
    H["met_cell"] = (sec * 9 + spd * 3 + stab).astype(int)
    for s in SITES:
        x = H[f"pm25_{s}"]; H[f"a_{s}"] = x - x.groupby([H.hod, H.mon]).transform("mean")
    return H

def windows(h):
    t = pd.to_datetime(h.hour_utc, utc=True)
    def cut(y): return (t >= pd.Timestamp(f"{y}-07-15", tz="UTC")) & (t < pd.Timestamp(f"{y}-09-01", tz="UTC"))
    W = {"jul15aug31_2024": cut(2024), "ctrl25": cut(2025), "post26": cut(2026)}
    W["pre26"] = (h.win == "pre26") if "win" in h else ((t >= pd.Timestamp("2026-05-27", tz="UTC")) & (t < pd.Timestamp("2026-07-15", tz="UTC")))
    W["all"] = pd.Series(True, index=h.index)
    return W

def agreement(h, W):
    rows = []
    d = h.dropna(subset=["drct", "drct_1002", "ws_ms", "ws_1002"])
    calm_k = h.calm.astype(str).str.lower().isin(["true", "1"]) if "calm" in h else (h.ws_ms < 0.5)
    both = d[~calm_k.loc[d.index] & (d.ws_1002 >= 0.5)]
    ucls = pd.cut(both.ws_ms, [-0.01, 1.5, 3, 5, 99], labels=["U1_lt1.5", "U2_1.5-3", "U3_3-5", "U4_gt5"]).astype(str)
    def row(g, win, cls):
        if len(g) < 24: return None
        dd = (g.drct_1002 - g.drct + 180) % 360 - 180
        cm = np.degrees(np.arctan2(np.sin(np.radians(dd)).mean(), np.cos(np.radians(dd)).mean()))
        return dict(window=win, ksav_class=cls, n_h=len(g), signed_mean_deg_1002_minus_ksav=cm, abs_median_deg=np.median(np.abs(dd)),
                    share_within_30=(np.abs(dd) <= 30).mean(), share_within_60=(np.abs(dd) <= 60).mean(),
                    ws_ratio_1002_over_ksav=g.ws_1002.mean() / g.ws_ms.mean(), r_ws=g.ws_1002.corr(g.ws_ms))
    for win, m in W.items():
        g = both[m.loc[both.index]]
        r = row(g, win, "all_noncalm"); rows += [r] if r else []
        for c, gg in g.groupby(ucls.loc[g.index]):
            r = row(gg, win, c); rows += [r] if r else []
        hw = h[m]; hh = hw.dropna(subset=["ws_ms", "ws_1002"])
        if len(hh):
            rows.append(dict(window=win, ksav_class="calm_shares", n_h=len(hh), signed_mean_deg_1002_minus_ksav=np.nan, abs_median_deg=np.nan,
                             share_within_30=calm_k.loc[hh.index].mean(), share_within_60=(hh.ws_1002 < 0.5).mean(),
                             ws_ratio_1002_over_ksav=hh.ws_1002.mean() / hh.ws_ms.mean(), r_ws=np.nan))
    return pd.DataFrame(rows)

def labels(h, W):
    rows = []
    calm_k = h.calm.astype(str).str.lower().isin(["true", "1"]) if "calm" in h else (h.ws_ms < 0.5)
    calm_l = (h.ws_1002 < 0.5) | h.drct_1002.isna()
    for s in ["ogeecheeton", "hudson", "woodville", "la"]:
        b = bearing(SITES[s], P)
        pk = (~calm_k) & (angdiff(h.drct, b) <= HALF); pl = (~calm_l) & (angdiff(h.drct_1002, b) <= HALF)
        ok = h.drct.notna() & h.drct_1002.notna()
        for win, m in W.items():
            mm = m & ok; a, c = pk[mm].values, pl[mm].values
            n = mm.sum()
            if n < 24: continue
            po = (a == c).mean(); pe = a.mean() * c.mean() + (1 - a.mean()) * (1 - c.mean())
            rows.append(dict(site=s, window=win, bearing_to_P=round(b, 1), n_h=int(n), port_share_ksav=a.mean(), port_share_1002=c.mean(),
                             both=int((a & c).sum()), ksav_only=int((a & ~c).sum()), l002_only=int((~a & c).sum()), neither=int((~a & ~c).sum()),
                             share_ksav_port_confirmed_by_1002=(a & c).sum() / max(a.sum(), 1), kappa=(po - pe) / (1 - pe) if pe < 1 else np.nan))
    return pd.DataFrame(rows)

def refit(h):
    """common-hour basis: rows with 1002 wind present; 'ksav_full' = KSAV on every row (reproduces tab:model)."""
    rows = []
    hc = h[h.drct_1002.notna() & h.ws_1002.notna()].copy()
    plans = [("ksav_full", h), ("ksav", hc), ("1002", hc), ("agree", hc)]
    for wind, hh in plans:
        src = "ksav" if wind == "ksav_full" else wind
        for basis in ["raw", "loc"]:
            H = build(hh, src, basis)
            for s in ["ogeecheeton", "hudson", "woodville", "la"]:
                if s == "la" and basis == "loc": continue
                for x in ["none", "tybee"]:
                    try: r = fit_site(H, s, x)
                    except Exception: r = dict(site=s, xi=x, n=0, days=0, delta=np.nan, se=np.nan, lo=np.nan, hi=np.nan, phi=np.nan, R2=np.nan, port_post_h=0)
                    rows.append(dict(wind=wind, basis=basis, hours="all" if wind == "ksav_full" else "common_1002", tau="2026-07-15", last_hour=str(pd.to_datetime(hh.hour_utc, utc=True).max())[:13], **r))
        Hp = build(hh, src, "raw", tau=FAKE, upto=OPEN)
        for s in ["ogeecheeton", "la"]:
            try: r = fit_site(Hp, s, "tybee")
            except Exception: r = dict(site=s, xi="tybee", n=0, days=0, delta=np.nan, se=np.nan, lo=np.nan, hi=np.nan, phi=np.nan, R2=np.nan, port_post_h=0)
            rows.append(dict(wind=wind, basis="raw", hours="all" if wind == "ksav_full" else "common_1002", tau="placebo_2025-11-01_pre-opening_only", last_hour="", **r))
    return pd.DataFrame(rows)

def boot(sa, sb):
    if len(sa) < 5 or len(sb) < 5: return (np.nan,) * 4
    bs = np.array([rng.choice(sa.values, len(sa)).mean() - rng.choice(sb.values, len(sb)).mean() for _ in range(4000)])
    return sa.mean() - sb.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5), (bs < 0).mean()

def so2(w):
    """SO2 from the AQS table alone; windows by calendar; port = 1002 wind within 30 deg of bearing L&A->terminal, ws >= 0.5."""
    w = w.copy(); t = w.index; lt = t.tz_convert(TZ)
    def cut(y0, y1=None):
        return (t >= pd.Timestamp(y0, tz="UTC")) & (t < pd.Timestamp(y1, tz="UTC"))
    W = {"jul15aug31_2024": cut("2024-07-15", "2024-09-01"), "ctrl25": cut("2025-07-15", "2025-09-01"), "pre26": cut("2026-05-27", "2026-07-15"), "post26": cut("2026-07-15", "2026-09-01")}
    port = ((w.ws_1002 >= 0.5) & (angdiff(w.drct_1002, bearing(LA, P)) <= HALF)).values
    night = lt.hour.isin(range(0, 7))
    rows, did = [], []
    for site in ["so2_1002", "so2_0021"]:
        segs = {}
        for win, m in W.items():
            g = w[m].dropna(subset=[site]); x = g[site]; pm = port[m][w[m][site].notna().values]; nt = night[m][w[m][site].notna().values]
            if len(g) < 24: continue
            rows.append(dict(series=site, window=win, n_h=len(g), mean_ppb=x.mean(), median=x.median(), p90=x.quantile(.9), p99=x.quantile(.99),
                             share_gt_2ppb=(x > 2).mean(), mean_port=x[pm].mean() if pm.sum() else np.nan, n_port=int(pm.sum()), mean_nonport=x[~pm].mean(),
                             mean_night_00_06=x[nt].mean(), r_so2_fem_port=g[pm][site].corr(g[pm].fem) if pm.sum() > 30 else np.nan,
                             basis="all hours; AQS table; port = 1002 wind within 30 deg of bearing L&A->terminal, ws>=0.5 m/s"))
            segs[win] = x.groupby(g.index.floor("D")).mean()
            segs[win + "_port"] = x[pm].groupby(g.index[pm].floor("D")).mean() if pm.sum() else pd.Series(dtype=float)
        for lab, a, b in [("post26_minus_ctrl25", "post26", "ctrl25"), ("post26_minus_pre26", "post26", "pre26"), ("ctrl25_minus_2024", "ctrl25", "jul15aug31_2024"),
                          ("port_post26_minus_ctrl25", "post26_port", "ctrl25_port"), ("port_ctrl25_minus_2024", "ctrl25_port", "jul15aug31_2024_port")]:
            if a in segs and b in segs:
                r = boot(segs[a], segs[b]); did.append(dict(series=site, contrast=lab, est_ppb=r[0], lo=r[1], hi=r[2], p_lt0=r[3], n_days=f"{len(segs[a])}/{len(segs[b])}",
                                                           basis="daily means of hourly SO2; all hours; 4000 day-bootstrap seed 8905"))
    return pd.DataFrame(rows), pd.DataFrame(did)

def main(path):
    print("model core:", CORE)
    h = pd.read_csv(path); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True)
    look = pd.read_csv("met/aqs_lookup_v1.csv", dtype=str) if os.path.exists("met/aqs_lookup_v1.csv") else None
    a = pd.concat([read_gz(f"met/aqs_hourly/h_{p}_*.csv.gz") for p in ["61103", "61104", "42401", "88101"]], ignore_index=True)
    w = aqs_wide(a, look); print("61103 treated as knots:", w.attrs["ws_unit_knots"], "| 1002 wind hours:", int(w.ws_1002.notna().sum()), "last:", w.ws_1002.dropna().index.max())
    Q = qualifier_audit(a, look); Q.round(4).to_csv("met/so2_qualifier_audit_v1.csv", index=False)
    h = h.merge(w, left_on="hour_utc", right_index=True, how="left")
    W = windows(h)
    A = agreement(h, W); A.round(4).to_csv("met/wind_ksav_vs_1002_v1.csv", index=False)
    L = labels(h, W); L.round(4).to_csv("met/port_label_agreement_v1.csv", index=False)
    R = refit(h); R.round(4).to_csv("met/hh_model_localwind_v2.csv", index=False)
    S, Dd = so2(w); S.round(4).to_csv("met/so2_windows_v2.csv", index=False); Dd.round(4).to_csv("met/so2_did_v2.csv", index=False)
    pd.set_option("display.width", 250)
    for name, df in [("SO2 QUALIFIER/METHOD AUDIT", Q), ("PORT LABEL", L), ("REFIT (common hours)", R), ("SO2 WINDOWS", S), ("SO2 CONTRASTS", Dd)]:
        print("\n==", name); print(df.round(3).to_string(index=False))

def selftest():
    n = 24 * 200; t = pd.date_range("2026-01-01", periods=n, freq="h", tz="UTC"); r = np.random.default_rng(1)
    drct = r.uniform(0, 360, n); ws = r.gamma(2, 1.5, n)
    h = pd.DataFrame(dict(hour_utc=t, drct=drct, ws_ms=ws, calm=ws < 0.5, smoke=False, pg_class=r.integers(1, 7, n), relh=70.0,
                          win=np.where(t < pd.Timestamp("2026-07-15", tz="UTC"), "pre26", "post26")))
    for s in ["ogeecheeton", "hudson", "woodville", "tybee"]:
        h[f"pm25_{s}"] = r.gamma(4, 1.5, n); h[f"pm25loc_{s}"] = h[f"pm25_{s}"] * 1.5
    rows = []
    for p, v in [("61103", ws / KT + r.normal(0, 1, n)), ("61104", (drct + r.normal(0, 20, n)) % 360), ("42401", r.gamma(1, .5, n)), ("88101", r.gamma(4, 1.6, n))]:
        rows.append(pd.DataFrame(dict(site="1002", poc=3 if p == "88101" else 1, param=p, duration="1 HOUR", datetime_gmt=t.strftime("%Y-%m-%dT%H"), value=v, qualifier=None)))
    rows.append(pd.DataFrame(dict(site="0021", poc=1, param="42401", duration="1 HOUR", datetime_gmt=t.strftime("%Y-%m-%dT%H"), value=r.gamma(1, .4, n), qualifier=None)))
    a = pd.concat(rows, ignore_index=True); a.loc[a.index[a.param == "42401"][:50], "qualifier"] = "V"
    look = pd.DataFrame(dict(param=["61103", "42401"], site=["1002", "1002"], unit=["Knots", "Parts per billion"], method=["", "INSTRUMENTAL - PULSED FLUORESCENT"]))
    w = aqs_wide(a, look); assert w.attrs["ws_unit_knots"]
    Q = qualifier_audit(a, look); assert len(Q) == 2 and Q.share_qualified.max() > 0
    h = h.merge(w, left_on="hour_utc", right_index=True, how="left"); W = windows(h)
    A = agreement(h, W); assert (A[A.ksav_class == "all_noncalm"].share_within_30 > 0.6).all()
    L = labels(h, W); assert len(L) and L.kappa.max() > 0.5
    R = refit(h); assert R.delta.notna().sum() >= 20 and set(R.wind) == {"ksav_full", "ksav", "1002", "agree"}
    S, Dd = so2(w); assert len(S) and len(Dd)
    print("selftest ok", CORE, len(Q), len(A), len(L), len(R), len(S), len(Dd))

if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main(sys.argv[1] if len(sys.argv) > 1 else "hh_hourly_v2.csv")
