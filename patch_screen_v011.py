"""patch_screen_v011.py -- hh_metric_screen.py v0.1 -> v0.1.1: drop the tz before to_period (silences the four PeriodArray warnings; numbers unchanged)."""
F = "hh_metric_screen.py"; t = open(F, encoding="utf-8").read()
old = """    tot = s.var(ddof=0); rows = []
    for name, rule in levels:
        g = s.groupby(s.index.to_period(rule) if rule != "Y" else s.index.year)"""
new = """    tot = s.var(ddof=0); rows = []
    ix = s.index.tz_localize(None) if getattr(s.index, "tz", None) is not None else s.index
    for name, rule in levels:
        g = s.groupby(ix.to_period(rule) if rule != "Y" else ix.year)"""
assert t.count(old) == 1, "anchor not found (already v0.1.1?)"
t = t.replace(old, new).replace("hh_metric_screen.py v0.1 --", "hh_metric_screen.py v0.1.1 --", 1)
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_metric_screen.py -> v0.1.1")
