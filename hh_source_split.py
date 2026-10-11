"""hh_source_split.py v0.1.1 -- CEAR CS 8903, 2026-10-11 (chat v1.0.15). Two sources, two dates, one fit core.
(v0.1.1: the selftest writes pm25_la = NaN into its synthetic file so that a real T640 in met/aqs_hourly is not attached to synthetic wind.)
Question. CHECKPOINT v13 dates a change in port-sector air at the west-side receptors to autumn 2025 on three instruments (og placebo grid,
SO2 p99 at 1002, T640 monthly port excess) and names a logistics hypothesis: Georgia Ports' lay berth at Ocean Terminal, first used
2025-09-11 19:00 ET, moved vessel pre-staging from an offshore anchorage to a wharf two miles downriver of Garden City Terminal. If hotelling
and manoeuvring emissions relocated, the receptors should see LESS on the GCT bearing and MORE on the Ocean Terminal bearing after
2025-09-11, and the connector date 2026-07-15 should add little once 2025-09-11 is in the model.
Model (gamma = 'ym', the two-year design of hh_model_ym.py):
  y_st = gamma_{hod x mon} + ym_t + m(sector x speed x stability) + b1_s GCT_s(t) + b2_s OT_s(t) + phi_s xi_t + psi smoke_t
         + d1_s GCT_s(t) post1_t + d2_s OT_s(t) post1_t + d3_s GCT_s(t) post2_t + d4_s OT_s(t) post2_t + e_st,
  post1 = 1{t >= 2025-09-11 19:00 ET}, post2 = 1{t >= 2026-07-15}. Sector main effects GCT_s and OT_s enter explicitly: the 30-degree met-cell
  bins straddle the 60-degree source wedges, so they absorb the wedge main effect only in part, and an omitted main effect biases the
  interaction toward zero (the selftest showed -0.8 recovered as -0.3 to -0.5 without them).
  Sectors: wind direction within HALF (30 deg) of the receptor's bearing to each source; where the two wedges overlap (og: GCT 349.6,
  OT ~31) an hour goes to the nearer bearing, so the two labels are disjoint by construction; the overlap width is written to the geometry table.
  Specifications: 'lay' (d1, d2 only), 'conn' (d3, d4 only; the hh_model_ym estimand plus its OT twin), 'both' (all four). CR1 day-clustered SE.
  A receptor with no observations between tau1 and tau2 (Hudson Hill, 2025-09..2026-06) has post1 and post2 selecting the same hours; its
  'lay' and 'conn' rows coincide and 'both' splits them -- it is date-blind and is reported as such.
Placebo grid. For every first-of-month tau' in [--grid-start, --grid-end], the 'lay' specification is refitted with post' = 1{t >= tau'} on
  pre-connector data only; both the GCT and the OT interaction are kept. Summary per site: rank of the true 2025-09-11 estimate among the
  fictitious dates, signed (OT: share of fakes >= true; GCT: share of fakes <= true), and the share of fakes excluding zero by sign.
Descriptive panel. Per receptor and year-month: mean anomaly in GCT-sector hours minus non-sector hours, same for OT-sector, with hour counts.
Grid caveat. A fictitious date one or two months either side of a true step inherits most of it, so rank 2-3 is what a real step looks like;
  the signed rank is read together with the distance between the top fakes and the true date.
Reading rule. The hypothesis is supported only if, under 'lay', d2 > 0 and d1 < 0 at receptors east-facing to OT (hh, la, wv), the true date
  ranks at the top of its grid in the predicted direction for both sectors, and d3/d4 under 'both' do not exclude zero. Any one of these
  failing is reported as such. Ocean Terminal coordinates are the UN/LOCODE OCT terminal point (32.0925, -81.1053; wharf runs ESE-WNW along
  the south bank); the --ot-alt flag refits with (32.0893, -81.1042) as a geometry check.
Inputs: hh_hourly_v2.csv (v3 join); met/aqs_hourly/h_88101_*.csv.gz for the T640 as 'la' if present.
Outputs: met/hh_source_geometry_v1.csv, met/hh_source_split_v1.csv, met/hh_source_split_grid_v1.csv, met/hh_source_split_grid_summary_v1.csv,
         met/hh_source_sector_monthly_v1.csv
Usage: python hh_source_split.py [hh_hourly_v2.csv] [--grid-start 2024-09-01] [--grid-end 2026-04-01] [--ot-alt]  |  python hh_source_split.py selftest
"""
import argparse, glob, os, sys, numpy as np, pandas as pd
TZ = "America/New_York"; HALF = 30.0
T_LAY = pd.Timestamp("2025-09-11 19:00", tz=TZ); T_CONN = pd.Timestamp("2026-07-15", tz=TZ)
SRC = {"gct": (32.1300, -81.1450), "ot": (32.0925, -81.1053)}; OT_ALT = (32.0893, -81.1042)
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223),
         "tybee": (31.994675, -80.84849), "la": (32.090779, -81.130222)}
