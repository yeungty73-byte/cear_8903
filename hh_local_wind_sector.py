"""hh_local_wind_sector.py v0.1 -- CEAR CS 8903, 2026-10-11 (chat v1.0.14)
Every port-sector quantity so far (delta_s, m_s, the sector rose) labels hours with the airport wind, KSAV, 12 km WNW of the
receptors. AQS site 13-051-1002 (L&A pumping station, inside the cluster) has recorded on-site resultant wind since 2014
(61103 speed, 61104 direction) and SO2 since 1998 (42401; EPA monitoring objective 'source oriented'). Three questions, one
basis each:
 (1) Agreement. Hour by hour, KSAV against 1002: circular direction difference, share within 30 deg, speed ratio, by KSAV
     speed class and by window. Then the label that enters eq:site, Port_s(t) = non-calm and |drct - bearing(s -> P)| <= 30,
     under each wind source: confusion table per receptor, Cohen's kappa, share of KSAV port hours that 1002 also calls port.
 (2) Re-fit. hh_model.fit_site() unchanged; the wind columns (drct, ws_ms, calm) swapped to 1002. Receptors og/hh/wv on the raw
     and the loc-corrected basis, the T640 as receptor 'la'; xi in {none, tybee}; and, per the ledger rule, the 2025-11-01
     placebo date on pre-opening data with the same wind source.
 (3) SO2. 42401 at 1002 and 0021 by window (same calendar window 2024, ctrl25, post26 = 15 Jul-31 Aug; pre26 as in the file),
     port and non-port hours under 1002 wind, night 00-06 LT; daily-mean post26 - ctrl25 with a 4000-draw day bootstrap,
     seed 8905, all hours (SO2 is not a smoke species; the basis is stated in the row); hourly r(SO2, T640) in port hours.
Inputs:  hh_hourly_v2.csv; met/aqs_hourly/h_61103_*.csv.gz, h_61104_*.csv.gz, h_42401_*.csv.gz, h_88101_*.csv.gz
         (hh_store long form: site, poc, param, duration, datetime_gmt 'YYYY-MM-DDTHH', value, qualifier); met/aqs_lookup_v1.csv (units).
Outputs: met/wind_ksav_vs_1002_v1.csv, met/port_label_agreement_v1.csv, met/hh_model_localwind_v1.csv,
         met/so2_windows_v1.csv, met/so2_did_v1.csv
Usage:   python hh_local_wind_sector.py [hh_hourly_v2.csv]     |     python hh_local_wind_sector.py selftest
Caveats: AQS resultant wind is a vector mean over the hour (calms pull the speed down); KSAV ASOS is a 2-min scalar
         observation. 1002 wind ends 2026-08-01 in the current pull (re-pull after the AQS lag clears). 61103 is in knots
         in AQS; converted when the lookup says so. The 1002 anemometer height is not in the AQS record; no height correction.
"""
import sys, numpy as np, pandas as pd
import hh_model as M
from hh_model import fit_site, bearing, angdiff, SITES, P, HALF
TZ = "America/New_York"; OPEN = pd.Timestamp("2026-07-15", tz=TZ); FAKE = pd.Timestamp("2025-11-01", tz=TZ)
LA = (32.090779, -81.130222); SITES["la"] = LA
KT = 0.514444
rng = np.random.default_rng(8905)

def read_gz(pattern):
    from hh_store import read_gz_glob
    return read_gz_glob(pattern, dtype={"site": str, "param": str})

def aqs_wide(a, look=None):
    """long AQS hourly -> wide hourly table per site: ws_1002, drct_1002, so2_1002, so2_0021, fem (T640 1002 poc 3)."""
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

