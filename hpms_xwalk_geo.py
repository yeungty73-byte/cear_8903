import os, glob, re
import numpy as np, pandas as pd, geopandas as gpd, shapely, pyogrio
from shapely.geometry import box

D = r"C:\Users\TimothyLeung" + "\\"
BOX = (-81.45, 31.70, -80.75, 32.30)
UTM, MI, BUF = 32617, 1609.344, 20
CONF, MIN_RESID_MI = 0.8, 0.10
CNTY = "051"
# year -> (local source or None, cache file). 2022 slot uses BTS HPMS 2024 geometry (shared IDs).
GEO = {2018: (None, "hpms_geo_2018.gpkg"),
       2020: ("auto:2020", "hpms_geo_2020bts.gpkg"),
       2022: ("auto:2024", "hpms_geo_2024bts.gpkg")}
PAIRS = [(2018, 2022), (2018, 2020)]
YEARS = {2011: "hpms_chatham_2011_zip.csv", 2012: "hpms_chatham_2012_zip.csv", 2013: "hpms_chatham_2013_zip.csv",
         2014: "hpms_chatham_2014_zip.csv", 2015: "hpms_chatham_2015_zip.csv", 2016: "hpms_chatham_2016_v4.csv",
         2017: "hpms_chatham_2017_zip.csv", 2018: "hpms_chatham_2018.csv", 2020: "hpms_chatham_2020.csv",
         2022: "hpms_chatham_2022.csv", 2024: "hpms_chatham_2024.csv"}
WATCH_KEYS = ["2-1152", "2-2223", "2-769", "2-169", "2-2381", "2-107", "1-17", "1-204"]
WATCH_TGT = ["986523", "124578", "229994", "10511000017COINC"]
GAIN_ROUTES = [787, 2386, 17, 668, 1762, 574]
ALIAS = {"route_id": ["route_id", "routeid", "rte_id"],
         "begin_poin": ["begin_poin", "begin_point", "beginpoint", "begin_mp", "from_mp", "from_measure"],
         "end_point": ["end_point", "endpoint", "end_poin", "end_mp", "to_mp", "to_measure"],
         "f_system": ["f_system", "f_system_v", "fsystem", "func_class"],
         "aadt": ["aadt", "aadt_vn", "aadt_value"]}
U = lambda s: s.union_all() if hasattr(s, "union_all") else s.unary_union


def fmap(cols):
    low = {str(c).lower(): c for c in cols}
    return {k: next((low[a] for a in al if a in low), None) for k, al in ALIAS.items()}


def norm_id(rid):
    s = rid.astype(str).str.strip().str.replace(r"\.0$", "", regex=True)
    return s.where((s.str.len() >= 13) | ~s.str.isdigit(), s.str.zfill(10))


def parse(z):
    long = z.str.len() >= 13
    ft = pd.Series(np.where(long, z.str[0], "1"), index=z.index)
    sy = pd.Series(np.where(long, z.str[4], z.str[3]), index=z.index)
    r10 = ~long & (sy == "6")
    rt = pd.Series(np.where(long, pd.to_numeric(z.str[5:11], errors="coerce"),
                   np.where(r10, pd.to_numeric(z.str[4:7], errors="coerce"),
                            pd.to_numeric(z.str[4:8], errors="coerce"))), index=z.index).astype(float)
    ramp = r10 | (long & (sy == "1") & (rt > 999)) | (long & (ft != "1"))
    key = sy + "-" + rt.astype("Int64").astype(str)
    return key, rt, ramp


def find_gdb(tag):
    yr = tag.split(":")[1]
    hits = sorted(set(glob.glob(D + "*.gdb") + glob.glob(D + "hpms_*_bts\\**\\*.gdb", recursive=True)))
    hits = [h for h in hits if yr in h]
    print(f"  gdb candidates for {yr}: {hits or 'none'}")
    return hits[0] if hits else None


