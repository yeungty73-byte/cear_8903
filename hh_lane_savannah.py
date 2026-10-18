#!/usr/bin/env python
r"""hh_lane_savannah.py v0.1 (2026-10-18, CEAR v1.0.29) -- Savannah out of the Lane et al. (2022) extended data (figshare 19193243).
Files (TL, 2026-10-18), kept in open_data/lane2022/:
  lane2022_README_HOLC_all.txt         the data dictionary (commit)
  lane2022_HOLC_pwms_20220304.xlsx     city-by-grade population-weighted means (commit; about 100 kB)
  lane2022_HOLC_all_20220304.csv       every census block of the 202 cities (182 MB: over GitHub's 100 MB limit, so local only and
                                       listed in .gitignore; the Savannah extract below is what the repo holds)
Steps:
  inspect   prints the README head, the CSV header with 3 rows, and every xlsx sheet with its Savannah rows, so the column map is read
            from the data dictionary, not guessed
  extract   streams the 182 MB CSV in 500,000-row chunks and keeps rows whose city field contains 'Savannah' (and state GA when a state
            field exists) -> open_data/lane2022/lane2022_savannah_blocks_v1.csv
  pwm       population-weighted NO2 and PM2.5 by HOLC grade from the Savannah blocks, Lane's intraurban statistic (grade PWM minus the
            PWM of all mapped Savannah blocks), and the Savannah rows of the xlsx printed beside them; check X1 (by eye this
            turn, automated once the xlsx column map is known): block-level PWM equals the published PWM within 1% for every grade,
            else the extract or the column map is wrong and nothing downstream runs
Usage: python hh_lane_savannah.py inspect|extract|pwm [--grade COL --pop COL --no2 COL --pm25 COL --city COL]   |  --selftest"""
import argparse, glob, os, re, sys
import numpy as np, pandas as pd
D = "open_data/lane2022"; CSV = f"{D}/lane2022_HOLC_all_20220304.csv"; XLSX = f"{D}/lane2022_HOLC_pwms_20220304.xlsx"; README = f"{D}/lane2022_README_HOLC_all.txt"
OUT = f"{D}/lane2022_savannah_blocks_v1.csv"
def pick(cols, pats, given=None):
    if given: return given
    low = {c.lower(): c for c in cols}
    for p in pats:
        for lc, c in low.items():
            if re.search(p, lc): return c
    return None
def inspect():
    if os.path.exists(README): print("".join(open(README, encoding="utf-8", errors="replace").readlines()[:80]))
    if os.path.exists(CSV): print(pd.read_csv(CSV, nrows=3).to_string())
    if os.path.exists(XLSX):
        X = pd.read_excel(XLSX, sheet_name=None)
        for name, s in X.items():
            print(f"--- sheet {name}: {s.shape}; columns {list(s.columns)[:20]}")
            hit = s[s.astype(str).apply(lambda r: r.str.contains("Savannah", case=False)).any(axis=1)]; print(hit.head(12).to_string() if len(hit) else s.head(3).to_string())
def extract(city=None, path=CSV, out=OUT, chunk=500000):
    head = pd.read_csv(path, nrows=5); cc = pick(head.columns, [r"^city$", r"city", r"name"], city); sc = pick(head.columns, [r"^state$", r"state"])
    if not cc: sys.exit(f"no city column in {list(head.columns)}; pass --city")
    keep, n = [], 0
    for part in pd.read_csv(path, chunksize=chunk, low_memory=False, dtype=str):
        n += len(part); m = part[cc].astype(str).str.contains("Savannah", case=False, na=False)
        if sc: m &= part[sc].astype(str).str.upper().str.contains("GA|GEORGIA", na=False)
        if m.any(): keep.append(part[m])
    S = pd.concat(keep) if keep else pd.DataFrame(columns=head.columns); os.makedirs(os.path.dirname(out), exist_ok=True); S.to_csv(out, index=False)
    print(f"scanned {n} rows; Savannah rows {len(S)} -> {out} (city column '{cc}', state column '{sc}')"); return S
