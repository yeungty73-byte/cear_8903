import os
import numpy as np, pandas as pd

D = r"C:\Users\TimothyLeung" + "\\"
YEARS = {2011: ["hpms_chatham_2011_zip.csv"], 2012: ["hpms_chatham_2012_zip.csv"],
         2013: ["hpms_chatham_2013_zip.csv"], 2014: ["hpms_chatham_2014_zip.csv"],
         2015: ["hpms_chatham_2015_zip.csv"],
         2016: ["hpms_chatham_2016_v4.csv", "hpms_chatham_2016_v3.csv"],
         2017: ["hpms_chatham_2017_zip.csv"], 2018: ["hpms_chatham_2018.csv"],
         2020: ["hpms_chatham_2020.csv"], 2022: ["hpms_chatham_2022.csv"],
         2024: ["hpms_chatham_2024.csv"]}
ALIAS = {"route_id": ["route_id", "routeid", "rte_id"],
         "begin_poin": ["begin_poin", "begin_point", "beginpoint", "begin_mp", "from_mp"],
         "end_point": ["end_point", "endpoint", "end_poin", "end_mp", "to_mp"],
         "f_system": ["f_system", "f_system_v", "fsystem", "func_class"],
         "route_numb": ["route_numb", "route_number", "routenumber", "route_num"],
         "aadt": ["aadt", "aadt_vn", "aadt_value"],
         "urban_code": ["urban_code", "urbancode", "urban_cod", "urban_co", "urbanid", "urban_id", "urban_area"],
         "facility_type": ["facility_type", "facilitytype", "facility_t", "facility_ty", "facility", "facil_type"]}
NAMES = {404: "I-16", 405: "I-95", 421: "I-516", 26: "US 80", 25: "US 17", 21: "SR 21",
         204: "SR 204", 307: "SR 307", 17: "SR 17"}
SERIES = {"10511000204SPINC": "X-204SP", "1051298652345INC": "X-204SP",
          "1051200115207INC": "X-0-07", "1051200238107INC": "X-0-07", "1051200090213INC": "X-0-07",
          "1051200000007INC": "X-0-07",
          "1051200079700INC": "X-797", "1051200000003INC": "X-797",
          "1051212457895INC": "X-204E", "1051222999459INC": "X-17A"}
SEG = [("1000100020400INC", 32.45, 35.98, "X-204E"),
       ("1000100001700INC", 1.50, 3.02, "X-17A")]
SEG_MAXYR = 2018
CORRIDORS = {"SR 204 corridor": ["1-204", "X-204E", "X-204SP"],
             "SR 17 corridor": ["1-17", "X-17A"],
             "SR 17 + absorbed (unconf)": ["1-17", "X-17A", "2-2223", "2-769", "2-169"],
             "SR 307": ["1-307"]}
FIX_BASE = 2022
RURAL = 99999
FT_MAIN, FT_RAMP = (1, 2), 4
# flat-AADT rule: value on >= FLAT_SHARE of a rid's fed-aid miles (rid >= FLAT_MIN_MI), more than FLAT_DEV from the
# rid's COUNTED (non-default) median in every one of >= FLAT_MIN_CMP other years; only rows with that value flagged
FLAT_SHARE, FLAT_MIN_MI, FLAT_DEV, FLAT_MIN_CMP = 0.50, 3.0, 0.40, 2
FLAT_EXEMPT = set()  # e.g. {(2011, "0512077200")} keeps a flagged value as a real count
DFLT_N, DFLT_NRID = 30, 10
# year factor: imputed AADT (from other years) is scaled by the ratio counted/interpolated on this year's counted
# fed-aid segments, so imputation carries the year's own level (e.g. 2020) instead of the donor years'
SCALE_IMPUTED = True
WATCH = [f"1-{k}" for k in NAMES] + sorted(set(SERIES.values()))


def canon(df):
    df.columns = [c.lower().strip() for c in df.columns]
    ren = {}
    for k, al in ALIAS.items():
        if k not in df.columns:
            hit = next((a for a in al if a in df.columns), None)
            if hit:
                ren[hit] = k
    return df.rename(columns=ren)