def pick_layer(path):
    L = pyogrio.list_layers(path)
    names = [str(n) for n, _ in L]
    ga = [n for n in names if "georgia" in n.lower() or re.search(r"(?:^|_)ga(?:$|_)", n.lower())]
    print(f"  layers ({len(names)}): {names[:8]}{' ...' if len(names) > 8 else ''} -> {ga or 'no Georgia layer'}")
    return ga[0] if ga else None


def tidy(g):
    g.columns = [c.lower() if c != "geometry" else c for c in g.columns]
    g = g.set_geometry("geometry")
    m = fmap(g.columns)
    if not (m["route_id"] and m["begin_poin"] and m["end_point"]):
        print("  fields lack id/mileposts:", list(g.columns)[:30])
        return None
    g = g.rename(columns={v: k for k, v in m.items() if v})
    g["rid"] = norm_id(g["route_id"])
    for c in ("begin_poin", "end_point", "f_system", "aadt"):
        g[c] = pd.to_numeric(g[c], errors="coerce").astype(float) if c in g else np.nan
    g = g.rename(columns={"begin_poin": "bp", "end_point": "ep", "f_system": "fs"})
    g = g[g.geometry.notna() & ~g.geometry.is_empty].copy()
    g["geometry"] = shapely.force_2d(g.geometry.values)
    g["key"], g["route"], g["ramp"] = parse(g["rid"])
    g = g[["rid", "key", "route", "ramp", "bp", "ep", "fs", "aadt", "geometry"]].to_crs(UTM)
    print(f"  tidy: {len(g)} features | rids {g.rid.nunique()} | fs1-5 mainline "
          f"{(g.fs.between(1, 5) & ~g.ramp).sum()} | county {CNTY} share {(g.rid.str[1:4] == CNTY).mean():.2f}")
    return g


def load(y):
    src, cache = GEO[y]
    cp = D + cache
    if os.path.exists(cp):
        print(f"\n{y}: cached {cache}")
        return tidy(gpd.read_file(cp))
    if src is None:
        print(f"\n{y}: no cache and no source")
        return None
    path = find_gdb(src) if src.startswith("auto:") else src
    if not path:
        print(f"\n{y}: no .gdb found - run hpms_fetch_bts.py (or extract the BTS download into {D}) and rerun")
        return None
    print(f"\n{y}: local {path}")
    lyr = pick_layer(path)
    if lyr is None:
        return None
    g = gpd.read_file(path, layer=lyr, bbox=gpd.GeoSeries([box(*BOX)], crs=4326))
    print(f"  read {len(g)} features in bbox from layer {lyr}")
    if len(g):
        g.to_file(cp, driver="GPKG")
        print(f"  cached {cache}")
    return tidy(g)


def main15(g):
    return g[g.fs.between(1, 5) & ~g.ramp]


def mp_range(s, zone):
    seg = s[s.geometry.intersection(zone).length >= 0.5 * s.geometry.length]
    return f"{seg.bp.min():.2f}-{seg.ep.max():.2f}" if len(seg) else "-"


