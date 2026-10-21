# patch_so2cp_f10f.py v0.1 -- 2026-10-21 CEAR v1.0.33 (turn 22). Rule F10f applied to the caption of fig:so2cp (monthly p99 of hourly SO2 at 1002 and 0021):
# the sentence is composed from met/scale_decomp_so2_1002_hourly.csv, met/scale_decomp_so2_0021_hourly.csv and met/year_effect_so2_1002_hourly.csv
# (hour-in-day share, year and month shares, the SUPPORTED year effects under the daily model). Brace-matched insertion before the caption's closing
# brace of the figure labelled fig:so2cp; guard on 'Rule F10f:'; --replace rewrites; .bak written; CRLF preserved. Run hh_tex_hygiene.py and recompile (D20).
import re, sys, os, shutil, argparse
import pandas as pd
ap = argparse.ArgumentParser(); ap.add_argument("--tex", default="hh_preliminary_analysis.tex"); ap.add_argument("--met", default="met"); ap.add_argument("--label", default="fig:so2cp"); ap.add_argument("--replace", action="store_true"); a = ap.parse_args()
D1 = pd.read_csv(os.path.join(a.met, "scale_decomp_so2_1002_hourly.csv")).iloc[0]; D0 = pd.read_csv(os.path.join(a.met, "scale_decomp_so2_0021_hourly.csv")).iloc[0]
Y = pd.read_csv(os.path.join(a.met, "year_effect_so2_1002_hourly.csv")); base = int(Y["base"].iloc[0]); sup = Y[Y.grade != "UNRESOLVED"]
eff = "; ".join(f"{r.term[4:]} {r.med:+.2f} [{r.lo:.2f}, {r.hi:.2f}]" for r in sup.itertuples()) or "none supported"
sent = (f" Rule F10f: the hour-in-day share of the hourly variance is {D1['hour_in_day']:.2f} at 1002 and {D0['hour_in_day']:.2f} at 0021, so the monthly $p_{{99}}$ is a within-month "
        f"statistic of the hourly law and is read as such; on daily means the between-year share is {D1['year']:.2f} ({D1['scale']} scale) at 1002 and {D0['year']:.2f} ({D0['scale']} scale) at 0021, "
        f"month-in-year {D1['month_in_year']:.2f} and {D0['month_in_year']:.2f}; the year effects of the daily model with two harmonics against {base} at 1002, graded under tab:programme, "
        f"are SUPPORTED for {eff} (log units; Bayesian bootstrap over two-week blocks) and UNRESOLVED otherwise, which places the regime structure of this figure in the year and month "
        f"terms rather than in the hour; the day-only rule of \\secref{{sec:st}}{{\\S5 Space--Time Dependence}} governs here as in Fig.~\\ref{{fig:westside}}.")
raw = open(a.tex, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
figs = [(m.start(), m.end()) for m in re.finditer(r"\\begin\{figure\*?\}.*?\\end\{figure\*?\}", s, flags=re.S)]
hit = [(b, e) for b, e in figs if f"\\label{{{a.label}}}" in s[b:e]]
if len(hit) != 1: sys.exit(f"label {a.label} matched {len(hit)} figure environments")
b, e = hit[0]; blk = s[b:e]
if "Rule F10f:" in blk:
    if not a.replace: sys.exit("caption already carries the F10f sentence; pass --replace")
    blk, n = re.subn(r" Rule F10f:.*?as in Fig\.~\\ref\{fig:westside\}\.", "", blk, count=1, flags=re.S)
    if n != 1: sys.exit("could not isolate the existing F10f sentence")
m = re.search(r"\\caption(?:\[[^\]]*\])?\{", blk)
if not m: sys.exit("no caption in that figure")
depth, i = 1, m.end()
while depth and i < len(blk):
    depth += {"{": 1, "}": -1}.get(blk[i], 0); i += 1
new = blk[: i - 1] + sent + blk[i - 1 :]
shutil.copy(a.tex, a.tex + ".bak_so2cp"); open(a.tex, "wb").write((s[:b] + new + s[e:]).replace("\n", eol).encode("utf-8"))
print(f"caption of {a.label} extended (+{len(sent)} chars); supported years: {eff}; backup {a.tex}.bak_so2cp")
