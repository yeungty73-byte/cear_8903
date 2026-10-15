"""patch_v7100ae.py -- CEAR TeX v7.100ad -> v7.100ae (2026-10-14, chat v1.0.23). Five sentences from READING_NOTES BA inserted by substring
inside two paragraphs: the 8.3 stability paragraph (line opening '\\lead{Port-sector increment by stability'; two insertion points) and the 8.4.5 paragraph holding
'so day/night contrasts at 1002 are not s'. Each substring must occur exactly once in the file. Refuses to run twice. Usage: python patch_v7100ae.py [selftest]"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
A850 = '\\lead{Port-sector increment by stability class.}'; SUB850 = [('which is why $L$ and not the class is the open input.', 'which is why $L$ and not the class is the open input. Under convection the wind above that layer is nearly uniform with height \\cite[p.~772]{seinfeld2016}, so the 10~m KSAV reading stands in for the transporting wind at the midday maximum and fails to at the stable night, which is the hour \\tabref{tab:refit} misfits.'), ('only if the method were moved downtown.', "only if the method were moved downtown. The statistical theory that licenses the Gaussian form holds for crosswind spread at any height and for vertical spread only in the early travel of an elevated release \\cite[p.~875]{seinfeld2016}; a ground-level line source is the inhomogeneous case it excludes, so the kernel's $\\sigma_y$ rests on covered ground and its $\\sigma_z$ on the empirical near-surface curves, and the stability misfit sits where the theory stops, in $\\sigma_z$.")]; A1200 = 'so day/night contrasts at 1002 are not source contrasts alone.'; INS1200 = " At 1.6~km the analyser is a near-source receptor in Schwartz's sense, where sulfur leaves the air by dry deposition at about 1~cm\\,s$^{-1}$ rather than by rain \\cite[p.~989]{seinfeld2016}, so the decline after 2025-09 is a decline in what arrives and not in what is removed. The one route from the stack's SO$_2$ to the PM$_{2.5}$ record runs through a fog layer the previous night, where more than half of an episode's sulfate can form \\cite[p.~989]{seinfeld2016}---nocturnal, humid and episodic, which the hour-level exceedance statistics of the SO$_2$ gauge can look for and a window mean cannot---and on a raining hour the tracer itself is partly in the droplet phase, its uptake governed by H$_2$O$_2$ and droplet pH \\cite[p.~977]{seinfeld2016}, so the Storm Events mask conditions the SO$_2$ reading as it does the PM one."; CHANGELOG = "% v7.100ae (2026-10-14, chat v1.0.23): five page-anchored sentences from READING_NOTES BA (Seinfeld-Pandis disp83c.part2): p.772 convective wind above the surface layer and p.875 the statistical theory's crosswind/vertical limit into the stability paragraph of 8.3; p.989 near-source dry deposition and the fog-night sulfate route, with the p.977 droplet-phase clause, into 8.4.5 after the canopy-sink sentence."
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); L = t.split("\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100ae (2026-10-14" in t: sys.exit("already present -- nothing done")
    i = [k for k, l in enumerate(L) if l.startswith(A850)]; assert len(i) == 1, ("stability paragraph", i); i = i[0]
    for old, new in SUB850: assert L[i].count(old) == 1 and t.count(old) == 1, ("substring", old); L[i] = L[i].replace(old, new)
    j = [k for k, l in enumerate(L) if A1200 in l]; assert len(j) == 1 and L[j[0]].count(A1200) == 1, ("8.4.5 anchor", j); j = j[0]
    L[j] = L[j].replace(A1200, A1200 + INS1200)
    ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CHANGELOG)
    s = "\n".join(L); open(F, "w", encoding="utf-8", newline="\n").write(s)
    print("after: ", len(s), hashlib.sha1(s.encode()).hexdigest()[:12], "| 8.3 paragraph L%d (2 sentences), 8.4.5 paragraph L%d (2 sentences + clause), changelog after L%d" % (i + 1, j + 1, ich + 1))
def selftest():
    global F; F = "_fx_v7100ae.tex"
    fx = ["% v7.100ad: z", A850 + " a " + SUB850[0][0] + " b " + SUB850[1][0] + " c", "x " + A1200 + " y", "end"]
    open(F, "w", encoding="utf-8", newline="\n").write("\n".join(fx)); main(); L = open(F, encoding="utf-8").read().split("\n")
    assert L[1] == CHANGELOG and all(n in L[2] for _, n in SUB850) and (A1200 + INS1200) in L[3], L
    for x in [n for _, n in SUB850] + [INS1200]: assert x.count("{") == x.count("}"), "braces"
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
