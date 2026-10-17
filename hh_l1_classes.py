#!/usr/bin/env python
r"""hh_l1_classes.py v0.1 (2026-10-17, CEAR v1.0.29) -- rule R11 for the L1 joint model: one-class fits beside the joint fit.
Why: the heavy (FHWA 8-13) and light (FHWA 1-3) series correlate at 0.77-0.81, and opposite-signed joint coefficients can be a
suppression artefact; a class effect counts only if its sign holds when the other class is removed.
Mechanism: hh_l1_joint.run() is called three times with the same data, priors, chains and seed; for a one-class fit the other class's
standardised column is set to zero after design(), so its coefficient is identified by the prior alone and is not reported.
Rule (fixed before the run): CLASS-ROBUST(H) :<=> joint and H-only fits both pass the checks AND Pr(beta_H > 0 | y) >= 0.95 in both;
  SUPPRESSION-SUSPECT :<=> the sign of the posterior median of beta_H differs between joint and H-only.
Usage: python hh_l1_classes.py --daily met/weekend_daily_no2_v1.csv --drakewell DIR --weights met/hh_linesource_weight_hourly_v2.csv
                               --iters 6000 --chains 4 --tag no2      |  --selftest (mechanism test on a stub)
Needs hh_l1_joint.py patched to v0.1.1 (patch_l1_v011.py). Writes met/l1_classes_<tag>_v1.csv and prints the class verdict."""
import argparse, importlib, os, re, sys
import numpy as np, pandas as pd
def build(j, a):
    D = pd.read_csv(a.daily, index_col=0, parse_dates=True); xy = j.coords(a.geom); C = j.load_classes(a.drakewell, set(a.stations.split(",")))
    Hc, Lc = {}, {}
    if a.weights and os.path.exists(a.weights):
        W = pd.read_csv(a.weights); tc = next(c for c in W.columns if re.search(r"time|hour|date", c, re.I))
        W["d"] = pd.to_datetime(W[tc], utc=True).dt.tz_convert("America/New_York").dt.tz_localize(None).dt.normalize()
        wc = "w_total" if "w_total" in W else next(c for c in W.columns if c.startswith("w")); W["station"] = W.station.astype(str)
        Wd = W.groupby(["receptor", "station", "d"])[wc].mean().reset_index()
        for s in j.REC:
            ws = Wd[Wd.receptor.astype(str).str.lower().isin([s, j.CODE[s]])]; M = ws.merge(C.reset_index(), left_on=["station", "d"], right_on=["st", "d"])
            M["Hw"] = M[wc] * M.H; M["Lw"] = M[wc] * M.L; g = M.groupby("d")[["Hw", "Lw"]].sum(); D[f"Ht_{s}"] = g.Hw; D[f"Lt_{s}"] = g.Lw; Hc[s], Lc[s] = f"Ht_{s}", f"Lt_{s}"
            print(f"{s}: {int(D[Hc[s]].notna().sum())} days with a dilution-weighted volume", flush=True)
    else:
        g = C.groupby(level=0)[["H", "L"]].sum(); D["H"] = g.H; D["L"] = g.L; Hc = {s: "H" for s in j.REC}; Lc = {s: "L" for s in j.REC}; print("WARNING: unweighted (wbar = 1)")
    return D, xy, Hc, Lc
def fits(j, D, xy, Hc, Lc, iters, chains, tag):
    orig = j.design; out = []
    for mode, zero in (("joint", None), ("H-only", "L"), ("L-only", "H")):
        def des(*args, _z=zero):
            R, y, X, s = orig(*args)
            if _z: X = X.copy(); X[_z] = 0.0
            return R, y, X, s
        j.design = des
        try: S, th, B = j.run(D, xy, Hc, Lc, iters, chains, tag=f"{tag}_{mode}")
        finally: j.design = orig
        S["mode"] = mode
        if zero: S[f"beta_{zero}_med"] = np.nan; S[f"Pr_beta{zero}_pos"] = np.nan
        out.append(S)
    T = pd.DataFrame(out); M = T.set_index("mode"); J, Ho = M.loc["joint"], M.loc["H-only"]
    robust = bool(J.checks_pass and Ho.checks_pass and J.Pr_betaH_pos >= 0.95 and Ho.Pr_betaH_pos >= 0.95)
    supp = bool(np.sign(J.beta_H_med) != np.sign(Ho.beta_H_med))
    T["class_verdict"] = "CLASS-ROBUST(H)" if robust else ("SUPPRESSION-SUSPECT" if supp else "UNRESOLVED")
    return T
def selftest():
    import types
    j = types.SimpleNamespace(REC=("a",), CODE={"a": "a"})
    rng = np.random.default_rng(1); n = 300; H = rng.normal(size=n); L = 0.8 * H + 0.6 * rng.normal(size=n); y = 1.0 * H - 0.7 * L + rng.normal(0, .5, n)
    def design(*_):
        X = pd.DataFrame({"c": 1.0, "H": H, "L": L}); return None, y, X, 1.0
    def run(D, xy, Hc, Lc, iters, chains, tag):
        _, yy, X, _ = j.design(); b = np.linalg.lstsq(X.values, yy, rcond=None)[0]
        return dict(tag=tag, beta_H_med=b[1], Pr_betaH_pos=float(b[1] > 0), beta_L_med=b[2], Pr_betaL_pos=float(b[2] > 0), checks_pass=True), None, None
    j.design, j.run = design, run
    T = fits(j, None, None, None, None, 0, 0, "st"); M = T.set_index("mode")
    assert M.loc["joint", "beta_H_med"] > 0.8 and np.isnan(M.loc["L-only", "Pr_betaH_pos"]) and np.isnan(M.loc["H-only", "Pr_betaL_pos"]), T
    assert M.loc["H-only", "beta_H_med"] > 0 and abs(M.loc["H-only", "beta_H_med"] - 1.0) > 0.3 and j.design is design, T
    print("selftest ok: three fits; zeroed class not reported; omitted-class bias visible (joint %.2f vs H-only %.2f); design restored; verdict %s"
          % (M.loc["joint", "beta_H_med"], M.loc["H-only", "beta_H_med"], T.class_verdict.iloc[0]))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--daily"); ap.add_argument("--drakewell"); ap.add_argument("--stations", default="510107,510129,510649"); ap.add_argument("--weights")
    ap.add_argument("--geom", default="met/receptor_polygon_geometry_v1.csv"); ap.add_argument("--iters", type=int, default=6000); ap.add_argument("--chains", type=int, default=4)
    ap.add_argument("--tag", default="no2"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest or not a.daily: selftest(); sys.exit()
    j = importlib.import_module("hh_l1_joint")
    if not hasattr(j, "CODE"): sys.exit("hh_l1_joint.py is v0.1: run python patch_l1_v011.py first")
    D, xy, Hc, Lc = build(j, a); T = fits(j, D, xy, Hc, Lc, a.iters, a.chains, a.tag)
    os.makedirs("met", exist_ok=True); T.to_csv(f"met/l1_classes_{a.tag}_v1.csv", index=False); pd.set_option("display.width", 240)
    cols = [c for c in ["mode", "n", "beta_H_med", "beta_H_lo", "beta_H_hi", "Pr_betaH_pos", "beta_L_med", "Pr_betaL_pos", "b_sep_med", "coverage95", "checks_pass", "verdict"] if c in T]
    print(T[cols].to_string(index=False)); print("class verdict:", T.class_verdict.iloc[0])
