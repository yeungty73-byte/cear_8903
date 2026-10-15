#!/usr/bin/env python
"""patch_v7100ba.py -- TeX v7.100ba (2026-10-15, chat v1.0.25).  Three anchored edits, each applied only if its anchor occurs once and the
text is not already present; every edit is reported as applied or skipped, so a moved paragraph never aborts the pass.
 (1) 8.2 Network-shift dlw: the sampling-variance method clause (Politis-Romano stationary bootstrap, mean block three weeks) and the
     SBC-corrected sampler clause (tau raised by 0.01, the pre26 tau interval lifting off zero).  Anchor: the one line holding both
     "Network-shift" and "pre26" and not yet "stationary bootstrap".
 (2) 7.6 M3: one sentence after "calibrated because it is diffuse." reporting the Talts SBC of the network hierarchy's sampler.
 (3) bibitems politisromano1994, talts2018, mathieucampbell2024, hanks2015 after the stull2015 bibitem when absent; changelog line.
Usage: python patch_v7100ba.py [selftest]"""
import re, sys, hashlib, os
CL = (1, 2)
S1 = (r" Sampling variances come from the stationary bootstrap of Politis and Romano, geometric block lengths of mean three weeks wrapped "
      r"circularly, which the lag-2 dependence of the weekly series required of the earlier AR(1) inflation~\cite{politisromano1994}; and the "
      r"sampler itself was then put through simulation-based calibration~\cite{talts2018}, which found its $\tau$ draws biased low by a "
      r"log-grid Jacobian the tau step had omitted---corrected (hh\_network\_shift.py v0.1.6), $\mu$ is unchanged to the third decimal and "
      r"$\tau$ rises by about 0.01 on every baseline, the pre26 interval moving from one that touched zero to $0.040\,(0.013,\,0.088)$ "
      r"(met/hh\_network\_shift\_pooled\_jacobian\_check\_v1.csv).")
S2 = (r" The same hierarchy's sampler, run for the count network in Section~8.2, was tested by simulation-based calibration: 300 draws of "
      r"$(\mu,\tau)$ from the prior, data on the eleven stations' standard errors, and the rank of each true value among 99 thinned posterior "
      r"draws~\cite[Alg.~1, \S5.1]{talts2018}. $\mu$ and the station effects were uniform on every baseline ($p=0.52$--$0.99$), $\tau$ was not "
      r"($p<0.001$, rank mean 0.58--0.59, the signature the authors give for a posterior biased low, p.~7), the cause a log-spaced grid sampled "
      r"without its Jacobian; with the Jacobian every rank is uniform ($p=0.20$--$0.41$; hh\_sbc\_pool.py, met/hh\_sbc\_pool\_summary\_v1.csv). "
      r"The exact-grid posterior of this section does not share the defect---its grid is integrated, not sampled---so the pooled $\mu$ above "
      r"stands as computed.")
