"""hh_so2_method_audit.py v0.1.1 -- 2026-10-12 CEAR v1.0.18. Did the SO2 analysers change in autumn 2025?  Instrument-event audit for the
`north-north-east source ceased 2025-10' reading (tab:attrib row 3): monitor 0021's raw mean fell from about 1.1 ppb (2024-01..2025-08)
to about 0.1 ppb from the lay-berth month on (met/so2_episode_0021_v1.csv), the same season in which 1002's hours >= 10 ppb end.  Two
analysers stepping down together is what a county-wide service campaign (re-zero, re-span, analyser swap) produces; an emission stop
at one stack is not.  The AQS sample record carries the fields that decide it: method_code / method, detection_limit, uncertainty,
qualifier, poc, and date_of_last_change.  This script tabulates them by site x month and flags the months where any of them changes.
Inputs : met/aqs_hourly/h_42401_*.csv[.gz] (sites 1002 and 0021).  The slim files written by hh_aqs_pull.py may carry only
         site, datetime_gmt, value, qualifier; then the script says which fields are absent and prints the AQS sampleData request
         (param=42401, bdate/edate by year, state=13, county=051) that returns them -- email and key from the environment
         (AQS_EMAIL, AQS_KEY), never from this file.
Outputs: met/so2_method_audit_v1.csv  (site, ym, n_h, method_code, method, detection_limit, poc, min, p05, p50, p99, share_ge10,
         n_qualified, top_qualifier, changed_fields)  and a printed block of the change months.
Reading rule: a change in method_code, detection_limit or poc at 1002 or 0021 within 2025-08..2025-11 makes `instrument event' a live
explanation of the 2025-10 stop and the attribution row is re-worded; no change in any field across that span leaves the stop with the
emission side, and the NEI bearing table (hh_so2_point_sources.py) names the candidate.
Selftest: --selftest builds a synthetic record with a method change in 2025-10 at one site and recovers it.
"""
import sys, glob, os, json
import numpy as np, pandas as pd
FIELDS = ["method_code", "method", "detection_limit", "uncertainty", "qualifier", "poc", "date_of_last_change"]

def read_any(pattern):
    fs = sorted(glob.glob(pattern)) + sorted(glob.glob(pattern + ".gz")); js = sorted(glob.glob(pattern.replace(".csv", "_full.json")))
    parts = [pd.read_csv(f, dtype=str, low_memory=False) for f in fs]
    for f in js:
        d = json.load(open(f, encoding="utf-8")); parts.append(pd.DataFrame(d.get("Data", [])).astype(str))
    if not parts: return pd.DataFrame()
    print("read", len(fs), "csv,", len(js), "json")
    return pd.concat(parts, ignore_index=True)

def normalise(d):
    d = d.copy(); d.columns = [c.strip().lower() for c in d.columns]
    if "site" not in d.columns and "site_number" in d.columns: d["site"] = d.site_number.str.zfill(4)
    if "datetime_gmt" not in d.columns and {"date_gmt", "time_gmt"} <= set(d.columns): d["datetime_gmt"] = d.date_gmt + "T" + d.time_gmt
    if "value" not in d.columns and "sample_measurement" in d.columns: d["value"] = d.sample_measurement
    d["t"] = pd.to_datetime(d.datetime_gmt, utc=True, errors="coerce"); d["v"] = pd.to_numeric(d.value, errors="coerce")
    d["ym"] = d.t.dt.tz_convert("America/New_York").dt.strftime("%Y-%m")
    keys = [c for c in ("site", "poc", "t", "method_code") if c in d.columns]
    n0 = len(d); d = d.drop_duplicates(subset=keys); print("rows", n0, "->", len(d), "after dropping duplicate", keys)
    return d

def audit(d):
    present = [f for f in FIELDS if f in d.columns]; absent = [f for f in FIELDS if f not in d.columns]
    rows = []
    for (s, ym), g in d.groupby(["site", "ym"]):
        r = dict(site=s, ym=ym, n_h=int(g.v.notna().sum()))
        for f in ("method_code", "method", "detection_limit", "poc"):
            r[f] = "|".join(sorted(g[f].dropna().astype(str).unique())) if f in g.columns else ""
        v = g.v.dropna()
        r.update(min=round(v.min(), 2) if len(v) else np.nan, p05=round(v.quantile(.05), 2) if len(v) else np.nan,
                 p50=round(v.median(), 2) if len(v) else np.nan, p99=round(v.quantile(.99), 2) if len(v) else np.nan,
                 share_ge10=round((v >= 10).mean(), 4) if len(v) else np.nan)
        if "qualifier" in g.columns:
            q = g.qualifier.dropna().astype(str).str.strip(); q = q[q != ""]
            r.update(n_qualified=int(len(q)), top_qualifier=q.value_counts().index[0] if len(q) else "")
        else:
            r.update(n_qualified=np.nan, top_qualifier="")
        rows.append(r)
    out = pd.DataFrame(rows).sort_values(["site", "ym"]).reset_index(drop=True)
    out["changed_fields"] = ""
    for s, g in out.groupby("site"):
        prev = None
        for i in g.index:
            ch = [f for f in ("method_code", "method", "detection_limit", "poc") if prev is not None and out.at[i, f] != out.at[prev, f] and (out.at[i, f] or out.at[prev, f])]
            out.at[i, "changed_fields"] = "+".join(ch); prev = i
    return out, present, absent

def main():
    d = read_any("met/aqs_hourly/h_42401_*.csv")
    if d.empty: print("no met/aqs_hourly/h_42401_* files"); return 1
    d = normalise(d); d = d[d.site.isin(["1002", "0021"])]
    out, present, absent = audit(d); os.makedirs("met", exist_ok=True); out.to_csv("met/so2_method_audit_v1.csv", index=False)
    print("fields present:", present or "none", "| absent:", absent or "none")
    if absent:
        print("re-pull with the fields: for Y in 2024 2025 2026: https://aqs.epa.gov/data/api/sampleData/byCounty?email=$AQS_EMAIL&key=$AQS_KEY"
              "&param=42401&bdate=Y0101&edate=Y1231&state=13&county=051  -> save as met/aqs_hourly/h_42401_Y_full.csv")
    ch = out[out.changed_fields != ""]
    print("== months with a change in method_code / method / detection_limit / poc"); print(ch.to_string(index=False) if len(ch) else "none")
    print("== 2025-07..2025-12 by site"); print(out[out.ym.between("2025-07", "2025-12")].to_string(index=False))
    return 0

def selftest():
    rng = np.random.default_rng(8905); rows = []
    for s in ("1002", "0021"):
        for t in pd.date_range("2025-06-01", "2025-12-31 23:00", freq="h", tz="UTC"):
            mc = "560" if (s == "1002" and t >= pd.Timestamp("2025-10-01 04:00", tz="UTC")) else "060"
            rows.append(dict(site=s, datetime_gmt=t.strftime("%Y-%m-%dT%H:%M"), value=max(0, rng.normal(1.0, 0.8)), method_code=mc, detection_limit="2", poc="1", qualifier=""))
    out, present, absent = audit(normalise(pd.DataFrame(rows)))
    ch = out[out.changed_fields != ""]
    assert list(ch.site) == ["1002"] and list(ch.ym) == ["2025-10"] and ch.changed_fields.iloc[0] == "method_code", ch
    print("selftest ok: method change recovered at 1002 in 2025-10; absent fields", absent)

if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit(0)
    sys.exit(main())