def num(df, c):
    return pd.to_numeric(df[c], errors="coerce").astype(float) if c in df.columns else pd.Series(np.nan, index=df.index)


def norm_id(rid):
    s = rid.astype(str).str.strip().str.replace(r"\.0$", "", regex=True)
    return s.where((s.str.len() >= 13) | ~s.str.isdigit(), s.str.zfill(10))


def parse(z):
    long = z.str.len() >= 13
    ftype = pd.Series(np.where(long, z.str[0], "1"), index=z.index)
    sys_ = pd.Series(np.where(long, z.str[4], z.str[3]), index=z.index)
    r10_ramp = ~long & (sys_ == "6")
    route = pd.Series(np.where(long, pd.to_numeric(z.str[5:11], errors="coerce"),
                      np.where(r10_ramp, pd.to_numeric(z.str[4:7], errors="coerce"),
                               pd.to_numeric(z.str[4:8], errors="coerce"))), index=z.index).astype(float)
    r16_num = long & (sys_ == "1") & (route > 999)
    r16_ft = long & (ftype != "1")
    out = pd.DataFrame({"layout": np.where(long, "16", "10"), "ftype": ftype, "sys": sys_, "route": route,
                        "r10_ramp": r10_ramp, "r16_num": r16_num, "r16_ft": r16_ft}, index=z.index)
    out["ramp_id"] = r10_ramp | r16_num | r16_ft
    out["key"] = out["sys"] + "-" + out["route"].astype("Int64").astype(str)
    return out


def resolve_overlap(t):
    t = t.sort_values(["rid", "bp", "aadt"], ascending=[True, True, False])
    prev = t.groupby("rid")["ep"].transform(lambda s: s.cummax().shift())
    t["mi"] = (t["ep"] - np.fmax(t["bp"], prev)).clip(lower=0).astype(float)
    return t.sort_index()


def assign_series(t, y):
    s = t.rid.map(SERIES).fillna(t.key)
    if t.layout.iloc[0] == "16" and y <= SEG_MAXYR:
        mid = (t.bp + t.ep) / 2
        for rid, lo, hi, lab in SEG:
            s[(t.rid == rid) & mid.between(lo, hi)] = lab
    return s


def default_values(rows):
    cnt = rows.groupby("aadt").agg(n=("rid", "size"), nrid=("rid", "nunique"))
    return set(cnt[(cnt.n >= DFLT_N) & (cnt.nrid >= DFLT_NRID)].index)


T = {}
for y, names in YEARS.items():
    p = next((D + n for n in names if os.path.exists(D + n)), None)
    if p is None:
        print(f"{y}: not found")
        continue
    df = canon(pd.read_csv(p, dtype=str, low_memory=False))
    z = norm_id(df["route_id"])
    t = pd.concat([parse(z), pd.DataFrame({"rid": z, "fs": num(df, "f_system"), "rn": num(df, "route_numb"),
                                           "bp": num(df, "begin_poin").round(4), "ep": num(df, "end_point").round(4),
                                           "aadt": num(df, "aadt"), "uc": num(df, "urban_code"),
                                           "fac": num(df, "facility_type")})], axis=1)
    t = t.sort_values("aadt", ascending=False).drop_duplicates(["rid", "bp", "ep"]).sort_index()
    t = resolve_overlap(t)
    t["series"] = assign_series(t, y)
    has_fac = t.fac.notna().mean() > 0.5
    t["ramp"] = (np.where(t.fac.notna(), t.fac == FT_RAMP, t.ramp_id) if has_fac else t.ramp_id).astype(bool)
    t["nonmain"] = (t.fac.notna() & ~t.fac.isin(FT_MAIN + (FT_RAMP,))) if has_fac else False
    t["m15"] = t.fs.between(1, 5) & ~t.ramp & ~t.nonmain
    t["valid"] = (t.aadt > 0) & (t.aadt != 9999)
    T[y] = t

