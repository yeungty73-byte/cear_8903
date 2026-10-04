#!/usr/bin/env python3
"""hh_owed.py v1.3 -- weighted TEMPO decay sensitivity (C10/S10).

This overwrite is intentionally narrow: the Student-t DLM, wild cluster bootstrap and sea-breeze
runs have already completed and their CSV outputs are preserved. This file resolves the only
unfinished local diagnostic: the weighted decay fit. It uses size_down, the actual downwind
scan count in hh_tempo_field_v2.csv.

Usage:
  python hh_owed.py --only decay
  python hh_owed.py

Outputs: hh_decay_weighted_v1.csv
"""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

ROOT = Path(__file__).resolve().parent
INFILE = ROOT / "hh_tempo_field_v2.csv"
OUTFILE = ROOT / "hh_decay_weighted_v1.csv"


def decay(d, A, L):
    return A * np.exp(-d / L)


def fit_one(g, label, weights):
    d = g["d_km"].to_numpy(float)
    y = g["delta"].to_numpy(float)
    p, cov = curve_fit(
        decay, d, y, p0=(0.8, 20.0), bounds=([-5.0, 0.5], [5.0, 200.0]),
        sigma=1.0 / weights, absolute_sigma=False, maxfev=20000,
    )
    se = np.sqrt(np.diag(cov))
    r = y - decay(d, *p)
    ybar = np.average(y, weights=weights ** 2)
    ss_res = np.sum((weights * r) ** 2)
    ss_tot = np.sum((weights * (y - ybar)) ** 2)
    near = d <= 6
    far = (d >= 15) & (d <= 25)
    near_mean = np.average(y[near], weights=weights[near] ** 2)
    far_mean = np.average(y[far], weights=weights[far] ** 2)
    return dict(
        fit=label, cells=len(g), scans_median=float(np.median(g["size_down"])),
        A=p[0], A_se=se[0], L_km=p[1], L_se=se[1],
        at_bound=bool(p[1] >= 199.0), R2=1 - ss_res / ss_tot,
        near_le6=near_mean, far_15_25=far_mean, NF=near_mean - far_mean,
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="decay")
    args = ap.parse_args()
    requested = {x.strip() for x in args.only.split(",") if x.strip()}
    if requested != {"decay"}:
        raise SystemExit(
            "v1.3 is the decay-only continuation. The completed t-DLM, wild-bootstrap, and "
            "sea-breeze results are already in hh_tdlm_v1.csv, hh_wild_boot_v1.csv, and hh_seabreeze_v1.csv."
        )
    if not INFILE.exists():
        raise SystemExit(f"missing {INFILE.name} in {ROOT}")
    F = pd.read_csv(INFILE)
    required = {"source", "win", "d_km", "delta", "size_down"}
    missing = required - set(F.columns)
    if missing:
        raise SystemExit(f"missing required columns: {sorted(missing)}; found: {list(F.columns)}")
    rows = []
    for win in ("ctrl25", "pre26", "post26", "all"):
        g = F[(F["source"] == "P") & F["win"].eq(win) & F["d_km"].between(1, 25) & F["delta"].notna() & (F["size_down"] > 0)].copy()
        if len(g) < 20:
            print(f"{win}: skipped ({len(g)} usable cells)")
            continue
        rows.append(dict(win=win, **fit_one(g, "unweighted", np.ones(len(g)))))
        rows.append(dict(win=win, **fit_one(g, "weighted_sqrt_size_down", np.sqrt(g["size_down"].to_numpy(float)))))
    out = pd.DataFrame(rows)
    out.to_csv(OUTFILE, index=False)
    print("(e) TEMPO decay fit around P: unweighted vs weighted by sqrt(size_down)")
    print(out.round(3).to_string(index=False))
    print(f"wrote {OUTFILE.name}")


if __name__ == "__main__":
    main()