RECEPTORS = ["ogeecheeton", "woodville", "hudson", "la"]
def bearing(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    x = np.sin(lo2 - lo1) * np.cos(la2); y = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1)
    return (np.degrees(np.arctan2(x, y)) + 360) % 360
def dist_km(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1])); h = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 6371.0 * 2 * np.arcsin(np.sqrt(h))
def angdiff(a, b): return np.abs((a - b + 180) % 360 - 180)
try:
    from hh_model_ym import load; CORE = "hh_model_ym"
except Exception:
    CORE = "embedded"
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
def geometry(src):
    rows = []
    for s in RECEPTORS:
        bg, bo = bearing(SITES[s], src["gct"]), bearing(SITES[s], src["ot"]); sep = angdiff(bg, bo)
        rows.append(dict(site=s, bearing_gct=bg, dist_gct_km=dist_km(SITES[s], src["gct"]), bearing_ot=bo, dist_ot_km=dist_km(SITES[s], src["ot"]),
                         separation_deg=sep, overlap_deg=max(0.0, 2 * HALF - sep), half_width=HALF))
    return pd.DataFrame(rows)
def labels(d, s, src):
    bg, bo = bearing(SITES[s], src["gct"]), bearing(SITES[s], src["ot"]); dg, do = angdiff(d.drct, bg), angdiff(d.drct, bo)
    nc = ~d.calm_b & d.drct.notna()
    return (nc & (dg <= HALF) & (dg <= do)), (nc & (do <= HALF) & (do < dg))
def fit(H, s, spec, src, tau1=T_LAY, tau2=T_CONN, upto=None, xname="tybee"):
    d = H if upto is None else H[H.t < upto]
    if f"pm25_{s}" not in d: return None
    xi = pd.Series(0.0, index=d.index) if xname == "none" else d["a_tybee"]
    ok = d[f"pm25_{s}"].notna() & xi.notna() & d.drct.notna() & d.ws_ms.notna(); d, xi = d[ok], xi[ok]
    g, o = labels(d, s, src); p1 = (d.t >= tau1).astype(float); p2 = (d.t >= tau2).astype(float)
    cols = {}
    if spec in ("lay", "both"): cols["gctXpost1"] = (g & (p1 == 1)).astype(float); cols["otXpost1"] = (o & (p1 == 1)).astype(float)
    if spec in ("conn", "both"): cols["gctXpost2"] = (g & (p2 == 1)).astype(float); cols["otXpost2"] = (o & (p2 == 1)).astype(float)
    X = pd.DataFrame(cols, index=d.index); X["gct"] = g.astype(float); X["ot"] = o.astype(float); X["smoke"] = d.smoke_b
    if xname != "none": X.insert(0, "xi", xi)
    if len(d) < 500 or any(X[c].sum() < 5 for c in cols): return None
    X = pd.concat([X, pd.get_dummies(d.hod.astype(str) + "_" + d.mon.astype(str), dtype=float), pd.get_dummies(d.met_cell, prefix="m", drop_first=True, dtype=float),
                   pd.get_dummies(d.ym, prefix="ym", drop_first=True, dtype=float)], axis=1)
    Xv, yv = X.values, d[f"pm25_{s}"].values; beta, *_ = np.linalg.lstsq(Xv, yv, rcond=None); e = yv - Xv @ beta
    XtXi = np.linalg.pinv(Xv.T @ Xv); groups = pd.Series(np.arange(len(d))).groupby(np.asarray(d.date)).apply(np.array); G = len(groups)
    out = dict(site=s, spec=spec, xi=xname, gamma="ym", tau1=str(tau1.date()), tau2=str(tau2.date()), n=int(len(yv)), days=G,
               first=str(d.t.min().date()), last=str(d.t.max().date()), R2=1 - np.var(e) / np.var(yv))
    for c in cols:
        k = list(X.columns).index(c); a = np.array([XtXi[k] @ (Xv[ix].T @ e[ix]) for ix in groups.values]); se = float(np.sqrt(G / (G - 1) * np.sum(a ** 2)))
        out[c] = beta[k]; out[c + "_se"] = se; out[c + "_lo"] = beta[k] - 1.96 * se; out[c + "_hi"] = beta[k] + 1.96 * se; out[c + "_h"] = int(X[c].sum())
    return out