def build(h, wind, basis, tau=OPEN, upto=None):
    """hh_model.load() logic on an in-memory table, with the wind source and PM basis chosen; returns H for fit_site."""
    H = h.copy()
    H["t"] = pd.to_datetime(H.hour_utc, utc=True); loc = H.t.dt.tz_convert(TZ)
    if upto is not None: H = H[loc < upto].copy(); loc = loc[loc < upto]
    H["date"], H["hod"], H["mon"] = loc.dt.date, loc.dt.hour, loc.dt.month
    H["post"] = (loc >= tau).astype(int)
    H["smoke_b"] = H.smoke.astype(str).str.lower().isin(["true", "1"]).astype(int) if "smoke" in H else 0
    if wind == "1002":
        H["drct"], H["ws_ms"] = H.drct_1002, H.ws_1002
        H["calm_b"] = (H.ws_1002 < 0.5) | H.drct_1002.isna()
    else:
        H["calm_b"] = H.calm.astype(str).str.lower().isin(["true", "1"])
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
        hw = h[m]; n = len(hw.dropna(subset=["ws_ms", "ws_1002"]))
        if n:
            hh = hw.dropna(subset=["ws_ms", "ws_1002"])
            rows.append(dict(window=win, ksav_class="calm_shares", n_h=n, signed_mean_deg_1002_minus_ksav=np.nan, abs_median_deg=np.nan,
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
    rows = []
    for wind in ["ksav", "1002"]:
        for basis in ["raw", "loc"]:
            H = build(h, wind, basis)
            for s in ["ogeecheeton", "hudson", "woodville", "la"]:
                if s == "la" and basis == "loc": continue
                for x in ["none", "tybee"]:
                    try: r = fit_site(H, s, x)
                    except Exception as ex: r = dict(site=s, xi=x, n=0, days=0, delta=np.nan, se=np.nan, lo=np.nan, hi=np.nan, phi=np.nan, R2=np.nan, port_post_h=0)
                    rows.append(dict(wind=wind, basis=basis, tau="2026-07-15", **r))
        Hp = build(h, wind, "raw", tau=FAKE, upto=OPEN)
        for s in ["ogeecheeton", "la"]:
            try: r = fit_site(Hp, s, "tybee")
            except Exception: r = dict(site=s, xi="tybee", n=0, days=0, delta=np.nan, se=np.nan, lo=np.nan, hi=np.nan, phi=np.nan, R2=np.nan, port_post_h=0)
            rows.append(dict(wind=wind, basis="raw", tau="placebo_2025-11-01_pre-opening_only", **r))
    return pd.DataFrame(rows)

def boot(sa, sb):
    if len(sa) < 5 or len(sb) < 5: return (np.nan,) * 4
    bs = np.array([rng.choice(sa.values, len(sa)).mean() - rng.choice(sb.values, len(sb)).mean() for _ in range(4000)])
    return sa.mean() - sb.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5), (bs < 0).mean()

def so2(h, W):
    t = pd.to_datetime(h.hour_utc, utc=True); lt = t.dt.tz_convert(TZ)
    port = ((h.ws_1002 >= 0.5) & (angdiff(h.drct_1002, bearing(LA, P)) <= HALF)).values
    night = lt.dt.hour.between(0, 6).values
    rows, did = [], []
    for site in ["so2_1002", "so2_0021"]:
        segs = {}
        for win, m in W.items():
            if win == "all": continue
            g = h[m].dropna(subset=[site]); x = g[site]; pm = port[g.index.values]
            if len(g) < 24: continue
            nt = night[g.index.values]
            rows.append(dict(series=site, window=win, n_h=len(g), mean_ppb=x.mean(), median=x.median(), p90=x.quantile(.9), p99=x.quantile(.99),
                             share_gt_2ppb=(x > 2).mean(), mean_port=x[pm].mean(), n_port=int(pm.sum()), mean_nonport=x[~pm].mean(),
                             mean_night_00_06=x[nt].mean(), r_so2_fem_port=g[pm][site].corr(g[pm].fem) if pm.sum() > 30 else np.nan,
                             basis="all hours; port = 1002 wind within 30 deg of bearing L&A->terminal, ws>=0.5 m/s"))
            segs[win] = x.groupby(t[g.index].dt.floor("D")).mean()
            segs[win + "_port"] = x[pm].groupby(t[g.index][pm].dt.floor("D")).mean() if pm.sum() else pd.Series(dtype=float)
        for lab, a, b in [("post26_minus_ctrl25", "post26", "ctrl25"), ("post26_minus_pre26", "post26", "pre26"), ("ctrl25_minus_2024", "ctrl25", "jul15aug31_2024"),
                          ("port_post26_minus_ctrl25", "post26_port", "ctrl25_port")]:
            if a in segs and b in segs:
                r = boot(segs[a], segs[b]); did.append(dict(series=site, contrast=lab, est_ppb=r[0], lo=r[1], hi=r[2], p_lt0=r[3], n_days=f"{len(segs[a])}/{len(segs[b])}",
                                                           basis="daily means of hourly SO2; all hours; 4000 day-bootstrap seed 8905"))
    return pd.DataFrame(rows), pd.DataFrame(did)

def main(path):
    h = pd.read_csv(path); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True)
    look = pd.read_csv("met/aqs_lookup_v1.csv", dtype=str) if __import__("os").path.exists("met/aqs_lookup_v1.csv") else None
    a = pd.concat([read_gz(f"met/aqs_hourly/h_{p}_*.csv.gz") for p in ["61103", "61104", "42401", "88101"]], ignore_index=True)
    w = aqs_wide(a, look); print("61103 treated as knots:", w.attrs["ws_unit_knots"], "| 1002 wind hours:", int(w.ws_1002.notna().sum()), "last:", w.ws_1002.dropna().index.max())
    h = h.merge(w, left_on="hour_utc", right_index=True, how="left")
    W = windows(h)
    A = agreement(h, W); A.round(4).to_csv("met/wind_ksav_vs_1002_v1.csv", index=False)
    L = labels(h, W); L.round(4).to_csv("met/port_label_agreement_v1.csv", index=False)
    R = refit(h); R.round(4).to_csv("met/hh_model_localwind_v1.csv", index=False)
    S, Dd = so2(h, W); S.round(4).to_csv("met/so2_windows_v1.csv", index=False); Dd.round(4).to_csv("met/so2_did_v1.csv", index=False)
    pd.set_option("display.width", 250)
    for name, df in [("WIND AGREEMENT", A), ("PORT LABEL", L), ("REFIT", R), ("SO2 WINDOWS", S), ("SO2 CONTRASTS", Dd)]:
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
    look = pd.DataFrame(dict(param=["61103"], unit=["Knots"]))
    w = aqs_wide(pd.concat(rows, ignore_index=True), look); assert w.attrs["ws_unit_knots"]
    h = h.merge(w, left_on="hour_utc", right_index=True, how="left"); W = windows(h)
    A = agreement(h, W); assert (A[A.ksav_class == "all_noncalm"].share_within_30 > 0.6).all()
    L = labels(h, W); assert len(L) and L.kappa.max() > 0.5
    R = refit(h); assert R.delta.notna().sum() >= 10
    S, Dd = so2(h, W); assert len(S) and len(Dd)
    print("selftest ok", len(A), len(L), len(R), len(S), len(Dd))

if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main(sys.argv[1] if len(sys.argv) > 1 else "hh_hourly_v2.csv")