def xwalk(A, B, ya, yb, k=3):
    A, B = main15(A), main15(B)
    Bu = {r: U(t.geometry) for r, t in B.groupby("rid")}
    rows = []
    for rid, a in A.groupby("rid"):
        ga = U(a.geometry)
        same = Bu.get(rid)
        resid = ga.difference(same.buffer(BUF)) if same is not None else ga
        same_share = 1 - resid.length / ga.length if ga.length else np.nan
        if resid.length / MI < MIN_RESID_MI:
            continue
        zone = resid.buffer(BUF)
        near = B[(B.rid != rid) & B.intersects(zone)]
        cands = []
        for r2, t in near.groupby("rid"):
            gb = Bu[r2]
            fwd = resid.intersection(gb.buffer(BUF)).length / resid.length
            rev = gb.intersection(zone).length / gb.length
            cands.append({"m_rid": r2, "m_key": t.key.iloc[0], "m_share": round(fwd, 3), "m_rev": round(rev, 3),
                          "m_mi": round(gb.length / MI, 3), "m_mp": mp_range(t, zone),
                          "m_fs": t.fs.mode().iloc[0] if t.fs.notna().any() else np.nan,
                          "m_aadt_med": t.aadt.median()})
        cands.sort(key=lambda c: -c["m_share"])
        base = {"pair": f"{ya}->{yb}", "rid": rid, "key": a.key.iloc[0], "rid_mi": round(ga.length / MI, 3),
                "same_rid_share": round(same_share, 3), "resid_mi": round(resid.length / MI, 3),
                "resid_mp": mp_range(a, zone), "aadt_med": a.aadt.median()}
        for i, c in enumerate(cands[:k] or [{}]):
            st = ""
            if c:
                st = ("CONFIRMED 1:1" if c["m_share"] >= CONF and c["m_rev"] >= CONF else
                      "CONFIRMED part" if c["m_share"] >= CONF else "weak")
            rows.append({**base, "rank": i + 1, **c, "status": st})
    return pd.DataFrame(rows)


def series_lines(R):
    top = R[(R["rank"] == 1) & (R.status == "CONFIRMED 1:1") & (R.same_rid_share < 0.05)]
    out = []
    for _, r in top.iterrows():
        lab = f"X-{r.key}"
        out.append(f'    "{r.rid}": "{lab}", "{r.m_rid}": "{lab}",  # {r.pair} share {r.m_share} rev {r.m_rev}')
    return out


G = {y: load(y) for y in sorted({y for p in PAIRS for y in p})}
allR, lines = [], []
for ya, yb in PAIRS:
    if G.get(ya) is None or G.get(yb) is None:
        print(f"\nskip {ya}->{yb}: missing geometry")
        continue
    for a_, b_ in ((ya, yb), (yb, ya)):
        R = xwalk(G[a_], G[b_], a_, b_)
        if R.empty:
            continue
        allR.append(R)
        lines += series_lines(R)
        w = R[R.key.isin(WATCH_KEYS) | R.m_rid.astype(str).str.contains("|".join(WATCH_TGT), na=False)
              | R.rid.str.contains("|".join(WATCH_TGT))]
        cols = ["rid", "key", "rid_mi", "same_rid_share", "resid_mi", "resid_mp", "rank", "m_rid", "m_key",
                "m_share", "m_rev", "m_mp", "m_fs", "status"]
        print(f"\n{a_}->{b_}: {R.rid.nunique()} rids with >= {MIN_RESID_MI} mi unmatched residual | "
              f"rank-1 status {R[R['rank'] == 1].status.value_counts().to_dict()}")
        print(" watch pieces:\n", w[cols].to_string(index=False) if len(w) else " none")
if allR:
    X = pd.concat(allR, ignore_index=True)
    X.to_csv(D + "hpms_xwalk_geo_v5.csv", index=False)
    print("\nwrote hpms_xwalk_geo_v5.csv")
with open(D + "hpms_series_suggest.txt", "w") as f:
    f.write("\n".join(sorted(set(lines))))
print(f"\nSERIES suggestions (whole-rid 1:1 only; paste into hpms_panel_v4.py SERIES): {len(set(lines))}")
for l in sorted(set(lines)):
    print(l)


def resolve_overlap(t):
    t = t.sort_values(["rid", "bp", "a"], ascending=[True, True, False])
    prev = t.groupby("rid")["ep"].transform(lambda s: s.cummax().shift())
    t["mi"] = (t["ep"] - np.fmax(t["bp"], prev)).clip(lower=0).astype(float)
    return t.sort_index()


