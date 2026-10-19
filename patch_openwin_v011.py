#!/usr/bin/env python
"""patch_openwin_v011.py (2026-10-18, CEAR v1.0.30): hh_opening_windows v0.1 -> v0.1.1 after TL's run failed on column names.
Column names are matched after dropping case, spaces and punctuation ('Date Local' == date_local == DateLocal); a --filter COL=VALUE option
(repeatable) restricts rows before the daily mean, so AQS PM2.5 can be held to one sample duration; when a column is absent the script prints
the available columns and stops instead of raising. Idempotent."""
import sys
F = "hh_opening_windows.py"
OLD_IMPORT = "import argparse, os, sys, numpy as np, pandas as pd"
NEW_IMPORT = "import argparse, os, re, sys, numpy as np, pandas as pd"
OLD_SIG = "def run(path, dcol, vcol, scol, K, draws, tag):"
NEW_SIG = "def run(path, dcol, vcol, scol, K, draws, tag, filters=None):"
OLD_LOAD = '    D = pd.read_csv(path, low_memory=False); D = D.rename(columns={dcol: "date", vcol: "value"}); D["date"] = pd.to_datetime(D.date)'
NEW_LOAD = """    D = pd.read_csv(path, low_memory=False); norm = lambda c: re.sub(r"[^a-z0-9]", "", str(c).lower()); cols = {norm(c): c for c in D.columns}
    for f in (filters or []):
        k, v = f.split("=", 1); c = cols.get(norm(k))
        if c is None: print("filter column not found:", k, "-> no filter applied"); continue
        D = D[D[c].astype(str) == v]; print("filter", k, "=", v, "->", len(D), "rows")
    miss = [c for c in (dcol, vcol, scol) if c and norm(c) not in cols]
    if miss: sys.exit("columns not found %s; available: %s" % (miss, list(D.columns)))
    D = D.rename(columns={cols[norm(dcol)]: "date", cols[norm(vcol)]: "value"}); scol = cols[norm(scol)] if scol else None; D["date"] = pd.to_datetime(D.date); print("rows", len(D))"""
OLD_ARGS = '    ap.add_argument("--K", type=int, default=4); ap.add_argument("--draws", type=int, default=2000); ap.add_argument("--tag", default="series"); a = ap.parse_args()\n    run(a.daily, a.date_col, a.value_col, a.site_col, a.K, a.draws, a.tag)'
NEW_ARGS = '    ap.add_argument("--K", type=int, default=4); ap.add_argument("--draws", type=int, default=2000); ap.add_argument("--tag", default="series"); ap.add_argument("--filter", action="append"); a = ap.parse_args()\n    run(a.daily, a.date_col, a.value_col, a.site_col, a.K, a.draws, a.tag, a.filter)'
E = [(OLD_IMPORT, NEW_IMPORT), (OLD_SIG, NEW_SIG), (OLD_LOAD, NEW_LOAD), (OLD_ARGS, NEW_ARGS), ("hh_opening_windows.py v0.1 (2026-10-18", "hh_opening_windows.py v0.1.1 (tolerant column names, --filter; 2026-10-18")]
def apply(s):
    if "v0.1.1" in s[:300]: return s, ["already applied"]
    log = []
    for o, n in E:
        if o in s: s = s.replace(o, n, 1); log.append("ok " + o[:30])
        else: log.append("SKIP " + o[:30])
    return s, log
def selftest():
    fx = "hh_opening_windows.py v0.1 (2026-10-18\n" + "\n".join(o for o, _ in E[:4]); s, log = apply(fx); assert not any(x.startswith("SKIP") for x in log), log
    s2, log2 = apply(s); assert s2 == s and log2 == ["already applied"]; print("selftest ok: 5 anchors replaced, idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    s, log = apply(open(F, encoding="utf-8").read()); open(F, "w", encoding="utf-8").write(s); [print(x) for x in log]
