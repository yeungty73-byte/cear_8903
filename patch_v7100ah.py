"""patch_v7100ah.py -- CEAR TeX v7.100ag -> v7.100ah (2026-10-14, chat v1.0.23). Three substring appends (each anchor exactly once in the file) and the
changelog. Refuses to run twice. Usage: python patch_v7100ah.py [selftest]"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
SUBS = [('so its 500~m range is a property of $h_0$ and $\\sigma_w$ rather than of the emission factor \\cite[p.~87]{schulte2018}.', "so its 500~m range is a property of $h_0$ and $\\sigma_w$ rather than of the emission factor \\cite[p.~87]{schulte2018}. The same page bounds the parallel-wind regularisation at under 25\\% error as $\\theta\\to90^\\circ$ \\cite[p.~87]{schulte2018}, which is the I-516 and SR~21 geometry seen from the west-side receptors, so the kernel's authors bound its error at the bearings \\tabref{tab:bridge} fits; and the chapter closes on the kernel in one line, $\\sigma_z=h_0+\\sigma_w x/U$ \\cite[p.~104]{schulte2018}, whose three inputs---vehicle height, the vertical velocity variance and the surface wind---are the $(u_*,L)$ indictment of this section in the authors' own variables."), ('would cost a factor of five only if the method were moved downtown.', "would cost a factor of five only if the method were moved downtown. The regulatory model's own building treatment is a population-scaled night heat flux and the PRIME downwash scheme, ``not applicable to estimating the impact of buildings on dispersion of roadway emissions at the street scale'' \\cite[p.~112]{schulte2018}, so the open-road reading rests on the receptors' geometry and not on a model that could have shown a canyon had there been one."), ('whose error grows for the near-parallel winds common on the I-516 and SR~21 axes.', "whose error grows for the near-parallel winds common on the I-516 and SR~21 axes. The lineage's validation set is a 1:150 wind tunnel of a six-lane highway and the Idaho Falls SF$_6$ line source on a flat plain, with observations ``within a factor of two of the model estimates'' \\cite[p.~89]{schulte2018}; nothing in it is a port arterial under a sea-breeze regime, so the factor of two is the floor of the kernel's uncertainty here and not its ceiling.")]
CHANGELOG = "% v7.100ah (2026-10-14, chat v1.0.23): four Schulte--Venkatram sentences from READING_NOTES BD into 8.3 -- parallel-wind error bound and sigma_z = h_0 + sigma_w x/U after the h_0 sentence (pp. 87, 104); AERMOD's building treatment after the open-road sentence (p. 112); the factor-of-two validation pedigree after the Horst--Venkatram sentence in the traffic-layer lead (p. 89). tab:remedy clauses (barrier, vegetation) wait on the table's rows."
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100ah (2026-10-14" in t: sys.exit("already present -- nothing done")
    for a, _ in SUBS: assert t.count(a) == 1, ("anchor count", a[:60], t.count(a))
    for a, n in SUBS: t = t.replace(a, n)
    L = t.split("\n"); ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CHANGELOG); s = "\n".join(L)
    open(F, "w", encoding="utf-8", newline="\n").write(s); print("after: ", len(s), hashlib.sha1(s.encode()).hexdigest()[:12], "| three appends; changelog after L%d" % (ich + 1))
def selftest():
    global F; F = "_fx_v7100ah.tex"; open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100ag: z"] + ["x " + a for a, _ in SUBS] + ["end"])); main()
    L = open(F, encoding="utf-8").read().split("\n"); assert L[1] == CHANGELOG and all(L[i + 2].endswith(n) for i, (_, n) in enumerate(SUBS)), L
    for _, n in SUBS: assert n.count("{") == n.count("}"), "braces"
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
