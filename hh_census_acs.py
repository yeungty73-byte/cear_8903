"""hh_census_acs.py v0.3 -- CEAR CS 8903, 2026-10-10 (chat v1.0.13)
Census Data API hoarder: ACS 5-year block-group table for Chatham County, GA (state 13, county 051),
the EJ layer behind met/hh_pop_weighted_delta_v1.csv. Variables (ACS 2023 5-yr unless --year):
  B01003_001E total pop · B03002_003E NH white · B03002_004E NH Black · B03002_012E Hispanic ·
  B19013_001E median HH income · C17002_001E/002E/003E poverty universe, <0.50, 0.50-0.99 ·
  B25003_001E/003E housing units / renter-occupied · B08301_001E/010E workers / public transit ·
  B01001_003E..006E + 027E..030E under-18 (M/F) · B01001_020E..025E + 044E..049E 65+ (M/F)
Output: met/acs_bg_chatham_v1.csv (one row per block group, GEOID = state+county+tract+bg) and the
raw JSON under open_data/census/ with sha256 manifest.
v0.3: TL's v0.2 run returned the API's "Missing Key" HTML (HTTP 200) three times -- CENSUS_KEY was not set in
that cmd window, so the query went out keyless. The key is now REQUIRED: --key on the command line or env
CENSUS_KEY; the script refuses to send a keyless request, and recognises the Missing Key / Invalid Key
interstitials by title instead of reporting them as unknown non-tables.
Geography spellings tried in order: A `in=state:13 county:051` (block groups), B `... tract:*`, C tract level.
Usage: python hh_census_acs.py --key <CENSUS_KEY> [--year 2023] [--dry-run]     (or set CENSUS_KEY first)
       python hh_census_acs.py --selftest
"""
import argparse, hashlib, json, os, re, urllib.error, urllib.parse, urllib.request
import pandas as pd
VARS = {"B01003_001E":"pop","B03002_003E":"nh_white","B03002_004E":"nh_black","B03002_012E":"hispanic","B19013_001E":"med_hh_income",
        "C17002_001E":"pov_universe","C17002_002E":"pov_lt050","C17002_003E":"pov_050_099","B25003_001E":"hu_occupied","B25003_003E":"hu_renter",
        "B08301_001E":"workers","B08301_010E":"workers_transit"}
U18 = [f"B01001_{i:03d}E" for i in list(range(3,7))+list(range(27,31))]; O65 = [f"B01001_{i:03d}E" for i in list(range(20,26))+list(range(44,50))]
GEOS = [("A", "block group:*", "state:13 county:051"), ("B", "block group:*", "state:13 county:051 tract:*"), ("C", "tract:*", "state:13 county:051")]
def url(year, for_, in_, key):
    p = {"get": ",".join(["NAME"] + list(VARS) + U18 + O65), "for": for_, "in": in_, "key": key}
    return f"https://api.census.gov/data/{year}/acs/acs5?" + urllib.parse.urlencode(p)
def fetch(u):
    try:
        with urllib.request.urlopen(u, timeout=120) as r: return r.status, r.read()
    except urllib.error.HTTPError as e: return e.code, e.read()
def diagnose(status, raw):
    t = re.search(rb"<title>(.*?)</title>", raw, re.I | re.S)
    if t: return f"HTTP {status}: API interstitial '{t.group(1).decode('utf-8','replace').strip()}' (key not sent or not valid)"
    if not raw.strip(): return f"HTTP {status}: empty body (geography not resolvable)"
    return f"HTTP {status}: {len(raw)} bytes, head {raw[:200].decode('utf-8','replace')!r}"
def reduce(js):
    df = pd.DataFrame(js[1:], columns=js[0])
    num = list(VARS) + U18 + O65
    df[num] = df[num].apply(pd.to_numeric, errors="coerce")
    df.loc[df["B19013_001E"] < 0, "B19013_001E"] = pd.NA  # ACS sentinel -666666666
    geoid = df["state"] + df["county"] + df["tract"] + (df["block group"] if "block group" in df else "")
    out = pd.DataFrame({"GEOID": geoid, "name": df["NAME"], "level": "block group" if "block group" in df else "tract"})
    for k, v in VARS.items(): out[v] = df[k]
    out["pop_u18"] = df[U18].sum(1); out["pop_65p"] = df[O65].sum(1)
    out["share_nh_black"] = out["nh_black"] / out["pop"]; out["share_hispanic"] = out["hispanic"] / out["pop"]
    out["share_poverty"] = (out["pov_lt050"] + out["pov_050_099"]) / out["pov_universe"]
    out["share_renter"] = out["hu_renter"] / out["hu_occupied"]; out["share_u18"] = out["pop_u18"] / out["pop"]; out["share_65p"] = out["pop_65p"] / out["pop"]
    return out
def selftest():
    hdr = ["NAME"] + list(VARS) + U18 + O65 + ["state","county","tract","block group"]
    row = ["Block Group 1; Census Tract 1; Chatham County; Georgia"] + ["1000","100","800","50","-666666666","900","100","200","400","300","500","40"] + ["10"]*8 + ["5"]*12 + ["13","051","000100","1"]
    r = reduce([hdr, row]); assert r["GEOID"].iloc[0] == "130510001001" and pd.isna(r["med_hh_income"].iloc[0]) and abs(r["share_poverty"].iloc[0] - 1/3) < 1e-9 and r["pop_u18"].iloc[0] == 80
    r2 = reduce([hdr[:-1], row[:-1]]); assert r2["GEOID"].iloc[0] == "13051000100" and r2["level"].iloc[0] == "tract"
    assert "Missing Key" in diagnose(200, b"<html><head><title>Missing Key</title></head></html>") and "empty" in diagnose(204, b""); print("selftest ok")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--key", default=os.environ.get("CENSUS_KEY")); ap.add_argument("--year", type=int, default=2023)
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest: selftest(); raise SystemExit
    if not a.key: raise SystemExit("no Census key: pass --key <CENSUS_KEY> or `set CENSUS_KEY=...` in THIS cmd window; a keyless request only returns the Missing Key page")
    os.makedirs("open_data/census", exist_ok=True)
    for tag, for_, in_ in GEOS:
        u = url(a.year, for_, in_, a.key)
        if a.dry_run: print("DRY", tag, re.sub(r"key=[^&]*", "key=<key>", u)); continue
        status, raw = fetch(u); path = f"open_data/census/acs5_{a.year}_chatham_{tag}.json"; open(path, "wb").write(raw)
        with open("open_data/census/manifest.jsonl", "a") as f: f.write(json.dumps(dict(time=pd.Timestamp.now("UTC").isoformat(), url=re.sub(r"key=[^&]*", "key=<key>", u), status=status, path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())) + "\n")
        if status == 200 and raw.lstrip().startswith(b"["):
            out = reduce(json.loads(raw)); out.to_csv("met/acs_bg_chatham_v1.csv", index=False)
            print(f"geography {tag}: {len(out)} {out['level'].iloc[0]}s; county pop {int(out['pop'].sum())}; share NH Black {out['nh_black'].sum()/out['pop'].sum():.3f}; -> met/acs_bg_chatham_v1.csv"); break
        print(f"geography {tag}: {diagnose(status, raw)}")
        if b"<title>" in raw: raise SystemExit("stopping: the key problem will repeat for every geography")
    else:
        if not a.dry_run: raise SystemExit("no geography spelling returned a table; raw bodies saved under open_data/census/")
