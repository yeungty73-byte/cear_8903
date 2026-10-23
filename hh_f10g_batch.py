# hh_f10g_batch.py v0.2 -- 2026-10-22 CEAR v1.0.34 (turn 3). v0.1 ran one value (heavy) per station. v0.2 runs three series per station -- heavy (per-weekday rate),
# total (per-weekday rate) and heavy_share (rate, undivided under W2b) -- and writes one summary row per station with the three year-effect grades and a concordance column:
#   F10j  heavy SUPPORTED_x and total SUPPORTED_x with the same sign, share UNRESOLVED       -> "volume"      (the fleet moved with the road)
#         heavy SUPPORTED_x, total UNRESOLVED or opposite, share SUPPORTED_x same sign       -> "class-mix"   (the heavy bin moved on its own: classification or routing, not volume)
#         heavy NO_VARIATION                                                                 -> "no-variation"
#         anything else                                                                      -> "mixed" / "unresolved"
# A SUPPORTED_NEG on heavy is therefore not a model fault by itself; the triple says which of volume, class-mix or degeneracy produced it (D14: no cause is inferred from the sign alone).
# Usage: python hh_f10g_batch.py --csv met\drakewell_weekly_v1.csv --out met --summary met\f10g_heavy_all_stations_v2.csv
#        python hh_f10g_batch.py --fixture
import sys, os, re, argparse, subprocess, pandas as pd
VALUES = ("heavy", "total", "heavy_share")
def stations(csv): return sorted(pd.read_csv(csv, usecols=["station"])["station"].astype(str).unique())
def parse(txt):
    m = re.search(r"shares on (\w+) scale \(week grain\): year ([\d.]+), month-in-year ([\d.]+), week-in-month ([\d.]+)", txt)
    n = re.search(r"\] n (\d+),", txt); sk = re.search(r"skew identity ([-\d.]+)", txt)
    ye = re.findall(r"^(year\d{4})\s+(\d{4})\s+[-\d.]+\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([\d.]+)\s+(\w+)", txt, flags=re.M)
    grade = "NO_VARIATION" if "NO_VARIATION" in txt else (ye[0][6] if ye else ("not identified" if "not identified" in txt else ""))
    return dict(n=int(n.group(1)) if n else None, skew=float(sk.group(1)) if sk else None, scale=m.group(1) if m else None, s_year=float(m.group(2)) if m else None, s_month=float(m.group(3)) if m else None, s_week=float(m.group(4)) if m else None,
                effect="; ".join(f"{t} vs {b}: {med} [{lo}, {hi}] Pr {p} {g}" for t, b, lo, med, hi, p, g in ye), grade=grade)
def concord(gh, gt, gs):
    sgn = lambda g: 1 if g == "SUPPORTED_POS" else -1 if g == "SUPPORTED_NEG" else 0
    if gh == "NO_VARIATION": return "no-variation"
    if sgn(gh) == 0: return "unresolved" if gh == "UNRESOLVED" else "not identified"
    if sgn(gt) == sgn(gh) and sgn(gs) == 0: return "volume"
    if sgn(gs) == sgn(gh) and sgn(gt) != sgn(gh): return "class-mix"
    if sgn(gt) == sgn(gh) and sgn(gs) == sgn(gh): return "volume+class-mix"
    return "mixed"
def run(a):
    rows = []
    for s in stations(a.csv):
        row = dict(station=s)
        for v in VALUES:
            tag = f"{v}_{s}_week"; log = f"scale_decomp_{tag}_stdout.txt"
            with open(log, "w", encoding="utf-8") as fh:
                rc = subprocess.call([sys.executable, a.tool, "--csv", a.csv, "--grain", "week", "--filter", f"station={s}", "--value", v, "--tag", tag, "--out", a.out], stdout=fh, stderr=subprocess.STDOUT)
            d = parse(open(log, encoding="utf-8").read()); row[f"rc_{v}"] = rc
            for k, x in d.items(): row[f"{k}_{v}"] = x
        row["concordance"] = concord(row["grade_heavy"], row["grade_total"], row["grade_heavy_share"]); rows.append(row)
        print(f"{s}: n {row['n_weeks'] if 'n_weeks' in row else row['n_heavy']}; heavy {row['grade_heavy']} | total {row['grade_total']} | share {row['grade_heavy_share']} -> {row['concordance']}; heavy shares year {row['s_year_heavy']}, week {row['s_week_heavy']}")
    T = pd.DataFrame(rows); T.to_csv(a.summary, index=False)
    print("concordance counts:", T.concordance.value_counts().to_dict(), "->", a.summary)
def fixture():
    import tempfile; d = tempfile.mkdtemp(); csv = os.path.join(d, "w.csv"); tool = os.path.join(d, "stub.py")
    pd.DataFrame(dict(station=[11, 11, 22, 33], iso_week=["2024-01-01", "2024-01-08", "2024-01-01", "2024-01-01"], weekdays_n=[5, 5, 5, 5], heavy=[1, 2, 3, 0], total=[9, 9, 9, 9], heavy_share=[.1, .2, .3, 0])).to_csv(csv, index=False)
    open(tool, "w").write("import sys\na=sys.argv; s=[x for x in a if x.startswith('station=')][0]; v=a[a.index('--value')+1]\n"
        "if s=='station=33' and v=='heavy': print('[t] F10h NO_VARIATION: 7 rows'); sys.exit(0)\n"
        "print('[heavy] n 7, skew identity -1.50'); print('[t] F10g variance shares on identity scale (week grain): year 0.010, month-in-year 0.300, week-in-month 0.690')\n"
        "print('    term  base    ols       lo    med      hi  pr_pos      grade')\n"
        "g={'11':{'heavy':'SUPPORTED_NEG','total':'SUPPORTED_NEG','heavy_share':'UNRESOLVED'},'22':{'heavy':'SUPPORTED_NEG','total':'UNRESOLVED','heavy_share':'SUPPORTED_NEG'},'33':{'total':'UNRESOLVED','heavy_share':'UNRESOLVED'}}[s.split('=')[1]][v]\n"
        "print('year2025  2024 -30.6 -45.3 -30.6 -18.0   0.0 '+g)\n")
    a = argparse.Namespace(csv=csv, tool=tool, out=d, summary=os.path.join(d, "sum.csv")); cwd = os.getcwd(); os.chdir(d); run(a); os.chdir(cwd)
    T = pd.read_csv(a.summary).set_index("station"); assert T.loc[11, "concordance"] == "volume" and T.loc[22, "concordance"] == "class-mix" and T.loc[33, "concordance"] == "no-variation", T.concordance
    print("fixture passed: three series per station, F10j concordance volume / class-mix / no-variation")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--csv", default=os.path.join("met", "drakewell_weekly_v1.csv")); ap.add_argument("--tool", default="hh_scale_var_decomp.py"); ap.add_argument("--out", default="met")
    ap.add_argument("--summary", default=os.path.join("met", "f10g_heavy_all_stations_v2.csv")); ap.add_argument("--fixture", action="store_true"); a = ap.parse_args()
    fixture() if a.fixture else run(a)
