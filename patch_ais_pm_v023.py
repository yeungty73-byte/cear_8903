# patch_ais_pm_v023.py -- 2026-10-20 CEAR v1.0.32 (turn 11). hh_ais_pm_2023_v02 v0.2.2 -> v0.2.3: rule LF-1 (METHOD_NOTES GG). Near-ground
# dispersion dilutes as 1/u, so a receptor dominated by a local source has log C = log Q - log u + ..., coefficient -1 on log(ws); a
# background-dominated receptor sits near 0. Model C = Model A with ws replaced by log(ws) (ws clipped at 0.5 kn), the wind coefficient
# rescaled to per unit of log(ws), and the two regime probabilities printed: Pr(b_logws < -0.5) local-source regime, Pr(b_logws > -0.2)
# background regime. Implementation: fit() now stores its bootstrap draws in T.attrs["draws"] (names in T.attrs["names"]); main() runs C.
# Run: python patch_ais_pm_v023.py && python hh_ais_pm_2023_v02.py --selftest
p = "hh_ais_pm_2023_v02.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "LF-1" in s: raise SystemExit("already at v0.2.3; nothing to do")
a1 = "T.attrs = dict(n=len(M), blocks=int(nb), rho=rho, r2=float(1 - res.var() / y.var()))"
b1 = "T.attrs = dict(n=len(M), blocks=int(nb), rho=rho, r2=float(1 - res.var() / y.var()), draws=B, names=names)"
a2 = '    TB = fit(M, emis=True); print("Model B (E1 emission-scaled hotelling):"); print(TB.round(3).to_string(index=False))'
b2 = ('    TB = fit(M, emis=True); print("Model B (E1 emission-scaled hotelling):"); print(TB.round(3).to_string(index=False))\n'
      '    MC = M.assign(ws=np.log(M.ws.clip(lower=0.5))); TC = fit(MC); sd = float(MC.ws.std()); bw = TC.attrs["draws"][:, TC.attrs["names"].index("wind")] / sd  # LF-1: per unit log(ws)\n'
      '    print(f"Model C (LF-1, log wind): b_logws median {np.median(bw):.3f} [{np.percentile(bw, 2.5):.3f}, {np.percentile(bw, 97.5):.3f}]; Pr(b < -0.5) local-source regime = {(bw < -0.5).mean():.3f}; Pr(b > -0.2) background regime = {(bw > -0.2).mean():.3f}")\n'
      '    pd.DataFrame(dict(stat=["median", "lo", "hi", "Pr_local", "Pr_background"], value=[np.median(bw), np.percentile(bw, 2.5), np.percentile(bw, 97.5), (bw < -0.5).mean(), (bw > -0.2).mean()])).round(4).to_csv(os.path.join(a.out, f"ais_pm_2023_logwind_regime{tag}_v2.csv"), index=False)')
for a in (a1, a2):
    if a not in s: raise SystemExit("anchor not found: " + a[:70])
s = s.replace(a1, b1, 1).replace(a2, b2, 1).replace("v0.2.2 (E1 emission-scaled hotelling, Model B beside Model A)", "v0.2.3 (LF-1 log-wind regime probabilities, Model C) -- v0.2.2 (E1 emission-scaled hotelling, Model B beside Model A)", 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_ais_pm_2023_v02 v0.2.3")
