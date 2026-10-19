#!/usr/bin/env python
'''patch_openwin_v012.py (2026-10-18, CEAR v1.0.30): hh_opening_windows v0.1.1 -> v0.1.2. (a) Time-zone-aware timestamps (KSAV hour is UTC) are
converted to --tz (default America/New_York) and reduced to the calendar day before windows are cut; tz-naive dates pass unchanged. (b) W4:
--exclude-dates FILE drops the dates listed in FILE (one column date, e.g. HMS smoke days) before the fit, and the fit is repeated without the
exclusion so both verdicts are written (verdict, verdict_all_days, W4_agree). Idempotent.'''
import sys
F = "hh_opening_windows.py"
OLD1 = 'D["date"] = pd.to_datetime(D.date); print("rows", len(D))'
NEW1 = """dt = pd.to_datetime(D.date, errors="coerce")
    if getattr(dt.dt, "tz", None) is not None: dt = dt.dt.tz_convert(tz).dt.tz_localize(None)
    D["date"] = dt.dt.normalize(); D = D.dropna(subset=["date"]); print("rows", len(D))
    excl = set()
    if exclude:
        excl = set(pd.to_datetime(pd.read_csv(exclude)["date"]).dt.normalize()); print("W4 exclusion dates", len(excl))"""
OLD2 = "def run(path, dcol, vcol, scol, K, draws, tag, filters=None):"
OLD2 = OLD2; NEW2 = 'def run(path, dcol, vcol, scol, K, draws, tag, filters=None, tz="America/New_York", exclude=None):'
OLD3 = """        for e, name in EVENTS:
            r = fit_event(g, pd.Timestamp(e), K, draws); r.update(site=s, name=name); rows.append(r); print(s, e, r.get("verdict"), {k: r[k] for k in ("n", "Pr_c_pos", "Pr_b_neg", "tau_mode") if k in r})"""
NEW3 = """        for e, name in EVENTS:
            r = fit_event(g[~g.date.isin(excl)] if excl else g, pd.Timestamp(e), K, draws); r.update(site=s, name=name)
            if excl: r["verdict_all_days"] = fit_event(g, pd.Timestamp(e), K, draws).get("verdict"); r["W4_agree"] = r["verdict_all_days"] == r.get("verdict")
            rows.append(r); print(s, e, r.get("verdict"), {k: r[k] for k in ("n", "Pr_c_pos", "Pr_b_neg", "tau_mode", "tau_share", "verdict_all_days") if k in r})"""
OLD4 = 'ap.add_argument("--filter", action="append"); a = ap.parse_args()\n    run(a.daily, a.date_col, a.value_col, a.site_col, a.K, a.draws, a.tag, a.filter)'
NEW4 = 'ap.add_argument("--filter", action="append"); ap.add_argument("--tz", default="America/New_York"); ap.add_argument("--exclude-dates"); a = ap.parse_args()\n    run(a.daily, a.date_col, a.value_col, a.site_col, a.K, a.draws, a.tag, a.filter, a.tz, a.exclude_dates)'
E = [(OLD1, NEW1), (OLD2, NEW2), (OLD3, NEW3), (OLD4, NEW4), ("hh_opening_windows.py v0.1.1 (", "hh_opening_windows.py v0.1.2 (tz to calendar day, W4 --exclude-dates; ")]
def apply(s):
    if "v0.1.2" in s[:300]: return s, ["already applied"]
    log = []
    for o, n in E:
        if o in s: s = s.replace(o, n, 1); log.append("ok " + o[:28])
        else: log.append("SKIP " + o[:28])
    return s, log
def selftest():
    fx = "hh_opening_windows.py v0.1.1 (\n" + "\n".join(o for o, _ in E[:4]); s, log = apply(fx); assert not any(x.startswith("SKIP") for x in log), log
    s2, log2 = apply(s); assert s2 == s and log2 == ["already applied"]; print("selftest ok: 5 anchors replaced, idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    s, log = apply(open(F, encoding="utf-8").read()); open(F, "w", encoding="utf-8").write(s); [print(x) for x in log]
