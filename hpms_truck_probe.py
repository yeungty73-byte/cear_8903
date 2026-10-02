import os, re
import numpy as np, pandas as pd

# Truck-AADT coverage probe for the Chatham HPMS extracts (read-only).
# HPMS Field Manual / TMG ch.6: AADT_Single_Unit (FHWA classes 4-7) and AADT_Combination (classes 8-13) are
# PARTIAL-extent items - required on all NHS and Sample Panel sections, optional elsewhere. So coverage is expected
# to be complete on NHS/sample sections and patchy elsewhere; this probe measures that before any panel work.
D = r"C:\Users\TimothyLeung" + "\\"
YEARS = {2011: "hpms_chatham_2011_zip.csv", 2012: "hpms_chatham_2012_zip.csv", 2013: "hpms_chatham_2013_zip.csv",
         2014: "hpms_chatham_2014_zip.csv", 2015: "hpms_chatham_2015_zip.csv", 2016: "hpms_chatham_2016_v4.csv",
         2017: "hpms_chatham_2017_zip.csv", 2018: "hpms_chatham_2018.csv", 2020: "hpms_chatham_2020.csv",
         2022: "hpms_chatham_2022.csv", 2024: "hpms_chatham_2024.csv"}
PAT = {"single": r"^aadt_?sing", "comb": r"^aadt_?(comb|conb)", "nhs": r"^nhs$", "sample": r"^(is_?sample|sample_?id|sampleid)$",
       "rid": r"^(route_id|routeid|rte_id)$", "bp": r"^(begin_poin|begin_point|beginpoint)$",
       "ep": r"^(end_point|endpoint|end_poin)$", "fs": r"^(f_system|fsystem|f_system_v)$", "aadt": r"^aadt$",
       "uc": r"^(urban_code|urbancode|urban_cod)$"}
WATCH = {"SR 307": ["0511030700", "1051100030700INC"], "SR 25/US 17 (1-25)": ["0511002500", "1000100002500INC"],
         "SR 21": ["0511002100", "1000100002100INC"], "I-516": ["0511042100", "1051100042100INC"],
         "SR 17": ["0511001700", "1000100001700INC"]}
rows, cor = [], []
for y, f in YEARS.items():
    if not os.path.exists(D + f):
        continue
    df = pd.read_csv(D + f, dtype=str, low_memory=False)
    df.columns = [c.lower().strip() for c in df.columns]
    col = {k: next((c for c in df.columns if re.search(p, c)), None) for k, p in PAT.items()}
    n = lambda k: pd.to_numeric(df[col[k]], errors="coerce").astype(float) if col[k] else pd.Series(np.nan, index=df.index)
    rid = df[col["rid"]].astype(str).str.strip().str.replace(r"\.0$", "", regex=True)
    rid = rid.where((rid.str.len() >= 13) | ~rid.str.isdigit(), rid.str.zfill(10))
    t = pd.DataFrame({"rid": rid, "bp": n("bp").round(4), "ep": n("ep").round(4), "fs": n("fs"), "aadt": n("aadt"),
                      "su": n("single"), "cu": n("comb"), "nhs": n("nhs"), "uc": n("uc")})
    t = t.sort_values("aadt", ascending=False).drop_duplicates(["rid", "bp", "ep"])
    t["mi"] = (t.ep - t.bp).clip(lower=0)
    smp = df.loc[t.index, col["sample"]] if col["sample"] else pd.Series(np.nan, index=t.index)
    t["sample"] = smp.notna() & ~smp.astype(str).str.strip().isin(["", "0", "nan", "None"])
    fa = t[(t.fs.between(1, 5)) | ((t.fs == 6) & t.uc.notna() & (t.uc != 99999))]
    ok = lambda s: s.notna() & (s > 0) & (s != 9999)
    has = ok(fa.su) | ok(fa.cu)
    nhs = fa.nhs.fillna(0) > 0
    share = ((fa.su.where(ok(fa.su), 0) + fa.cu.where(ok(fa.cu), 0)) / fa.aadt).where(has & (fa.aadt > 0))
    rows.append({"yr": y, "single_col": col["single"], "comb_col": col["comb"], "nhs_col": col["nhs"],
                 "sample_col": col["sample"], "fa_mi": fa.mi.sum(), "truck_mi": fa.mi[has].sum(),
                 "truck_mi_share": fa.mi[has].sum() / fa.mi.sum(), "nhs_mi": fa.mi[nhs].sum(),
                 "nhs_truck_share": fa.mi[nhs & has].sum() / max(fa.mi[nhs].sum(), 1e-9),
                 "sample_mi": fa.mi[fa["sample"]].sum(),
                 "nonnhs_truck_share": fa.mi[~nhs & has].sum() / max(fa.mi[~nhs].sum(), 1e-9),
                 "truck_pct_median": round(100 * share.median(), 1) if share.notna().any() else np.nan,
                 "distinct_cu_values": int(fa.cu[ok(fa.cu)].nunique())})
    for name, ids in WATCH.items():
        g = t[t.rid.isin(ids) & t.mi.gt(0)]
        if g.empty:
            continue
        w = g.mi
        cor.append({"yr": y, "corridor": name, "mi": round(w.sum(), 2),
                    "aadt_wmean": round((g.aadt * w).sum() / w.sum()),
                    "comb_wmean": round((g.cu.where(ok(g.cu)) * w).sum() / w[ok(g.cu)].sum()) if ok(g.cu).any() else np.nan,
                    "single_wmean": round((g.su.where(ok(g.su)) * w).sum() / w[ok(g.su)].sum()) if ok(g.su).any() else np.nan,
                    "truck_mi_share": round(w[ok(g.cu) | ok(g.su)].sum() / w.sum(), 2),
                    "nhs_share": round(w[g.nhs.fillna(0) > 0].sum() / w.sum(), 2),
                    "distinct_cu": int(g.cu[ok(g.cu)].nunique())})
R = pd.DataFrame(rows).set_index("yr")
C = pd.DataFrame(cor)
pd.set_option("display.width", 250)
print("truck AADT coverage on the Federal-aid mainline universe (miles):\n", R.round(3).to_string())
if len(C):
    print("\ncorridors (mile-weighted; combination = classes 8-13, single = 4-7):")
    print(C.pivot_table(index=["corridor"], columns="yr", values="comb_wmean").to_string())
    print("\ncorridor detail:\n", C.to_string(index=False))
R.to_csv(D + "hpms_truck_coverage_probe.csv")
C.to_csv(D + "hpms_truck_corridors_probe.csv", index=False)
print("\nwrote hpms_truck_coverage_probe.csv, hpms_truck_corridors_probe.csv")
