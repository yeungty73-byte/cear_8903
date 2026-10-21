# patch_fig10_f10.py v0.1 -- 2026-10-21 CEAR v1.0.33 (turn 18). Rule F10 (METHOD_NOTES GO) applied to hh_preliminary_analysis.tex without guessing the label.
# Mode 1 (default, read-only): list every figure environment with its ordinal, label and the first 160 chars of its caption; flag captions whose
#   text contains 'annual', 'yearly', 'per year' or 'by year' -- the fig 10 candidate(s). Nothing is written.
# Mode 2 (--apply --label fig:xxx --share S --effect "..."): append to that figure's caption one sentence carrying the between-year variance share
#   and the year-effect interval from met\scale_decomp_<tag>.csv and met\year_effect_<tag>.csv (printed by hh_scale_var_decomp.py), plus the
#   back-link to sec:st; writes a .bak first; CRLF preserved. Run hh_tex_hygiene.py and recompile afterwards (D20).
import re, sys, argparse, shutil
ap = argparse.ArgumentParser(); ap.add_argument("--tex", default="hh_preliminary_analysis.tex"); ap.add_argument("--apply", action="store_true")
ap.add_argument("--label"); ap.add_argument("--share"); ap.add_argument("--effect"); a = ap.parse_args()
raw = open(a.tex, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
figs = [(m.start(), m.end()) for m in re.finditer(r"\\begin\{figure\*?\}.*?\\end\{figure\*?\}", s, flags=re.S)]
if not a.apply:
    for i, (b, e) in enumerate(figs, 1):
        blk = s[b:e]; lab = re.search(r"\\label\{([^}]*)\}", blk); cap = re.search(r"\\caption(?:\[[^\]]*\])?\{(.{0,160})", blk, flags=re.S)
        flag = " <-- F10 candidate" if re.search(r"annual|yearly|per year|by year|year-by-year", blk, flags=re.I) else ""
        print(f"fig {i:2d} line {s.count(chr(10), 0, b) + 1:5d} label {lab.group(1) if lab else '(none)'!s:28s} {cap.group(1).replace(chr(10), ' ') if cap else ''}{flag}")
    sys.exit(0)
if not (a.label and a.share and a.effect): sys.exit("--apply needs --label, --share and --effect")
hit = [(b, e) for b, e in figs if f"\\label{{{a.label}}}" in s[b:e]]
if len(hit) != 1: sys.exit(f"label {a.label} matched {len(hit)} figure environments")
b, e = hit[0]; blk = s[b:e]
m = re.search(r"\\caption(?:\[[^\]]*\])?\{", blk)
if not m: sys.exit("no caption in that figure")
depth, i = 1, m.end()
while depth and i < len(blk):
    depth += {"{": 1, "}": -1}.get(blk[i], 0); i += 1
add = (f" Rule F10: the annual points are descriptive locations of a seasonal mixture; the between-year share of the variance on the working scale is "
       f"{a.share}, and the only inferential cross-year statement is the year effect of the daily model with two harmonics, day-of-week and holiday "
       f"({a.effect}; Bayesian bootstrap over two-week blocks), which stands beside the raw difference of annual means; the day-only aggregation rule "
       f"of \\secref{{sec:st}}{{\\S5 Space--Time Dependence}} therefore governs this figure too.")
new = blk[: i - 1] + add + blk[i - 1 :]
shutil.copy(a.tex, a.tex + ".bak"); open(a.tex, "wb").write((s[:b] + new + s[e:]).replace("\n", eol).encode("utf-8"))
print(f"caption of {a.label} extended (+{len(add)} chars); backup at {a.tex}.bak")
