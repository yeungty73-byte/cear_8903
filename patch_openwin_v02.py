#!/usr/bin/env python
'''patch_openwin_v02.py (2026-10-19, CEAR v1.0.30): hh_opening_windows v0.1.3 -> v0.2: rule W5, regional control. --control FILE with
--control-date-col and --control-value-col (tolerant names) loads a daily regional PM2.5 record, averages it by calendar day, joins it to the
study series on the date, and fits the model on y_t - r_t; days without a control value are dropped and counted. The raw-series verdict is
not recomputed here (it stays in the earlier CSV as the Descriptive line). Reason: at 1002 the 2022 and 2023 windows returned one slow hump
with tau on the grid edge both times, which the regional background of 2022-2024 can produce by itself (METHOD_NOTES FJ, FK). Idempotent.'''
import sys
F = "hh_opening_windows.py"
OLD_SIG = 'def run(path, dcol, vcol, scol, K, draws, tag, filters=None, tz="America/New_York", exclude=None):'
NEW_SIG = 'def run(path, dcol, vcol, scol, K, draws, tag, filters=None, tz="America/New_York", exclude=None, control=None, cdcol="date", cvcol="value"):'
OLD_EX = '    excl = set()'
NEW_EX = """    ctrl = None
    if control:
        C = pd.read_csv(control, low_memory=False); cn = {norm(c): c for c in C.columns}
        if norm(cdcol) not in cn or norm(cvcol) not in cn: sys.exit("control columns not found %s; available: %s" % ([cdcol, cvcol], list(C.columns)))
        cd = pd.to_datetime(C[cn[norm(cdcol)]], errors="coerce")
        if getattr(cd.dt, "tz", None) is not None: cd = cd.dt.tz_convert(tz).dt.tz_localize(None)
        ctrl = pd.DataFrame({"date": cd.dt.normalize(), "r": pd.to_numeric(C[cn[norm(cvcol)]], errors="coerce")}).dropna().groupby("date", as_index=False).r.mean()
        print("W5 control", control, len(ctrl), "days")
    excl = set()"""
OLD_G = '        g = g.dropna(subset=["value"]).groupby("date", as_index=False).value.mean().sort_values("date")'
NEW_G = """        g = g.dropna(subset=["value"]).groupby("date", as_index=False).value.mean().sort_values("date")
        if ctrl is not None:
            n0 = len(g); g = g.merge(ctrl, on="date", how="inner"); g["value"] = g.value - g.r; print("W5 joined", s, len(g), "of", n0, "days; series is y - r")"""
OLD_AP = 'ap.add_argument("--exclude-dates"); a = ap.parse_args()\n    run(a.daily, a.date_col, a.value_col, a.site_col, a.K, a.draws, a.tag, a.filter, a.tz, a.exclude_dates)'
NEW_AP = 'ap.add_argument("--exclude-dates"); ap.add_argument("--control"); ap.add_argument("--control-date-col", default="date"); ap.add_argument("--control-value-col", default="value"); a = ap.parse_args()\n    run(a.daily, a.date_col, a.value_col, a.site_col, a.K, a.draws, a.tag, a.filter, a.tz, a.exclude_dates, a.control, a.control_date_col, a.control_value_col)'
E = [(OLD_SIG, NEW_SIG), (OLD_EX, NEW_EX), (OLD_G, NEW_G), (OLD_AP, NEW_AP), ("hh_opening_windows.py v0.1.3 (", "hh_opening_windows.py v0.2 (W5 regional control; ")]
def apply(s):
    if "v0.2 (" in s[:300]: return s, ["already applied"]
    log = []
    for o, n in E:
        if o in s: s = s.replace(o, n, 1); log.append("ok " + o[:28])
        else: log.append("SKIP " + o[:28])
    return s, log
def selftest():
    fx = "hh_opening_windows.py v0.1.3 (\n" + "\n".join(o for o, _ in E[:4]); s, log = apply(fx); assert not any(x.startswith("SKIP") for x in log), log
    s2, log2 = apply(s); assert s2 == s and log2 == ["already applied"]
    import numpy as np, pandas as pd
    d = pd.date_range("2022-01-01", "2024-06-30", freq="D"); t = (d - pd.Timestamp("2023-07-26")).days.values
    hump = 2.0 * np.exp(-((d - pd.Timestamp("2023-06-15")).days.values / 120.0) ** 2)
    y = 9 + hump + np.random.default_rng(1).normal(0, 1, len(d)); r = 8 + hump + np.random.default_rng(2).normal(0, 1, len(d))
    diff = pd.DataFrame({"date": d, "value": y}).merge(pd.DataFrame({"date": d, "r": r}), on="date"); diff["value"] = diff.value - diff.r
    assert abs(diff.value.mean() - 1.0) < 0.15 and abs(diff.value[t >= 0].mean() - diff.value[t < 0].mean()) < 0.3, "differencing did not remove the shared hump"
    print("selftest ok: 5 anchors, idempotent; a shared regional hump cancels in y - r (post minus pre within 0.3)")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    s, log = apply(open(F, encoding="utf-8").read()); open(F, "w", encoding="utf-8").write(s); [print(x) for x in log]
