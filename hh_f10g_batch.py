# hh_f10g_batch.py v0.1 -- 2026-10-22 CEAR v1.0.34 (turn 2). Runs hh_scale_var_decomp.py --grain week once per station of a weekly count file and
# collects the F10g share lines and the year-effect grades into one table. Replaces the cmd-for loop of turn 1, which failed on Windows (no uniq; sort has no /unique).
# Usage: python hh_f10g_batch.py --csv met\drakewell_weekly_v1.csv --out met --summary met\f10g_heavy_all_stations_v1.csv
#        python hh_f10g_batch.py --fixture
import sys, os, re, argparse, subprocess, pandas as pd
def stations(csv): return sorted(pd.read_csv(csv, usecols=["station"])["station"].astype(str).unique())
def run(a):
    rows = []
    for s in stations(a.csv):
        tag = f"heavy_{s}_week"; log = f"scale_decomp_{tag}_stdout.txt"
        with open(log, "w", encoding="utf-8") as fh:
            rc = subprocess.call([sys.executable, a.tool, "--csv", a.csv, "--grain", "week", "--filter", f"station={s}", "--tag", tag, "--out", a.out], stdout=fh, stderr=subprocess.STDOUT)
        txt = open(log, encoding="utf-8").read(); m = re.search(r"shares on (\w+) scale \(week grain\): year ([\d.]+), month-in-year ([\d.]+), week-in-month ([\d.]+)", txt)
        n = re.search(r"\] n (\d+),", txt); sk = re.search(r"skew identity ([-\d.]+)", txt); ye = re.findall(r"^(year\d{4})\s+(\d{4})\s+[-\d.]+\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([\d.]+)\s+(\w+)", txt, flags=re.M)
        row = dict(station=s, rc=rc, n_weeks=int(n.group(1)) if n else None, skew=float(sk.group(1)) if sk else None, scale=m.group(1) if m else None, s_year=float(m.group(2)) if m else None, s_month=float(m.group(3)) if m else None, s_week=float(m.group(4)) if m else None,
                   year_effects="; ".join(f"{t} vs {b}: {med} [{lo}, {hi}] Pr {p} {g}" for t, b, lo, med, hi, p, g in ye) or ("not identified" if "not identified" in txt else ""))
        rows.append(row); print(f"{s}: rc {rc}; n {row['n_weeks']}; shares year {row['s_year']}, month {row['s_month']}, week {row['s_week']}; {row['year_effects']}")
    T = pd.DataFrame(rows); T.to_csv(a.summary, index=False)
    ok = T[T.s_year.notna()]
    if len(ok): print(f"{len(ok)} of {len(T)} stations decomposed; between-year share: median {ok.s_year.median():.3f}, max {ok.s_year.max():.3f}; week-in-month share: median {ok.s_week.median():.3f}, min {ok.s_week.min():.3f} -> {a.summary}")
def fixture():
    import tempfile; d = tempfile.mkdtemp(); csv = os.path.join(d, "w.csv"); tool = os.path.join(d, "stub.py")
    pd.DataFrame(dict(station=[11, 11, 22], iso_week=["2024-01-01", "2024-01-08", "2024-01-01"], weekdays_n=[5, 5, 5], heavy=[1, 2, 3], total=[9, 9, 9])).to_csv(csv, index=False)
    open(tool, "w").write("import sys\ns=[x for x in sys.argv if x.startswith('station=')][0]\nprint('[heavy] n 7, skew identity -1.50')\nprint('[t] F10g variance shares on identity scale (week grain): year 0.010, month-in-year 0.300, week-in-month 0.690')\nprint('    term  base    ols       lo    med      hi  pr_pos      grade')\nprint('year2025  2024 45.147 -247.522 48.849 338.312   0.624 UNRESOLVED')\n")
    a = argparse.Namespace(csv=csv, tool=tool, out=d, summary=os.path.join(d, "sum.csv")); cwd = os.getcwd(); os.chdir(d); run(a); os.chdir(cwd)
    T = pd.read_csv(a.summary); assert list(T.station.astype(str)) == ["11", "22"] and (T.s_week == 0.69).all() and "UNRESOLVED" in T.year_effects.iloc[0], T
    print("fixture passed: 2 stations enumerated from the file, shares and grades parsed into the summary")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--csv", default=os.path.join("met", "drakewell_weekly_v1.csv")); ap.add_argument("--tool", default="hh_scale_var_decomp.py"); ap.add_argument("--out", default="met")
    ap.add_argument("--summary", default=os.path.join("met", "f10g_heavy_all_stations_v1.csv")); ap.add_argument("--fixture", action="store_true"); a = ap.parse_args()
    fixture() if a.fixture else run(a)
