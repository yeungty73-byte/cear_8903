#!/usr/bin/env python
r"""hh_figtab_assumptions.py v0.1 (2026-10-17, CEAR v1.0.28) -- one registry of method assumptions behind every figure and table.
Rule R8 (METHOD_NOTES DW s.3): each figure script writes met/fig_<name>_assumptions_v1.csv (check, value, ok); this script stacks them
with the seeded table rows below and writes met/figtab_assumptions_v1.csv. Status: MET | VIOLATED | VERIFY (not yet checked) | OPEN.
A figure or table with a VIOLATED core row may not carry a verdict mark or a Status line until its action is done."""
import glob, os, pandas as pd
SEED = [
 ("tab:acf", "defines L* (first lag rho < 0.1) per site", "source of every block length", "MET", "none"),
 ("tab:sep", "kappa only at lags with own rho >= 0.2 (R5)", "hourly PM2.5, lags 1-6 h", "VERIFY", "recompute with hh_screen_parity v0.2 pm25h row"),
 ("tab:did", "bootstrap block >= L* (48-61 h)", "caption: day-block bootstrap", "VERIFY", "if blocks are 1 d, rerun with 3-day blocks"),
 ("tab:model", "CR1 clusters = days; residual dependence within day only", "CR1 by day", "VERIFY", "compare with Driscoll-Kraay (tab:hac)"),
 ("tab:hac", "Driscoll-Kraay lag L >= L* in the same unit", "L = 3", "VERIFY", "confirm L is in days, not hours"),
 ("tab:pool", "sites share days -> cross-site covariance in the pooled interval", "stacked fit, day clusters (Cameron et al. 2011)", "OPEN", "pooling panel; rerun pooled interval on stacked day clusters"),
 ("tab:covfit", "covariance family compared by AIC on the same data", "Gneiting beta = 1 vs separable", "MET", "none"),
 ("tab:aggaudit", "year means only for month-complete years (R4)", "quarter audit v0.1.3", "MET", "none"),
 ("fig:westside", "R4: month-standardised year means, block interval, daily-anomaly trend", "raw year means with quarter marks", "VIOLATED", "redraw under R4 from met/annual_admissible_pm25d_v1.csv"),
 ("fig:neutralslice", "month-standardised deciles; 3-day blocks", "v0.4", "MET", "none"),
]
def main():
    rows = [dict(object=o, assumption=a, check=c, status=s, action=x) for o, a, c, s, x in SEED]
    for f in sorted(glob.glob("met/fig_*_assumptions_v1.csv")):
        name = "fig:" + os.path.basename(f)[4:-len("_assumptions_v1.csv")].replace("_", "")
        for r in pd.read_csv(f).itertuples():
            st = "MET" if str(r.ok) == "True" else ("VIOLATED" if str(r.ok) == "False" else "VERIFY")
            rows.append(dict(object=name, assumption=r.check, check=str(r.value), status=st, action="" if st == "MET" else "see script docstring"))
    R = pd.DataFrame(rows); R.to_csv("met/figtab_assumptions_v1.csv", index=False)
    print(R.groupby("status").size().to_string()); print(R[R.status != "MET"][["object", "assumption", "status", "action"]].to_string(index=False))
if __name__ == "__main__":
    main()