def monthly_panel(H, src):
    rows = []
    for s in RECEPTORS:
        if f"a_{s}" not in H: continue
        d = H[H[f"a_{s}"].notna() & H.drct.notna()]; g, o = labels(d, s, src); a = d[f"a_{s}"]
        for ym, ix in d.groupby("ym").groups.items():
            gi, oi = g.loc[ix], o.loc[ix]; ai = a.loc[ix]; rest = ~(gi | oi)
            rows.append(dict(site=s, ym=ym, n_h=len(ix), n_gct=int(gi.sum()), n_ot=int(oi.sum()), n_other=int(rest.sum()),
                             gct_excess=ai[gi].mean() - ai[rest].mean() if gi.sum() >= 10 and rest.sum() >= 10 else np.nan,
                             ot_excess=ai[oi].mean() - ai[rest].mean() if oi.sum() >= 10 and rest.sum() >= 10 else np.nan))
    return pd.DataFrame(rows)
def run(H, src, grid_start, grid_end):
    true = pd.DataFrame([r for s in RECEPTORS for sp in ("lay", "conn", "both") if (r := fit(H, s, sp, src))])
    dates = pd.date_range(grid_start, grid_end, freq="MS", tz=TZ); grid = []
    for s in RECEPTORS:
        for tp in dates:
            r = fit(H, s, "lay", src, tau1=tp, upto=T_CONN)
            if r: r["tau_fake"] = str(tp.date()); grid.append(r)
    grid = pd.DataFrame(grid); summ = []
    for s, gg in grid.groupby("site"):
        tr = true[(true.site == s) & (true.spec == "lay")]
        if not len(tr): continue
        dg, do = float(tr.gctXpost1.iloc[0]), float(tr.otXpost1.iloc[0])
        summ.append(dict(site=s, n_fake=len(gg), gct_true=dg, gct_se=float(tr.gctXpost1_se.iloc[0]), gct_grid_mean=gg.gctXpost1.mean(), gct_grid_sd=gg.gctXpost1.std(),
                         gct_rank_signed=int((gg.gctXpost1 <= dg).sum()) + 1, gct_p_le_true=float((gg.gctXpost1 <= dg).mean()),
                         gct_share_fake_neg_excl=float((gg.gctXpost1_hi < 0).mean()), gct_share_fake_pos_excl=float((gg.gctXpost1_lo > 0).mean()),
                         ot_true=do, ot_se=float(tr.otXpost1_se.iloc[0]), ot_grid_mean=gg.otXpost1.mean(), ot_grid_sd=gg.otXpost1.std(),
                         ot_rank_signed=int((gg.otXpost1 >= do).sum()) + 1, ot_p_ge_true=float((gg.otXpost1 >= do).mean()),
                         ot_share_fake_neg_excl=float((gg.otXpost1_hi < 0).mean()), ot_share_fake_pos_excl=float((gg.otXpost1_lo > 0).mean()),
                         most_neg_gct_fake=str(gg.loc[gg.gctXpost1.idxmin(), "tau_fake"]), most_pos_ot_fake=str(gg.loc[gg.otXpost1.idxmax(), "tau_fake"])))
    return true, grid, pd.DataFrame(summ), monthly_panel(H, src)
