# patch_fig10_f10.py v0.2 -- 2026-10-21 CEAR v1.0.33 (turn 19): --from-tag reads met/scale_decomp_<tag>.csv and met/year_effect_<tag>.csv and composes the
# F10 sentence itself (share, latest-year effect with grade), so no number is retyped by hand. -- v0.1 (turn 18): read-only listing of figure environments
# with ordinal, label, caption head and the annual/yearly flag; --apply extends one labelled caption with a .bak; CRLF preserved. Run hh_tex_hygiene.py and recompile after (D20).
# The turn-18 listing found the annual-aggregation figure at label fig:westside (line 1958), not at ordinal 10 (fig:so2cp, monthly p99): the ordinal was a nickname.
import re, sys, argparse, shutil, os
import pandas as pd
ap = argparse.ArgumentParser(); ap.add_argument("--tex", default="hh_preliminary_analysis.tex"); ap.add_argument("--apply", action="store_true")
ap.add_argument("--label"); ap.add_argument("--share"); ap.add_argument("--effect"); ap.add_argument("--from-tag", dest="from_tag"); ap.add_argument("--met", default="met"); a = ap.parse_args()
raw = open(a.tex, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
figs = [(m.start(), m.end()) for m in re.finditer(r"\\begin\{figure\*?\}.*?\\end\{figure\*?\}", s, flags=re.S)]
if not a.apply:
    for i, (b, e) in enumerate(figs, 1):
        blk = s[b:e]; lab = re.search(r"\\label\{([^}]*)\}", blk); cap = re.search(r"\\caption(?:\[[^\]]*\])?\{(.{0,160})", blk, flags=re.S)
        flag = " <-- F10 candidate" if re.search(r"annual|yearly|per year|by year|year-by-year", blk, flags=re.I) else ""
        print(f"fig {i:2d} line {s.count(chr(10), 0, b) + 1:5d} label {lab.group(1) if lab else '(none)'!s:28s} {cap.group(1).replace(chr(10), ' ') if cap else ''}{flag}")
    sys.exit(0)
if a.from_tag:
    D = pd.read_csv(os.path.join(a.met, f"scale_decomp_{a.from_tag}.csv")).iloc[0]; a.share = f"{D['year']:.2f} ({D['scale']} scale)"
    yp = os.path.join(a.met, f"year_effect_{a.from_tag}.csv")
    if os.path.exists(yp):
        Y = pd.read_csv(yp); r = Y.iloc[-1]; a.effect = f"{r['term'][4:]} against the base year: {r['med']:.2f} [{r['lo']:.2f}, {r['hi']:.2f}], {r['grade'].replace('_', chr(92) + '_')}"
    else: a.effect = "single year in the series, no cross-year effect estimable"
if not (a.label and a.share and a.effect): sys.exit("--apply needs --label and either --from-tag or --share with --effect")
hit = [(b, e) for b, e in figs if f"\\label{{{a.label}}}" in s[b:e]]
if len(hit) != 1: sys.exit(f"label {a.label} matched {len(hit)} figure environments")
b, e = hit[0]; blk = s[b:e]
if "Rule F10:" in blk: sys.exit("that caption already carries the F10 sentence; nothing to do")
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