BIB = {
 "politisromano1994": r"\bibitem{politisromano1994} Politis, D.~N. and Romano, J.~P. (1994). The stationary bootstrap. \emph{Journal of the American Statistical Association} 89(428), 1303--1313.",
 "talts2018": r"\bibitem{talts2018} Talts, S., Betancourt, M., Simpson, D., Vehtari, A. and Gelman, A. (2018). Validating Bayesian inference algorithms with simulation-based calibration. arXiv:1804.06788.",
 "mathieucampbell2024": r"\bibitem{mathieucampbell2024} Mathieu-Campbell, M.~E., Guo, C., Grieshop, A.~P. and Richmond-Bryant, J. (2024). Calibration of PurpleAir low-cost particulate matter sensors: model development for air quality under high relative humidity conditions. \emph{Atmospheric Measurement Techniques} 17, 6735--6749.",
 "hanks2015": r"\bibitem{hanks2015} Hanks, E.~M., Schliep, E.~M., Hooten, M.~B. and Hoeting, J.~A. (2015). Restricted spatial regression in practice: geostatistical models, confounding, and robustness under model misspecification. \emph{Environmetrics} 26, 243--254.",
}
CHANGE = r"% v7.100ba (2026-10-15, chat v1.0.25): 8.2 Network-shift dlw gains the stationary-bootstrap method clause and the SBC-corrected tau; 7.6 M3 gains the Talts SBC sentence on the network sampler; bibitems politisromano1994, talts2018, mathieucampbell2024, hanks2015."
def md5(s): return hashlib.md5(s.encode()).hexdigest()[:12]
def main(path):
    t = open(path, encoding="utf-8").read(); L = t.split("\n"); print("before", len(L), md5(t)); n = 0
    # (1)
    ix = [k for k, l in enumerate(L) if "Network-shift" in l and "pre26" in l]
    if len(ix) == 1 and "stationary bootstrap" not in L[ix[0]]:
        l = L[ix[0]].rstrip(); m = re.search(r"(\}+\s*)$", l)
        L[ix[0]] = (l[:m.start()] + S1 + m.group(1)) if m else (l + S1); print(f"dlw clause at L{ix[0]+1}"); n += 1
    else: print(f"dlw: {len(ix)} candidate lines, present={any('stationary bootstrap' in L[k] for k in ix)} -- skipped")
    # (2)
    A = "calibrated because it is diffuse."
    ix = [k for k, l in enumerate(L) if A in l]
    if len(ix) == 1 and "simulation-based calibration" not in L[ix[0]]:
        L[ix[0]] = L[ix[0]].replace(A, A + S2, 1); print(f"M3 sentence at L{ix[0]+1}"); n += 1
    else: print(f"M3: {len(ix)} anchors -- skipped")
    # (3)
    bi = [k for k, l in enumerate(L) if l.lstrip().startswith(r"\bibitem{stull2015}")]
    if len(bi) == 1:
        k = bi[0] + 1
        while k < len(L) and not L[k].lstrip().startswith(r"\bibitem") and L[k].strip() != "" and not L[k].lstrip().startswith(r"\end"): k += 1
        t_all = "\n".join(L); add = [v for key, v in BIB.items() if ("\\bibitem{%s}" % key) not in t_all]
        L[k:k] = add; print(f"bibitems inserted after stull2015: {len(add)}"); n += bool(add)
    else: print(f"bibitem stull2015: {len(bi)} -- skipped")
    cl = [k for k, l in enumerate(L) if l.startswith("% v7.100")]
    if cl and CHANGE not in L: L.insert(cl[-1] + 1, CHANGE); print(f"changelog after L{cl[-1]+1}")
    t = "\n".join(L); open(path, "w", encoding="utf-8").write(t); print("after", len(L), md5(t), f"{n} of 3 edits applied")
def selftest():
    fx = "\n".join(["% v7.100az test", r"\dlw{Network-shift}{eleven stations against pre26 and ctrl25, $\tau$ 0.030.}",
                    "Hold, so the hierarchy is calibrated because it is diffuse. Two sites do not pin.", r"\bibitem{stull2015} Stull, R. (2015). Practical Meteorology.", r"\bibitem{turner1970} Turner.", r"\end{thebibliography}"])
    p = "_ba_fixture.tex"; open(p, "w", encoding="utf-8").write(fx); main(p); u = open(p, encoding="utf-8").read()
    assert u.count("politisromano1994") == 3 and "talts2018}" in u and u.count("stationary bootstrap of Politis") == 1 and "Alg.~1" in u, u
    assert "check\\_v1.csv).}" in u, "clause must sit inside the dlw braces"
    for w in ("register", "ledger", "carry", "close ", "matter"): assert w not in S1 + S2, w
    main(p); os.remove(p); print("selftest ok")
if __name__ == "__main__": selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main("hh_preliminary_analysis.tex")
