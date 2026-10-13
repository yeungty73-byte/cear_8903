r"""hh_dump_consolidate.py v0.1.1 -- 2026-10-12 CEAR v1.0.19
Reduce the crawl dump (inventory 2026-10-12: 252 AQS JSON = 1.12 GB / 1.43 M records; 912 GA511 JSON = 49 MB / 164 k records)
to tables the connector can carry (< 25 MB each, the readable ones < 100 KB). Nothing in open_data/ or ga511/ is modified.
v0.1.1 (after TL's run): daily_* files carry no detection_limit column, so the MDL series is built per frame instead of
  D.get(...) returning a float (the AttributeError TL hit); file kinds parsed by an explicit prefix list so sample_box_* and
  h_*_full join the hourly archive rather than falling into `other'; monitors_* and params_* files are inventories, not
  samples -- they go to met/aqs_monitors_region_v1.csv / met/aqs_params_region_v1.csv; sample_X_Y, sample_X_Y_full and
  sample_box_X_Y are the same records three times and collapse in the de-duplication (the row counts are printed before
  and after so the collapse is seen).

AQS   open_data/aqs/{daily,sample,sample_box,h}_{param}_{year}[_full].json and met/aqs_hourly/*.json  (dict: Header, Data)
      -> met/aqs_region/{kind}_{param}.csv.gz        one per kind x parameter, all years, slim columns      (archive layer)
      -> met/aqs_region_coverage_v1.csv              site x poc x kind x param x year: n, mean, p50, p99, first/last date,
                                                      method codes, MDL                                     (readable layer)
      -> met/aqs_region_monthly_v1.csv               site x kind x param x ym: n, mean, p50, p99, share >= MDL (readable layer)
      -> met/aqs_monitors_region_v1.csv, met/aqs_params_region_v1.csv   the monitor and parameter inventories
GA511 ga511/event_*.json (lists of event dicts; .json.gz read only when the .json is absent)
      -> met/ga511_events_v1.csv, met/ga511_events_daily_v1.csv, met/ga511_poll_log_v1.csv
CENSUS open_data/census/*.json that fail JSON parsing: first 300 bytes printed.
BIG   met/aqs_sample_region_v2.csv: full-column scan -> met/aqs_sample_region_v2_span_v1.csv
Usage: python hh_dump_consolidate.py [aqs|ga511|census|big|all]      default all
"""
import os, sys, json, gzip, glob, re, datetime as dt
import numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.abspath(__file__))
MET = os.path.join(ROOT, "met"); os.makedirs(os.path.join(MET, "aqs_region"), exist_ok=True)
AQS_COLS = ["state_code", "county_code", "site_number", "poc", "parameter_code", "parameter", "sample_duration",
            "date_local", "time_local", "date_gmt", "time_gmt", "sample_measurement", "units_of_measure",
            "method_code", "method", "detection_limit", "qualifier", "arithmetic_mean", "first_max_value",
            "observation_count", "validity_indicator", "latitude", "longitude"]
KIND_RE = re.compile(r"^(daily|sample_box|sample|hourly|h)_(\d{5})_(\d{4})(_full)?\.json")
KIND_MAP = {"daily": "daily", "sample": "hourly", "sample_box": "hourly", "hourly": "hourly", "h": "hourly"}

def load_json(p):
    with (gzip.open(p, "rt", encoding="utf-8") if p.endswith(".gz") else open(p, encoding="utf-8")) as f:
        return json.load(f)

def q(s, k): return s.quantile(k) if len(s) else np.nan

def col(D, name):
    return D[name] if name in D.columns else pd.Series(np.nan, index=D.index, dtype="float64")

