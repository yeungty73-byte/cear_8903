"""patch_v7100ag.py -- CEAR TeX v7.100af -> v7.100ag (2026-10-14, chat v1.0.23). Bare figure numbers to \\ref links; bibitem stull2015; three
Stull sentences (one dl insertion, two substring appends). Every anchor must occur exactly once; the three figure labels must exist. Refuses to
run twice. Usage: python patch_v7100ag.py [selftest]"""
import hashlib, re, sys
F = "hh_preliminary_analysis.tex"
FIG_OLD, FIG_NEW, BIB_A, BIB_NEW, DL_A, DL_NEW, S83_A, S83_NEW, S845_A, S845_NEW, CHANGELOG = 'Figures~16, 17 and 18 draw the two-year placebo grid, the L\\&A envelope with the SO$_2$ series, and the two-source test;', 'Figures~\\ref{fig:placebogrid}, \\ref{fig:porttrend} and \\ref{fig:sourcesplit} draw the two-year placebo grid, the L\\&A envelope with the SO$_2$ series, and the two-source test;', '\\bibitem{stull1988}', '\\bibitem{stull2015} R. B. Stull, \\emph{Practical Meteorology: An Algebra-based Survey of Atmospheric Science}, v1.02b. Vancouver: University of British Columbia, 2015 (corr. 2017). Ch.~19, Pollutant Dispersion.', '\\dl{Within a $U$ class, $p_{90}/p_{10}$ of $\\sigma_\\theta$', "\\dl{$\\sigma_v/\\sigma_w>1$ reads as the statically stable case and $<1$ as the convective one \\cite[p.~742]{stull2015} $\\Rightarrow$ the one-minute $\\sigma_\\theta$ supplies the lateral half of a stability reading the kernel could take in place of Turner's class; the vertical half, $\\sigma_w$, is the term no surface station gives}{\\repofile{met/ksav_sigma_theta_v1.csv}}", 'and the stability misfit sits where the theory stops, in $\\sigma_z$.', "and the stability misfit sits where the theory stops, in $\\sigma_z$. The Gaussian footprint is a C--F object by construction, with total reflection at the ground and no validity in the convective mixed layer, where dispersion by thermals ``works completely differently'' and is described only in $w_*$-scaled variables \\cite[pp.~750--751]{stull2015}, so the A--B cells of \\tabref{tab:pgclass} and the kernel's omitted sink are two faces of one limitation: the form neither disperses convectively nor deposits.", 'so the Storm Events mask conditions the SO$_2$ reading as it does the PM one.', "so the Storm Events mask conditions the SO$_2$ reading as it does the PM one. A stack of the recovery-boiler order rises two to three hundred metres above its top under stable stratification and keeps rising under neutral---the worked 75~m, 250~g\\,s$^{-1}$ SO$_2$ stack reaches 292~m at 5~K\\,km$^{-1}$ \\cite[p.~749]{stull2015}---so the ground footprint at 1.6~km is the near field of an elevated release, consistent with the midday maximum of the exceedances, which fumigation of an elevated plume produces and a ground-level source does not; the figure is an order of magnitude, the mill's own stack parameters being absent from the record.", "% v7.100ag (2026-10-14, chat v1.0.23): bare 'Figures 16, 17 and 18' in the FEM Reading replaced by \\ref links (fig:placebogrid, fig:porttrend, fig:sourcesplit; captions already carry \\tabback); bibitem stull2015 added after stull1988; three Stull ch.19 sentences from READING_NOTES BC -- sigma_v/sigma_w as a stability reading (dl in the one-minute panel, p.742), the Gaussian footprint as a C--F object (8.3, pp.750-751), the elevated-release footprint analogue (8.4.5, p.749)."
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100ag (2026-10-14" in t: sys.exit("already present -- nothing done")
    for lab in ("fig:placebogrid", "fig:porttrend", "fig:sourcesplit"):
        if "\\label{%s}" % lab not in t:
            cands = sorted(set(re.findall(r"\\label\{(fig:[^}]*)\}", t))); sys.exit(f"label {lab} not in file; figure labels present: {cands}")
    for a in (FIG_OLD, S83_A, S845_A): assert t.count(a) == 1, ("substring count", a[:50], t.count(a))
    L = t.split("\n")
    ib = [k for k, l in enumerate(L) if l.startswith(BIB_A)]; assert len(ib) == 1, ("stull1988 bibitem", ib)
    idl = [k for k, l in enumerate(L) if l.startswith(DL_A)]; assert len(idl) == 1, ("sigma_theta dl", idl)
    t2 = "\n".join(L).replace(FIG_OLD, FIG_NEW).replace(S83_A, S83_NEW).replace(S845_A, S845_NEW); L = t2.split("\n")
    ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100"))
    for idx, line in sorted([(ib[0] + 1, BIB_NEW), (idl[0] + 1, DL_NEW), (ich + 1, CHANGELOG)], reverse=True): L.insert(idx, line)
    s = "\n".join(L); open(F, "w", encoding="utf-8", newline="\n").write(s)
    print("after: ", len(s), hashlib.sha1(s.encode()).hexdigest()[:12], "| fig refs, 8.3 and 8.4.5 appends by substring; stull2015 after L%d; dl after L%d; changelog after L%d" % (ib[0] + 1, idl[0] + 1, ich + 1))
def selftest():
    global F; F = "_fx_v7100ag.tex"
    fx = ["% v7.100af: z", "\\label{fig:placebogrid} \\label{fig:porttrend} \\label{fig:sourcesplit}", "R " + FIG_OLD + " tail", "P " + S83_A, "Q " + S845_A, DL_A + " x}{y}", BIB_A + " old.", "end"]
    open(F, "w", encoding="utf-8", newline="\n").write("\n".join(fx)); main(); L = open(F, encoding="utf-8").read().split("\n")
    assert L[1] == CHANGELOG and FIG_NEW in L[3] and L[4].endswith(S83_NEW) and L[5].endswith(S845_NEW) and L[7] == DL_NEW and L[9] == BIB_NEW, L
    for x in (DL_NEW, BIB_NEW, S83_NEW, S845_NEW, FIG_NEW): assert x.count("{") == x.count("}"), ("braces", x[:40])
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
