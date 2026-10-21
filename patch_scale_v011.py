# patch_scale_v011.py -- 2026-10-21 CEAR v1.0.33 (turn 19). hh_scale_var_decomp v0.1 -> v0.1.1: the loader accepts both AQS daily layouts in met/aqs_daily
# (site_number/parameter_code/sample_duration/arithmetic_mean in aqs_westside_daily_1999_2026_v1.csv; site/param/duration/mean in d_1999_2026_*.csv),
# compares filter values with leading zeros stripped ("1002" == "0001002" is still false by design; "0021" == "21" is true), prints row counts per
# filter, and stops with a clear message when no rows survive. Cause: scale_decomp_so2_1002_stdout.txt, KeyError 'parameter_code' (turn 18 TL run).
# Run: python patch_scale_v011.py && python hh_scale_var_decomp.py --selftest
p = "hh_scale_var_decomp.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "ALIAS = {" in s: raise SystemExit("already at v0.1.1; nothing to do")
i = s.index("def load(a):"); j = s.index("def selftest():")
new = """ALIAS = {"site_number": ["site_number", "site"], "parameter_code": ["parameter_code", "param", "parameter"], "sample_duration": ["sample_duration", "duration"],
         "arithmetic_mean": ["arithmetic_mean", "mean", "value"], "date_local": ["date_local", "date"]}  # v0.1.1: both AQS daily layouts in met/aqs_daily
def col(df, name):
    for c in ALIAS.get(name, [name]):
        if c in df.columns: return c
    raise SystemExit(f"column {name!r} (aliases {ALIAS.get(name, [name])}) not in {list(df.columns)[:14]}")
def load(a):
    df = pd.read_csv(a.csv, low_memory=False)
    for f in a.filter or []:
        k, v = f.split("=", 1); c = col(df, k); df = df[df[c].astype(str).str.strip().str.lstrip("0") == v.strip().lstrip("0")]
        print(f"filter {k}={v} via column {c!r}: {len(df)} rows")
    if a.poc_rule == "min" and "poc" in df and len(df): df = df[df.poc == df.poc.min()]
    d = pd.to_datetime(df[col(df, a.date)], errors="coerce"); v = pd.to_numeric(df[col(df, a.value)], errors="coerce")
    s = pd.DataFrame(dict(v=v.values), index=d).dropna()
    if not len(s): raise SystemExit("no rows after filters")
    return s[~s.index.duplicated(keep="first")] if a.dupes == "first" else s.groupby(level=0).mean()
"""
s = s[:i] + new + s[j:]
s = s.replace('hh_scale_var_decomp.py v0.1 --', 'hh_scale_var_decomp.py v0.1.1 (column aliases for both AQS daily layouts; row counts per filter) -- v0.1 --', 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_scale_var_decomp v0.1.1")