for y, t in T.items():
    t["uc_src"] = np.where(t.uc.notna(), "own", "")
    if t.uc.isna().any():
        donors = sorted([k for k in T if k != y and T[k].layout.iloc[0] == t.layout.iloc[0] and T[k].uc.notna().any()],
                        key=lambda k: abs(k - y))
        for dy in donors:
            miss = t.uc.isna()
            if not miss.any():
                break
            m = T[dy].dropna(subset=["uc"]).groupby("rid").uc.agg(lambda s: s.mode().iloc[0])
            fill = t.loc[miss, "rid"].map(m)
            got = fill.dropna().index
            t.loc[got, "uc"], t.loc[got, "uc_src"] = fill[got].astype(float), f"rid{dy}"
    t["uc_src"] = t.uc_src.replace("", "none")
    t["urban"] = t.uc.notna() & (t.uc != RURAL)
    t["fa"] = t.m15 | ((t.fs == 6) & t.urban & ~t.ramp & ~t.nonmain)
    t["fa_unk"] = (t.fs == 6) & t.uc.isna() & ~t.ramp & ~t.nonmain
    dfa = default_values(t[t.fa & t.valid])
    t["dflt"] = t.fa & t.valid & t.aadt.isin(dfa)
    t["flat"] = False
    t.attrs["dfa"] = sorted(dfa)
    print(f"{y}: c1-5 mainline {t.mi[t.m15].sum():.2f} | fed-aid {t.mi[t.fa].sum():.2f} | defaults {sorted(dfa)}")

rid_med = {y: t[t.fa & t.valid & ~t.dflt].groupby("rid").aadt.median() for y, t in T.items()}
FL = []
for y, t in T.items():
    f = t[t.fa & t.valid]
    for rid, g in f.groupby("rid"):
        L = g.mi.sum()
        if L < FLAT_MIN_MI:
            continue
        w = g.groupby("aadt").mi.sum()
        v, share = w.idxmax(), w.max() / L
        if share < FLAT_SHARE:
            continue
        others = [rid_med[k].get(rid) for k in T if k != y and rid in rid_med[k].index]
        others = [o for o in others if o and o > 0]
        if len(others) >= FLAT_MIN_CMP and all(abs(v - o) / o > FLAT_DEV for o in others):
            idx = g.index[g.aadt == v]
            exempt = (y, rid) in FLAT_EXEMPT
            if not exempt:
                t.loc[idx, "flat"] = True
                t.loc[idx, "dflt"] = True
            FL.append({"yr": y, "rid": rid, "key": g.key.iloc[0], "fs": g.fs.mode().iloc[0], "rid_mi": round(L, 2),
                       "flag_mi": round(t.mi[idx].sum(), 2), "value": v, "share": round(share, 3),
                       "already_default": bool(v in t.attrs["dfa"]), "exempt": exempt,
                       "counted_medians_other_yrs": [round(o) for o in others]})
for y, t in T.items():
    t["ok"] = t.valid & ~t.dflt


def lookup(need, donor, col="aadt", okonly=True):
    x = need[["rid", "bp", "ep"]].copy()
    x["mid"] = (x.bp + x.ep) / 2
    x = x.dropna(subset=["mid"]).reset_index().sort_values("mid")
    dd = donor.loc[donor.ok] if okonly else donor
    d = dd[["rid", "bp", "ep", col]].dropna(subset=["bp"])
    d = d.rename(columns={"bp": "dbp", "ep": "dep", col: "da"}).sort_values("dbp")
    if x.empty or d.empty:
        return pd.Series(np.nan, index=need.index)
    m = pd.merge_asof(x, d, left_on="mid", right_on="dbp", by="rid", direction="backward")
    m["val"] = m.da.where(m.mid <= m.dep + 1e-6)
    return m.set_index("index")["val"].reindex(need.index).astype(float)


def side(need, years):
    val = pd.Series(np.nan, index=need.index)
    yr = pd.Series(np.nan, index=need.index)
    for dy in years:
        miss = val.isna()
        if not miss.any():
            break
        v = lookup(need[miss], T[dy]).dropna()
        val.loc[v.index], yr.loc[v.index] = v, dy
    return val, yr


def interp(rows, y):
    lay = T[y].layout.iloc[0]
    same = [k for k in T if k != y and T[k].layout.iloc[0] == lay]
    a0, y0 = side(rows, sorted([k for k in same if k < y], reverse=True))
    a1, y1 = side(rows, sorted([k for k in same if k > y]))
    both = a0.notna() & a1.notna()
    imp = a0.where(a0.notna(), a1)
    imp[both] = a0[both] + (a1[both] - a0[both]) * (y - y0[both]) / (y1[both] - y0[both])
    return imp, y0, y1, both