def aqs():
    files = sorted(glob.glob(os.path.join(ROOT, "open_data", "aqs", "*.json"))) + sorted(glob.glob(os.path.join(MET, "aqs_hourly", "*.json")))
    parts, inv_mon, inv_par, raw_n = {}, [], [], {}
    for p in files:
        name = os.path.basename(p)
        try:
            o = load_json(p)
        except (json.JSONDecodeError, OSError) as e:
            print(f"  skip {name}: {type(e).__name__}"); continue
        data = o.get("Data", []) if isinstance(o, dict) else o
        if not data:
            continue
        d = pd.DataFrame(data); d["src"] = name
        if name.startswith("monitors"):
            inv_mon.append(d); continue
        if name.startswith("params"):
            inv_par.append(d); continue
        m = KIND_RE.match(name)
        if not m:
            print(f"  unrecognised name {name} ({len(d)} rows) -- left out"); continue
        kind, param = KIND_MAP[m.group(1)], m.group(2)
        d = d[[c for c in AQS_COLS if c in d.columns] + ["src"]]
        parts.setdefault((kind, param), []).append(d); raw_n[(kind, param)] = raw_n.get((kind, param), 0) + len(d)
        print(f"  {name:36s} {len(d):7d} rows -> {kind}_{param}")
    if inv_mon:
        Mn = pd.concat(inv_mon, ignore_index=True).drop_duplicates(subset=[c for c in ("state_code", "county_code", "site_number", "parameter_code", "poc") if c in pd.concat(inv_mon).columns])
        Mn.to_csv(os.path.join(MET, "aqs_monitors_region_v1.csv"), index=False); print(f"monitor inventory: {len(Mn)} monitors -> met/aqs_monitors_region_v1.csv")
    if inv_par:
        pd.concat(inv_par, ignore_index=True).drop_duplicates().to_csv(os.path.join(MET, "aqs_params_region_v1.csv"), index=False)
    cov, mon = [], []
    for (kind, param), lst in parts.items():
        D = pd.concat(lst, ignore_index=True)
        D["site"] = col(D, "county_code").astype(str).str.zfill(3) + "-" + col(D, "site_number").astype(str).str.zfill(4)
        val = "sample_measurement" if "sample_measurement" in D else ("arithmetic_mean" if "arithmetic_mean" in D else None)
        D["value"] = pd.to_numeric(D[val], errors="coerce") if val else np.nan
        D["date"] = pd.to_datetime(col(D, "date_local"), errors="coerce")
        D["year"] = D.date.dt.year; D["ym"] = D.date.dt.strftime("%Y-%m")
        keys = [c for c in ("site", "poc", "parameter_code", "date_local", "time_local", "sample_duration") if c in D]
        n0 = len(D); D = D.drop_duplicates(subset=keys); n1 = len(D)
        mdl = pd.to_numeric(col(D, "detection_limit"), errors="coerce")
        D["ge_mdl"] = (D.value >= mdl).where(mdl.notna())
        out = os.path.join(MET, "aqs_region", f"{kind}_{param}.csv.gz")
        D.drop(columns=["year", "ge_mdl"]).to_csv(out, index=False, compression="gzip")
        pname = D.parameter.dropna().iloc[0] if "parameter" in D and D.parameter.notna().any() else ""
        for (s, poc, y), g in D.groupby(["site", "poc", "year"], dropna=False):
            gm = mdl.loc[g.index]
            cov.append({"kind": kind, "param": param, "parameter": pname, "site": s, "poc": poc, "year": y,
                        "n": len(g), "mean": g.value.mean(), "p50": q(g.value, .5), "p99": q(g.value, .99),
                        "first": g.date.min().date() if g.date.notna().any() else None, "last": g.date.max().date() if g.date.notna().any() else None,
                        "method_codes": ";".join(sorted(set(g.method_code.dropna().astype(str)))) if "method_code" in g else "",
                        "mdl": ";".join(sorted(set(gm.dropna().astype(str)))) if gm.notna().any() else "",
                        "lat": g.latitude.iloc[0] if "latitude" in g else np.nan, "lon": g.longitude.iloc[0] if "longitude" in g else np.nan})
        for (s, ym), g in D.groupby(["site", "ym"]):
            mon.append({"kind": kind, "param": param, "site": s, "ym": ym, "n": len(g), "mean": g.value.mean(), "p50": q(g.value, .5),
                        "p99": q(g.value, .99), "share_ge_mdl": g.ge_mdl.mean() if g.ge_mdl.notna().any() else np.nan})
        print(f"wrote {os.path.relpath(out, ROOT)}  raw {n0} -> {n1} rows after de-dup, {D.site.nunique()} sites, {D.date.min().date()}..{D.date.max().date()}")
    C = pd.DataFrame(cov).sort_values(["kind", "param", "site", "poc", "year"]); C.to_csv(os.path.join(MET, "aqs_region_coverage_v1.csv"), index=False)
    M = pd.DataFrame(mon).sort_values(["kind", "param", "site", "ym"]); M.to_csv(os.path.join(MET, "aqs_region_monthly_v1.csv"), index=False)
    pd.set_option("display.width", 220)
    print("\nAQS coverage: sites x parameters (years with any data)")
    if len(C): print(C.groupby(["kind", "param", "parameter", "site"]).agg(years=("year", lambda s: f"{int(s.min())}-{int(s.max())}"), n=("n", "sum"), pocs=("poc", lambda s: ";".join(sorted(set(s.dropna().astype(str)))))).to_string())
    print(f"wrote met/aqs_region_coverage_v1.csv ({len(C)} rows), met/aqs_region_monthly_v1.csv ({len(M)} rows)")