def main(a):
    src = dict(SRC); tag = ""
    if a.ot_alt: src["ot"] = OT_ALT; tag = "_otalt"
    H = load(a.path); print("core:", CORE, "| rows", len(H), "| span", H.t.min().date(), "..", H.t.max().date(), "| receptors:", [s for s in RECEPTORS if f"pm25_{s}" in H and H[f"pm25_{s}"].notna().any()])
    geo = geometry(src); true, grid, summ, pan = run(H, src, a.grid_start, a.grid_end); os.makedirs("met", exist_ok=True)
    geo.round(3).to_csv(f"met/hh_source_geometry_v1{tag}.csv", index=False); true.round(4).to_csv(f"met/hh_source_split_v1{tag}.csv", index=False)
    grid.round(4).to_csv(f"met/hh_source_split_grid_v1{tag}.csv", index=False); summ.round(4).to_csv(f"met/hh_source_split_grid_summary_v1{tag}.csv", index=False)
    pan.round(3).to_csv(f"met/hh_source_sector_monthly_v1{tag}.csv", index=False)
    pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40)
    print("\n== GEOMETRY"); print(geo.round(1).to_string(index=False))
    show = ["site", "spec", "n", "days"] + [c for c in true.columns if c.endswith(("post1", "post1_se", "post1_h", "post2", "post2_se", "post2_h"))]
    print("\n== TRUE DATES (gamma = ym, xi = tybee)"); print(true[show].round(3).to_string(index=False))
    print("\n== PLACEBO GRID SUMMARY (spec = lay, pre-connector data)"); print(summ.round(3).to_string(index=False))
    print("\n== GRID"); print(grid.pivot_table(index="tau_fake", columns="site", values=["gctXpost1", "otXpost1"]).round(2).to_string())
    print("\n== MONTHLY SECTOR EXCESS (anomaly units)"); print(pan.pivot_table(index="ym", columns="site", values=["gct_excess", "ot_excess"]).round(2).to_string())
def selftest():
    r = np.random.default_rng(11); t = pd.date_range("2024-06-01", "2026-09-30 23:00", freq="h", tz="UTC"); n = len(t); loc = t.tz_convert(TZ)
    drct = r.uniform(0, 360, n); ws = r.gamma(2, 1.6, n); nc = ws >= 0.5; p1 = np.asarray(t >= T_LAY); p2 = np.asarray(t >= T_CONN)
    base = 6 + 1.5 * np.sin(2 * np.pi * loc.dayofyear / 365) + r.normal(0, 1.5, n)
    H = pd.DataFrame(dict(hour_utc=t, drct=drct, ws_ms=ws, calm=ws < 0.5, smoke=False, pg_class=r.integers(1, 7, n))); H["pm25_tybee"] = base + r.normal(0, 0.5, n); H["pm25_la"] = np.nan
    for s in ("ogeecheeton", "woodville", "hudson"):
        bg, bo = bearing(SITES[s], SRC["gct"]), bearing(SITES[s], SRC["ot"]); dg, do = angdiff(drct, bg), angdiff(drct, bo)
        g = nc & (dg <= HALF) & (dg <= do); o = nc & (do <= HALF) & (do < dg)
        inj = (1.0 * g - 0.8 * g * p1) + (0.2 * o + 1.0 * o * p1) if s == "hudson" else (1.0 * g - 0.8 * g * p1)
        H[f"pm25_{s}"] = base + inj + r.normal(0, 1, n)
    H.to_csv("/tmp/_hs.csv", index=False); H2 = load("/tmp/_hs.csv"); true, grid, summ, pan = run(H2, SRC, "2024-09-01", "2026-04-01")
    lay = true[true.spec == "lay"].set_index("site"); both = true[true.spec == "both"].set_index("site")
    assert (lay.gctXpost1 < -0.5).all(), lay.gctXpost1; assert lay.loc["hudson", "otXpost1"] > 0.6, lay.loc["hudson", "otXpost1"]
    assert abs(lay.loc["ogeecheeton", "otXpost1"]) < 0.4; assert (both[["gctXpost2", "otXpost2"]].abs() < 0.5).all().all(), both[["gctXpost2", "otXpost2"]]
    sm = summ.set_index("site"); assert sm.loc["hudson", "ot_rank_signed"] <= 3 and (sm.gct_rank_signed <= 3).all(), sm[["gct_rank_signed", "ot_rank_signed"]]
    print("selftest ok", CORE, len(true), len(grid), len(summ), len(pan), "| hh lay gct/ot:", lay.loc["hudson", ["gctXpost1", "otXpost1"]].round(2).tolist(),
          "| og lay gct/ot:", lay.loc["ogeecheeton", ["gctXpost1", "otXpost1"]].round(2).tolist(), "| ranks gct:", sm.gct_rank_signed.tolist(), "ot(hh):", int(sm.loc["hudson", "ot_rank_signed"]))
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "selftest": selftest()
    else:
        ap = argparse.ArgumentParser(); ap.add_argument("path", nargs="?", default="hh_hourly_v2.csv"); ap.add_argument("--grid-start", default="2024-09-01")
        ap.add_argument("--grid-end", default="2026-04-01"); ap.add_argument("--ot-alt", action="store_true"); main(ap.parse_args())
