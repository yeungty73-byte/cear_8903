"""patch_v1018a.py -- 2026-10-12 CEAR v1.0.18. Two in-place patches, each asserted before it is applied; prints what it changed.
1. hh_figures_v3.py -> v0.1.1: mdm_path() matches the station id anywhere in the Drakewell file name (the [6:12] slice assumed one naming
   and raised KeyError '510649'); if a station is absent it prints the ids it found and skips Fig 7 instead of stopping `all`.
2. hh_so2_method_audit.py -> v0.1.1: reads AQS sampleData JSON (met/aqs_hourly/h_42401_*_full.json) beside the slim CSVs, so the
   method_code / detection_limit fields arrive without a converter; drops duplicate (site, poc, datetime) rows, which doubled n_h.
"""
import hashlib
def edit(path, pairs, stamp):
    t = open(path, encoding="utf-8").read(); n = 0
    for old, new in pairs:
        assert t.count(old) == 1, (path, t.count(old), old[:60]); t = t.replace(old, new); n += 1
    t = t.replace(stamp[0], stamp[1], 1); open(path, "w", encoding="utf-8").write(t)
    print(path, n, "edits, sha1", hashlib.sha1(t.encode()).hexdigest()[:12])

edit("hh_figures_v3.py", [
 ('import sys, os, glob, numpy as np, pandas as pd', 'import sys, os, re, glob, numpy as np, pandas as pd'),
 ('def mdm_path(src_glob="tada_raw/drakewell/0000*.csv"):\n    import hh_network_mdm as M\n    H = {}\n    for f in sorted(glob.glob(src_glob)):\n        g = M.load(f)\n        if g is not None and len(g): H[os.path.basename(f)[6:12]] = g\n    df = pd.concat({s: H[s] for s in ["510649", "510107"]}, axis=1).dropna(); df = df[(df > 0).all(axis=1)]\n    X = np.column_stack([np.ones(len(df)), df["510107"].values]); y = df["510649"].values',
  'def mdm_path(src_glob="tada_raw/drakewell/*.csv", child="510649", parent="510107"):\n    import hh_network_mdm as M\n    H = {}\n    for f in sorted(glob.glob(src_glob)):\n        m = re.search(r"(51\\d{4})", os.path.basename(f))\n        if not m: continue\n        g = M.load(f)\n        if g is not None and len(g): H[m.group(1)] = pd.concat([H.get(m.group(1), pd.Series(dtype=float)), g]).groupby(level=0).sum()\n    if child not in H or parent not in H:\n        print(f"  fig_mdm_510649_bf: stations found {sorted(H)} in {src_glob}; need {child} and {parent}; figure skipped"); return None\n    df = pd.concat({child: H[child], parent: H[parent]}, axis=1).dropna(); df = df[(df > 0).all(axis=1)]\n    X = np.column_stack([np.ones(len(df)), df[parent].values]); y = df[child].values'),
 ('    p = path if path is not None else mdm_path(); p["date"] = pd.to_datetime(p.date)',
  '    p = path if path is not None else mdm_path()\n    if p is None: return True\n    p["date"] = pd.to_datetime(p.date)'),
], ("hh_figures_v3.py v0.1 --", "hh_figures_v3.py v0.1.1 --"))

edit("hh_so2_method_audit.py", [
 ('import sys, glob, os\nimport numpy as np, pandas as pd',
  'import sys, glob, os, json\nimport numpy as np, pandas as pd'),
 ('def read_any(pattern):\n    fs = sorted(glob.glob(pattern)) + sorted(glob.glob(pattern + ".gz"))\n    if not fs: return pd.DataFrame()\n    return pd.concat([pd.read_csv(f, dtype=str, low_memory=False) for f in fs], ignore_index=True)',
  'def read_any(pattern):\n    fs = sorted(glob.glob(pattern)) + sorted(glob.glob(pattern + ".gz")); js = sorted(glob.glob(pattern.replace(".csv", "_full.json")))\n    parts = [pd.read_csv(f, dtype=str, low_memory=False) for f in fs]\n    for f in js:\n        d = json.load(open(f, encoding="utf-8")); parts.append(pd.DataFrame(d.get("Data", [])).astype(str))\n    if not parts: return pd.DataFrame()\n    print("read", len(fs), "csv,", len(js), "json")\n    return pd.concat(parts, ignore_index=True)'),
 ('    d["ym"] = d.t.dt.tz_convert("America/New_York").dt.strftime("%Y-%m")\n    return d',
  '    d["ym"] = d.t.dt.tz_convert("America/New_York").dt.strftime("%Y-%m")\n    keys = [c for c in ("site", "poc", "t", "method_code") if c in d.columns]\n    n0 = len(d); d = d.drop_duplicates(subset=keys); print("rows", n0, "->", len(d), "after dropping duplicate", keys)\n    return d'),
], ("hh_so2_method_audit.py v0.1 --", "hh_so2_method_audit.py v0.1.1 --"))
