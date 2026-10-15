r"""patch_v7100as.py -- CEAR TeX v7.100ar -> v7.100as (2026-10-15, chat v1.0.24). Two substring appends in 8.3 from READING_NOTES BY (Turner 1970 pp. 44, 49);
changelog. Each anchor exactly once; refuses to run twice. Usage: python patch_v7100as.py [selftest]"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
S1_A = 'and the physical content the sea-breeze predicate of check C12 already encodes.'
S1_N = "and the physical content the sea-breeze predicate of check C12 already encodes. The stability axis is also a source-type discriminant, by the oldest rule in the regulatory lineage: ``for ground-level sources maximum concentrations occur with stable conditions'', while an elevated stack's ground maximum comes under unstable conditions and in fumigation \\cite[p.~44]{turner1970}, so the E--G maximum of \\tabref{tab:pgclass} at og and wv and the midday maximum of the 1002 SO$_2$ exceedances are the two signatures the rule predicts for a road and for a stack respectively, and the stability split separates the sources before any bearing does."
S2_A = 'which makes the neutral slice the one part of the record on which the surface-layer inputs are closed'
S2_N = "which makes the neutral slice the one part of the record on which the surface-layer inputs are closed---and Turner's own definition of class D, ``overcast conditions with a wind speed of 7~m\\,s$^{-1}$'' \\cite[p.~49]{turner1970}, is the identity's domain in the scheme's own words, so the slice and the class coincide by construction"
CH = '% v7.100as (2026-10-15, chat v1.0.24): READING_NOTES BY (Turner 1970) -- p.44 source-type rule after the C12/TIBL sentence in the 8.3 stability paragraph; p.49 class-D definition folded into the 8.3 neutral-slice sentence.'
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100as (2026-10-15" in t: sys.exit("already present -- nothing done")
    for a in (S1_A, S2_A): assert t.count(a) == 1, ("anchor", a[:50], t.count(a))
    assert "bibitem{turner1970}" in t, "turner1970 bibitem missing"
    t = t.replace(S1_A, S1_N).replace(S2_A, S2_N); L = t.split("\n"); ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CH); t = "\n".join(L)
    open(F, "w", encoding="utf-8", newline="\n").write(t); print("after: ", len(t), hashlib.sha1(t.encode()).hexdigest()[:12], "| two BY sentences in 8.3; changelog after L%d" % (ich + 1))
def selftest():
    global F; F = "_fx_v7100as.tex"; open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100ar: z", "x " + S1_A + " Near", "y " + S2_A + "---and on", "\\bibitem{turner1970} T", "end"]))
    main(); s = open(F, encoding="utf-8").read(); assert S1_N in s and S2_N in s and s.split("\n")[1] == CH
    for x in (S1_N, S2_N): assert x.count("$") % 2 == 0 and x.count("{") == x.count("}")
    for w in (" carry", "register", " ledger", "Importantly", "notably", " say "): assert w not in S1_N + S2_N, w
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