print("\nclass 1-5 mainline (overlap-resolved, ramps excluded) by inventory direction / default scan:")
TAB, aadt_rows = {}, []
for y, f in YEARS.items():
    if not os.path.exists(D + f):
        continue
    df = pd.read_csv(D + f, dtype=str, low_memory=False)
    df.columns = [c.lower().strip() for c in df.columns]
    m = fmap(df.columns)
    if not all(m.values()):
        print(f" {y}: missing {[k for k, v in m.items() if not v]}")
        continue
    n_ = lambda c: pd.to_numeric(df[m[c]], errors="coerce").astype(float)
    t = pd.DataFrame({"rid": norm_id(df[m["route_id"]]), "fs": n_("f_system"), "a": n_("aadt"),
                      "bp": n_("begin_poin").round(4), "ep": n_("end_point").round(4)})
    t = t.sort_values("a", ascending=False).drop_duplicates(["rid", "bp", "ep"]).sort_index()
    t["key"], t["route"], t["ramp"] = parse(t["rid"])
    t = resolve_overlap(t)
    TAB[y] = t
    t = t[t.fs.between(1, 5) & ~t.ramp]
    if t.rid.str.len().max() >= 13:
        print(f" {y}: dir {t.groupby(t.rid.str[13:]).mi.sum().round(2).to_dict()}")
    ok = (t.a > 0) & (t.a != 9999)
    s = t[ok]
    cnt = s.groupby("a").agg(n=("rid", "size"), nrid=("rid", "nunique"))
    dflt = set(cnt[(cnt.n >= 30) & (cnt.nrid >= 10)].index)
    flag = s.a.isin(dflt)
    v = s.a * s.mi
    aadt_rows.append({"yr": y, "c1to5_mi": t.mi.sum(), "aadt_missing_mi": t.mi[~ok].sum(),
                      "n_default_values": len(dflt), "default_mi_share": s.mi[flag].sum() / s.mi.sum(),
                      "c1_default_mi_share": s.mi[flag & (s.fs == 1)].sum() / max(s.mi[s.fs == 1].sum(), 1e-9),
                      "vmt_all": v.sum(), "vmt_counted_only": v[~flag].sum(),
                      "default_vmt_share": v[flag].sum() / v.sum(), "default_values": sorted(dflt)[:8]})
A = pd.DataFrame(aadt_rows).set_index("yr")
print("\nrepeated-AADT (likely default) scan, class 1-5 mainline:\n", A.round(3).to_string())
A.to_csv(D + "hpms_aadt_default_flags.csv")

if 2022 in TAB and 2024 in TAB:
    t22, t24 = TAB[2022], TAB[2024]
    g24 = t24[t24.fs.between(1, 5) & ~t24.ramp & t24.route.isin(GAIN_ROUTES)]
    print("\n2022->2024 gain check (2024 class 1-5 mainline rids on gain routes, vs same rid in 2022):")
    rows = []
    for rid, s in g24.groupby("rid"):
        p = t22[t22.rid == rid]
        p15 = p[p.fs.between(1, 5) & ~p.ramp]
        rows.append({"rid": rid, "key": s.key.iloc[0], "mi_2024": round(s.mi.sum(), 3),
                     "mi_2022_c1to5": round(p15.mi.sum(), 3), "mi_2022_any_fs": round(p.mi.sum(), 3),
                     "fs_2022": p.groupby("fs").mi.sum().round(2).to_dict(), "fs_2024": s.groupby("fs").mi.sum().round(2).to_dict(),
                     "verdict": ("absent 2022: new inventory or relabel" if p.empty else
                                 "fs reclass up (was 6/7)" if p15.mi.sum() < s.mi.sum() - 0.05 and p.mi.sum() >= s.mi.sum() - 0.05 else
                                 "extended" if p.mi.sum() < s.mi.sum() - 0.05 else "no gain on this rid")})
    GC = pd.DataFrame(rows)
    print(GC.to_string(index=False))
    GC.to_csv(D + "hpms_gain_check_2022_2024.csv", index=False)
print("\nwrote hpms_aadt_default_flags.csv, hpms_gain_check_2022_2024.csv")