def pwm(a, blocks=OUT):
    S = pd.read_csv(blocks); cols = S.columns
    g = pick(cols, [r"holc.*grade", r"^grade$", r"grade", r"holc"], a.grade); p = pick(cols, [r"^pop", r"total.*pop", r"pop"], a.pop)
    n2 = pick(cols, [r"no2"], a.no2); pm = pick(cols, [r"pm2", r"pm25"], a.pm25)
    if not all((g, p, n2)): sys.exit(f"column map incomplete (grade {g}, pop {p}, no2 {n2}); columns {list(cols)}")
    S[p] = pd.to_numeric(S[p], errors="coerce"); rows = []
    mapped = S[S[g].astype(str).str.upper().isin(["A", "B", "C", "D"])]
    for pol in [x for x in (n2, pm) if x]:
        S[pol] = pd.to_numeric(S[pol], errors="coerce"); mp = mapped.assign(v=pd.to_numeric(mapped[pol], errors="coerce")).dropna(subset=["v", p])
        over = np.average(mp.v, weights=mp[p]) if mp[p].sum() > 0 else np.nan
        for gr, x in mp.groupby(mp[g].astype(str).str.upper()):
            v = np.average(x.v, weights=x[p]) if x[p].sum() > 0 else np.nan
            rows.append(dict(pollutant=pol, grade=gr, blocks=len(x), population=float(x[p].sum()), pwm=v, intraurban=v - over))
    T = pd.DataFrame(rows); os.makedirs("met", exist_ok=True); T.to_csv("met/lane2022_savannah_pwm_v1.csv", index=False); print(T.round(3).to_string(index=False))
    if os.path.exists(XLSX):
        for name, x in pd.read_excel(XLSX, sheet_name=None).items():
            hit = x[x.astype(str).apply(lambda r: r.str.contains("Savannah", case=False)).any(axis=1)]
            if len(hit): print(f"X1 published PWM, sheet {name}:"); print(hit.to_string())
    return T
def selftest():
    import tempfile
    d = tempfile.mkdtemp(); path = os.path.join(d, "all.csv"); out = os.path.join(d, "sav.csv")
    rng = np.random.default_rng(1); n = 3000
    df = pd.DataFrame(dict(city=rng.choice(["Savannah", "Atlanta", "Macon"], n), state="GA", holc_grade=rng.choice(list("ABCD"), n), pop=rng.integers(0, 200, n)))
    df["no2"] = df.holc_grade.map({"A": 8.0, "B": 9.0, "C": 10.0, "D": 12.0}) + rng.normal(0, 0.5, n); df["pm25"] = 9 + rng.normal(0, 0.2, n)
    df.to_csv(path, index=False); S = extract(path=path, out=out, chunk=700); assert (S.city == "Savannah").all() and len(S) == (df.city == "Savannah").sum()
    T = pwm(argparse.Namespace(grade=None, pop=None, no2=None, pm25=None), blocks=out); t = T[T.pollutant == "no2"].set_index("grade")
    assert t.loc["D", "intraurban"] > 0 > t.loc["A", "intraurban"] and abs(t.loc["D", "pwm"] - 12) < 0.2, t
    print("selftest ok: chunked extract keeps only Savannah rows (%d); PWM by grade and Lane's intraurban statistic reproduce the planted gradient (D %+.2f, A %+.2f)"
          % (len(S), t.loc["D", "intraurban"], t.loc["A", "intraurban"]))
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["inspect", "extract", "pwm"])
    for k in ("grade", "pop", "no2", "pm25", "city"): ap.add_argument("--" + k)
    a = ap.parse_args()
    if a.cmd == "inspect": inspect()
    elif a.cmd == "extract": extract(a.city)
    else: pwm(a)