YF = []
for y, t in T.items():
    t["aadt_adj"] = t.aadt.where(t.valid).astype(float)
    t["aadt_adj_ns"] = t["aadt_adj"].copy()
    t["imputed"] = False
    t["donor_lo"], t["donor_hi"] = np.nan, np.nan
    cnt_rows = t[t.fa & t.ok]
    ci, _, _, cboth = interp(cnt_rows, y)
    have = ci.notna()
    num_, den_ = (cnt_rows.aadt * cnt_rows.mi)[have].sum(), (ci * cnt_rows.mi)[have].sum()
    fac = num_ / den_ if den_ > 0 else 1.0
    fac_i = ((cnt_rows.aadt * cnt_rows.mi)[cboth].sum() / (ci * cnt_rows.mi)[cboth].sum()) if cboth.any() else np.nan
    YF.append({"yr": y, "factor_all": round(fac, 4), "factor_interp_only": round(fac_i, 4) if pd.notna(fac_i) else np.nan,
               "counted_mi_with_donor": round(cnt_rows.mi[have].sum(), 2),
               "share_of_counted": round(cnt_rows.mi[have].sum() / max(cnt_rows.mi.sum(), 1e-9), 3)})
    need = t[t.dflt]
    if need.empty:
        continue
    imp, y0, y1, both = interp(need, y)
    got = imp.dropna().index
    t.loc[got, "aadt_adj_ns"] = imp[got]
    t.loc[got, "aadt_adj"] = imp[got] * (fac if SCALE_IMPUTED else 1.0)
    t.loc[got, "imputed"] = True
    t.loc[need.index, "donor_lo"], t.loc[need.index, "donor_hi"] = y0, y1
    print(f"{y}: default/flat segments {len(need)} | filled {len(got)} (interp {int(both.sum())}) | "
          f"unfilled miles {need.mi[~need.index.isin(got)].sum():.2f} | year factor {fac:.4f}")
YF = pd.DataFrame(YF).set_index("yr")
print("\nyear factors (counted / interpolated-from-other-years, counted fed-aid segments):\n", YF.to_string())

if FL:
    F = pd.DataFrame(FL)
    extra = []
    for _, r in F.iterrows():
        t = T[r.yr]
        g = t[(t.rid == r.rid) & (t.aadt == r.value) & t.fa]
        extra.append({"vmt_raw": (g.aadt * g.mi).sum(), "vmt_adj": (g.aadt_adj * g.mi).sum(),
                      "aadt_adj_mean": (g.aadt_adj * g.mi).sum() / max(g.mi.sum(), 1e-9),
                      "donors": sorted({int(v) for v in pd.concat([g.donor_lo, g.donor_hi]).dropna()})})
    F = pd.concat([F, pd.DataFrame(extra)], axis=1)
    F["vmt_delta"] = F.vmt_adj - F.vmt_raw
    print("\nflat-AADT flags with VMT impact:\n", F.round(1).to_string(index=False))
    F.to_csv(D + "hpms_flat_flags_v11.csv", index=False)

if FIX_BASE in T:
    b = T[FIX_BASE]
    modal = b.groupby(["rid", "fs"]).mi.sum().reset_index().sort_values("mi").drop_duplicates("rid", keep="last")
    modal = modal.set_index("rid")["fs"].astype(float)
for y, t in T.items():
    if FIX_BASE in T and t.layout.iloc[0] == "16" and y >= 2020:
        mp = lookup(t, T[FIX_BASE], col="fs", okonly=False)
        t["fs_base"] = mp.fillna(t.rid.map(modal)).astype(float)
        t["fixed"] = t.m15 & t.fs_base.between(1, 5)
    else:
        t["fs_base"], t["fixed"] = np.nan, False

