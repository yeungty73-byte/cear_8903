#!/usr/bin/env python
r"""hh_weekend_classes.py v0.1 (2026-10-17, CEAR v1.0.28) -- which vehicle class carries the weekly cycle.
Premise: fig:weekend accepts a weekday-weekend NO2 contrast at every receptor, but light-duty volume also falls on weekends.
Model (receptor s, day d, adjusted excess r_{s,d} from hh_weekend_contrast.py, month and log-wind already partialled):
    r_{s,d} = a_s + beta_H z(H_d) + beta_L z(L_d) + e_{s,d},    H = FHWA 8-13 (combination trucks), L = FHWA 1-3 (cars, pickups),
    daily sums over the counted stations, z = standardised.  Identification comes from the two classes' different weekly
    shapes (Saturday freight falls further than Saturday car volume).  Whole-week bootstrap (weeks resampled, B draws).
Assumption gate: A1 collinearity VIF := 1/(1 - corr(H, L)^2) <= 10, else the classes are not separable and no verdict is drawn.
Rule (house Bayesian rule, tab:programme): freight-specific at s :<=> Pr(beta_H > 0 | y) >= 0.95 AND gate A1 passes;
    car-specific :<=> Pr(beta_L > 0 | y) >= 0.95 AND Pr(beta_H > 0 | y) < 0.95; otherwise unresolved.
    Pr(. > 0 | y) is the bootstrap proportion (Bayesian-bootstrap reading).
Usage: python hh_weekend_classes.py --daily met/weekend_daily_no2_v1.csv --drakewell DIR [--stations 510107,510129,510649] [--B 2000]
       python hh_weekend_classes.py --selftest
Output: met/weekend_classes_<tag>_v1.csv"""
import argparse, glob, os, sys
import numpy as np, pandas as pd
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
REC = ("woodville", "hudson", "ogeecheeton")
def classes(folder, stations):
    rows = []
    for f in sorted(glob.glob(os.path.join(folder, "0000*.csv"))):
        st = os.path.basename(f)[6:12]
        if stations and st not in stations: continue
        d = pd.read_csv(f)
        if "Statistic" not in d.columns or "F8" not in d.columns: continue
        d = d[d.Statistic.astype(str).str.match(r"\d{4}-\d{2}-\d{2}")].copy(); d["d"] = pd.to_datetime(d.Statistic)
        num = lambda cols: d[cols].apply(pd.to_numeric, errors="coerce").sum(axis=1)
        d["H"] = num([f"F{i}" for i in range(8, 14)]); d["L"] = num([f"F{i}" for i in range(1, 4)])
        rows.append(d.groupby("d")[["H", "L"]].sum())
    if not rows: sys.exit(f"no Drakewell daily files under {folder!r}")
    return pd.concat(rows).groupby(level=0).sum()
def fit(D, col, B, rng):
    m = D[col].notna() & D.H.notna() & D.L.notna(); X = D.loc[m, ["H", "L"]]; X = (X - X.mean()) / X.std()
    A = np.c_[np.ones(m.sum()), X.values]; y = D.loc[m, col].values; b = np.linalg.lstsq(A, y, rcond=None)[0]
    wk = D.loc[m].index.to_period("W-SUN"); weeks = wk.unique(); idx = {w: np.where(wk == w)[0] for w in weeks}; bs = []
    for _ in range(B):
        ii = np.concatenate([idx[w] for w in rng.choice(weeks, len(weeks))]); bs.append(np.linalg.lstsq(A[ii], y[ii], rcond=None)[0][1:])
    bs = np.array(bs); r = float(np.corrcoef(X.H, X.L)[0, 1])
    return dict(days=int(m.sum()), corr_HL=r, VIF=1 / (1 - r * r), beta_H=b[1], H_lo=np.percentile(bs[:, 0], 2.5), H_hi=np.percentile(bs[:, 0], 97.5),
                Pr_H=float((bs[:, 0] > 0).mean()), beta_L=b[2], L_lo=np.percentile(bs[:, 1], 2.5), L_hi=np.percentile(bs[:, 1], 97.5), Pr_L=float((bs[:, 1] > 0).mean()))
def verdict(r):
    if r["VIF"] > 10: return "NOT-SEPARABLE (A1)"
    if r["Pr_H"] >= 0.95: return "FREIGHT-SPECIFIC"
    if r["Pr_L"] >= 0.95: return "CAR-SPECIFIC"
    return "UNRESOLVED"
def run(D, B=2000, seed=8903):
    rng = np.random.default_rng(seed); out = []
    for s in REC:
        col = f"r_{s}" if f"r_{s}" in D else f"e_{s}"
        if col not in D: continue
        r = fit(D, col, B, rng); r["receptor"] = s; r["series"] = col; r["verdict"] = verdict(r); out.append(r)
    return pd.DataFrame(out)
def selftest():
    rng = np.random.default_rng(4); d = pd.date_range("2024-03-01", "2026-08-31"); dow = d.dayofweek.values
    H = np.select([dow < 5, dow == 5], [3000, 900], 450) * rng.lognormal(0, 0.08, len(d))
    L = np.select([dow < 5, dow == 5], [20000, 17500], 15000) * rng.lognormal(0, 0.08, len(d))
    zH, zL = (H - H.mean()) / H.std(), (L - L.mean()) / L.std()
    D = pd.DataFrame({"H": H, "L": L, "r_woodville": 0.30 * zH + rng.normal(0, 0.4, len(d)), "r_hudson": 0.30 * zL + rng.normal(0, 0.4, len(d)),
                      "r_ogeecheeton": rng.normal(0, 0.4, len(d))}, index=d)
    R = run(D, B=300).set_index("receptor")
    assert R.loc["woodville", "verdict"] == "FREIGHT-SPECIFIC", R
    assert R.loc["hudson", "verdict"] in ("CAR-SPECIFIC", "UNRESOLVED") and R.loc["ogeecheeton", "verdict"] == "UNRESOLVED", R
    print(f"selftest ok: planted truck response at wv -> FREIGHT-SPECIFIC (Pr_H {R.loc['woodville','Pr_H']:.3f}, VIF {R.loc['woodville','VIF']:.1f}); "
          f"planted car response at hh -> {R.loc['hudson','verdict']} (Pr_H {R.loc['hudson','Pr_H']:.2f}); null og -> UNRESOLVED")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--daily"); ap.add_argument("--drakewell"); ap.add_argument("--stations", default="510107,510129,510649")
    ap.add_argument("--B", type=int, default=2000); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest or not a.daily: selftest(); sys.exit()
    D = pd.read_csv(a.daily, index_col=0, parse_dates=True); C = classes(a.drakewell, set(a.stations.split(","))); D = D.join(C, how="left")
    R = run(D, a.B); tag = os.path.basename(a.daily).replace("weekend_daily_", "").replace("_v1.csv", "")
    os.makedirs("met", exist_ok=True); R.to_csv(f"met/weekend_classes_{tag}_v1.csv", index=False); pd.set_option("display.width", 220); print(R.round(4).to_string(index=False))
