"""patch_v7100an.py -- CEAR TeX v7.100am -> v7.100an (2026-10-15, chat v1.0.24). One append after the sentence that ends on the anchor
ANCH (the p.750--751 Gaussian-footprint sentence of v7.100ag, 8.3 stability paragraph): the p.665 thermal-updraft clause and the p.671 TIBL
sentence from READING_NOTES BO. Changelog line. The anchor must occur exactly once; refuses to run twice; prints the lines on which
`sea-breeze' occurs (diagnostic for a later relocation of the TIBL sentence). Usage: python patch_v7100an.py [selftest]"""
import hashlib, re, sys
F = "hh_preliminary_analysis.tex"
ANCH = 'neither disperses convectively nor deposits'
CONV = "The scale of that difference is the thermal itself: $W\\approx\\sqrt{\\frac{|g|\\,z_i\\,(\\theta_{vp}-\\theta_{ve})}{C_w T_{ve}}}$ with $C_w\\approx5$, which for a 1~km mixed layer and a 2~K excess returns $3.65$~m\\,s$^{-1}$, and ``warmer thermals in deeper boundary layers have greater updraft speeds'' \\cite[p.~665]{stull2015}---a vertical velocity of the same order as the 2--5~m\\,s$^{-1}$ surface wind that advects the plume---so a ground-level release at midday is lifted through the 2~m receptor height within tens of metres of the road, and the A--B cells of \\tabref{tab:pgclass} read near zero because the plume is above the receptor before it arrives there, not because the source is absent. Nor is the depth of that lift one number at these receptors: cool marine air crossing the shoreline grows a thermal internal boundary layer whose depth increases with the square root of distance inland, under a sea-breeze head ``roughly twice as thick as the subsequent portion of the feeder cool onshore flow (which is 0.5 to 1~km thick)'' \\cite[p.~671]{stull2015}, so on onshore afternoons the mixing depth over the west-side blocks is a function of fetch, hence of wind direction, as well as of heat flux---a second reason the sector regressions hold a direction-specific dilution that the kernel's single $z_i$ cannot, and the physical content the sea-breeze predicate of check C12 already encodes."
CHANGELOG = "% v7.100an (2026-10-15, chat v1.0.24): READING_NOTES BO sentences into the 8.3 stability paragraph after the p.750--751 Gaussian-footprint sentence -- thermal updraft W (p.665) as the quantitative form of `works completely differently', and the TIBL/sea-breeze head (p.671) as a direction-specific mixing depth beside C12."
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100an (2026-10-15" in t: sys.exit("already present -- nothing done")
    assert t.count(ANCH) == 1, ("anchor", t.count(ANCH))
    i = t.index(ANCH); j = t.index(".", i) + 1
    assert t[j:j+1] in (" ", "\n", "}"), ("sentence end", repr(t[j-20:j+5]))
    t = t[:j] + " " + CONV + t[j:]
    L = t.split("\n"); ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CHANGELOG); t = "\n".join(L)
    line = t[:t.index(ANCH)].count("\n") + 1
    sb = [k + 1 for k, l in enumerate(L) if re.search(r"sea[- ]breeze", l) and not l.lstrip().startswith("%")]
    open(F, "w", encoding="utf-8", newline="\n").write(t)
    print("after: ", len(t), hashlib.sha1(t.encode()).hexdigest()[:12], "| BO sentences appended on L" + str(line) + "; changelog after L" + str(ich + 1) + "; sea-breeze lines: " + str(sb))
def selftest():
    global F; F = "_fx_v7100an.tex"
    open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100am: z", "x two faces of one limitation: the form " + ANCH + ". Near the road the kernel is bounded.", "C12 sea-breeze line", "end"]))
    main(); s = open(F, encoding="utf-8").read(); L = s.split("\n")
    assert L[1] == CHANGELOG and (ANCH + ". " + CONV + " Near the road") in s, L
    assert CONV.count("{") == CONV.count("}") and CONV.count("$") % 2 == 0, "braces/math"
    for w in (" carry", " carries", "register", " ledger", " close", " matter", "Importantly", "notably", "a priori", " shape"): assert w not in CONV, ("banlist", w)
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