summ, panel = [], []
for y, t in T.items():
    m = t[t.m15]
    v_raw = (m.aadt.where(m.valid) * m.mi)
    v_adj = (m.aadt_adj * m.mi)
    fx = m.fixed.astype(bool)
    fa = t[t.fa]
    v_fa, v_fa_ns = fa.aadt_adj * fa.mi, fa.aadt_adj_ns * fa.mi
    summ.append({"yr": y, "c1to5_mainline_mi": m.mi.sum(), "fa_mainline_mi": fa.mi.sum(),
                 "fa_urban_mc_mi": fa.mi[fa.fs == 6].sum(), "fa_unknown_mc_mi": t.mi[t.fa_unk].sum(),
                 "fa_imputed_mi_share": fa.mi[fa.imputed].sum() / fa.mi.sum(), "fa_flat_mi": fa.mi[fa.flat].sum(),
                 "year_factor": YF.loc[y, "factor_all"],
                 "vmt_raw": v_raw.sum(), "vmt_adj": v_adj.sum(), "vmt_fa_adj": v_fa.sum(), "vmt_fa_adj_noscale": v_fa_ns.sum(),
                 "fa_imputed_vmt_share": v_fa[fa.imputed].sum() / v_fa.sum(),
                 "vmt_c1_raw": v_raw[m.fs == 1].sum(),
                 f"vmt_adj_fixed{FIX_BASE}": v_adj[fx].sum() if fx.any() else np.nan,
                 "partial_flag": int(y == 2016)})
    g = m.assign(v_raw=v_raw, v_adj=v_adj).groupby("series").agg(
        sys=("sys", "first"), route=("route", "first"), miles=("mi", "sum"),
        vmt_raw=("v_raw", "sum"), vmt_adj=("v_adj", "sum"),
        imputed_mi=("mi", lambda s: s[m.loc[s.index, "imputed"]].sum()))
    gf = fa.assign(v=v_fa, vns=v_fa_ns).groupby("series").agg(
        fa_miles=("mi", "sum"), fa_vmt=("v", "sum"), fa_vmt_noscale=("vns", "sum"),
        fa_imputed_mi=("mi", lambda s: s[fa.loc[s.index, "imputed"]].sum()))
    g = g.join(gf, how="outer")
    g["yr"] = y
    panel.append(g.reset_index())

S = pd.DataFrame(summ).set_index("yr")
P = pd.concat(panel, ignore_index=True)
print("\nyear summary:\n", S.round(3).to_string())
P.pivot_table(index="series", columns="yr", values="fa_miles", aggfunc="sum").reindex(WATCH).to_csv(D + "hpms_series_check_v11.csv")

C = []
for name, members in CORRIDORS.items():
    sub = P[P.series.isin(members)].groupby("yr")[["fa_miles", "fa_vmt", "fa_vmt_noscale", "fa_imputed_mi"]].sum()
    sub["corridor"] = name
    C.append(sub.reset_index())
C = pd.concat(C, ignore_index=True)
for col in ("fa_vmt", "fa_vmt_noscale", "fa_imputed_mi"):
    w = C.pivot_table(index="corridor", columns="yr", values=col, aggfunc="sum")
    print(f"\ncorridors, {col}:\n", (w / (1000 if "vmt" in col else 1)).round(2).to_string(),
          "\n(vmt in thousands)" if "vmt" in col else "")
C.to_csv(D + "hpms_corridors_v11.csv", index=False)

print("\ngrowth:")
for a, b_ in ((2017, 2018), (2018, 2020), (2017, 2020), (2020, 2022), (2022, 2024)):
    if a in S.index and b_ in S.index:
        g_ = lambda c: f"{S.loc[b_, c] / S.loc[a, c] - 1:+.2%}"
        print(f" {a}->{b_}: fed-aid scaled {g_('vmt_fa_adj')} | fed-aid unscaled {g_('vmt_fa_adj_noscale')} | "
              f"c1-5 adj {g_('vmt_adj')} | class 1 {g_('vmt_c1_raw')}")
P.to_csv(D + "hpms_panel_v11.csv", index=False)
S.to_csv(D + "hpms_year_summary_v11.csv")
YF.to_csv(D + "hpms_year_factors_v11.csv")
print("\nwrote hpms_panel_v11.csv, hpms_year_summary_v11.csv, hpms_series_check_v11.csv, hpms_corridors_v11.csv, "
      "hpms_flat_flags_v11.csv, hpms_year_factors_v11.csv")
