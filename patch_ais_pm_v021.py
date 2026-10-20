# patch_ais_pm_v021.py -- 2026-10-20 CEAR v1.0.32 (turn 6). hh_ais_pm_2023_v02 v0.2 -> v0.2.1 after STOP 2 failed on the real daily file:
# "J1: 2745 duplicate date_local rows remain after filtering" with no duplicate-structure table printed, so d_1999_2026_plus_epd_v1.csv does
# not carry the AQS column names sample_duration / pollutant_standard the fixture assumed (I1 of METHOD_NOTES FX violated again: header not
# printed before the join was coded). v0.2.1 rule J1b, generic and self-documenting: (1) print the header; (2) restrict to the year before any
# duplicate count; (3) list the columns whose values vary inside duplicated dates; (4) for each candidate key column present -- sample_duration,
# duration, pollutant_standard, standard, event_type, method_code, method, source, qualifier -- keep the most frequent value and print the
# choice, stopping once date_local is unique; (5) if duplicates remain and their mean values agree within 0.1 ug/m3 they collapse to one row;
# otherwise the run stops with the varying columns printed, never averaging distinct measurements.
# Run: python patch_ais_pm_v021.py && python hh_ais_pm_2023_v02.py --selftest
p = "hh_ais_pm_2023_v02.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "J1b" in s: raise SystemExit("already at v0.2.1; nothing to do")
i0 = s.index("def pm_daily("); i1 = s.index("def fit(")
new = """def pm_daily(P, standard=None, duration=None, site="1002", poc=3, year=2023, tol=0.1):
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
"""
s = s[:i0] + new + s[i1:]
s = s.replace("P = pm_daily(pd.read_csv(a.daily), a.standard, a.duration)", "P = pm_daily(pd.read_csv(a.daily, low_memory=False), a.standard, a.duration)")
s = s.replace("hh_ais_pm_2023_v02.py v0.2 --", "hh_ais_pm_2023_v02.py v0.2.1 (J1b generic duplicate resolution) -- v0.2 --", 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_ais_pm_2023_v02 v0.2.1")