def ga511():
    files = sorted(glob.glob(os.path.join(ROOT, "ga511", "*.json")))
    have = {os.path.basename(f) for f in files}
    files += [g for g in sorted(glob.glob(os.path.join(ROOT, "ga511", "*.json.gz"))) if os.path.basename(g)[:-3] not in have]
    rows, log, seen = [], [], set()
    for p in files:
        name = os.path.basename(p)
        m = re.search(r"(\d{8}T\d{6}Z)", name); t = m.group(1) if m else ""
        try:
            o = load_json(p)
        except (json.JSONDecodeError, OSError) as e:
            log.append({"file": name, "poll_utc": t, "n": 0, "n_new": 0, "note": type(e).__name__}); continue
        items = o if isinstance(o, list) else (o.get("features") or o.get("data") or o.get("Data") or [])
        if items and isinstance(items[0], dict) and "properties" in items[0]: items = [i["properties"] for i in items]
        new = 0
        for it in items:
            if not isinstance(it, dict): continue
            key = (str(it.get("ID", it.get("Id", it.get("id", "")))), str(it.get("LastUpdated", "")))
            if key in seen: continue
            seen.add(key); new += 1
            r = {k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in it.items()}
            r["poll_utc"] = t; r["src"] = name.split(".")[0].split("_")[0]
            rows.append(r)
        log.append({"file": name, "poll_utc": t, "n": len(items), "n_new": new, "note": ""})
    E = pd.DataFrame(rows); L = pd.DataFrame(log)
    E.to_csv(os.path.join(MET, "ga511_events_v1.csv"), index=False); L.to_csv(os.path.join(MET, "ga511_poll_log_v1.csv"), index=False)
    if len(E):
        tcol = next((c for c in ("Reported", "StartDate", "LastUpdated") if c in E), None)
        E["date"] = pd.to_datetime(E[tcol], errors="coerce", utc=True).dt.tz_convert("America/New_York").dt.date if tcol else None
        typ = next((c for c in ("EventType", "Type", "EventSubType", "Description") if c in E), None)
        road = "RoadwayName" if "RoadwayName" in E else E.columns[0]
        Dy = E.groupby(["date", road] + ([typ] if typ else []), dropna=False).agg(events=("poll_utc", "size"), first_seen=("poll_utc", "min"), last_seen=("poll_utc", "max")).reset_index()
        Dy.to_csv(os.path.join(MET, "ga511_events_daily_v1.csv"), index=False)
        print(f"GA511: {len(files)} polls {L.poll_utc.min()}..{L.poll_utc.max()}, {len(E)} distinct (ID, LastUpdated) rows, {E['ID'].nunique() if 'ID' in E else '?'} distinct IDs")
        print(E[road].value_counts().head(25).to_string())
        if typ: print(E[typ].value_counts().head(15).to_string())
    print("wrote met/ga511_events_v1.csv, met/ga511_events_daily_v1.csv, met/ga511_poll_log_v1.csv")

def census():
    for p in sorted(glob.glob(os.path.join(ROOT, "open_data", "census", "*.json"))):
        raw = open(p, "rb").read(300)
        try: json.loads(open(p, encoding="utf-8").read()); st = "valid"
        except Exception as e: st = f"INVALID ({type(e).__name__})"
        print(f"  {os.path.basename(p):32s} {os.path.getsize(p):8d} B  {st}\n    head: {raw[:300]!r}")

def big():
    p = os.path.join(MET, "aqs_sample_region_v2.csv")
    if not os.path.exists(p): print("no met/aqs_sample_region_v2.csv"); return
    agg = {}
    for ch in pd.read_csv(p, chunksize=200_000, low_memory=False):
        tcol = next((c for c in ("datetime_gmt", "date_local", "date_gmt") if c in ch), ch.columns[0])
        ch["_t"] = pd.to_datetime(ch[tcol], errors="coerce")
        keys = [c for c in ("site", "parameter_code", "param", "parameter") if c in ch][:2]
        for k, g in ch.groupby(keys + [ch._t.dt.year.rename("year")]):
            a = agg.setdefault(k, [0, None, None]); a[0] += len(g)
            a[1] = min(x for x in (a[1], g._t.min()) if x is not None); a[2] = max(x for x in (a[2], g._t.max()) if x is not None)
    T = pd.DataFrame([list(k) + v for k, v in agg.items()], columns=keys + ["year", "n", "first", "last"]).sort_values(keys + ["year"])
    T.to_csv(os.path.join(MET, "aqs_sample_region_v2_span_v1.csv"), index=False)
    print(T.to_string(index=False)); print("wrote met/aqs_sample_region_v2_span_v1.csv")

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, fn in (("aqs", aqs), ("ga511", ga511), ("census", census), ("big", big)):
        if what in (name, "all"):
            print(f"\n== {name}  {dt.datetime.now():%H:%M:%S}"); fn()
