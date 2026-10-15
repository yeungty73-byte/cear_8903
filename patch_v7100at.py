r"""patch_v7100at.py -- CEAR TeX v7.100as -> v7.100at (2026-10-15, chat v1.0.24). One substring append in 8.4.5 after the Storm Events mask sentence
(the fog/storm asymmetry measured by hh_so2_storm_test); changelog. Anchor exactly once; refuses to run twice. Usage: python patch_v7100at.py [selftest]"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
A = 'so the Storm Events mask conditions the SO$_2$ reading as it does the PM one.'
N = "so the Storm Events mask conditions the SO$_2$ reading as it does the PM one. The record now measures both halves of that condition against dry hours matched on month, hour of day, mill-sector wind, wind class and Turner class: in fog hours (RH $\\ge95\\%$, $u<3$~m\\,s$^{-1}$, 1,112 hours) the odds that SO$_2$ exceeds its MDL fall by $-1.03$ $[-1.30,\\,-0.77]$ in log-odds, a fall that survives deflation of the hour count to its effective size under the series' own autocorrelation, while the PM$_{2.5}$ anomaly in the same hours is within $0.4$~$\\mu$g\\,m$^{-3}$ of zero at every receptor---the fog takes the gas and leaves the particle, and the sulfate production the fog route would add is not seen at the receptors; in storm hours (225) the particle is the one removed, $-1.37$ $[-2.02,\\,-0.64]$ at wv and $-0.66$ $[-1.31,\\,0.04]$ at og, and the SO$_2$ exceedance rate is not depleted, which is the fresh-plume rule of p.~990 read on this record (\\repofile{hh_so2_storm_test.py} v0.1.3; \\repofile{met/hh_so2_storm_test_v1.csv})."
CH = '% v7.100at (2026-10-15, chat v1.0.24): 8.4.5 -- the storm/fog condition on the SO2 reading becomes a measured asymmetry (hh_so2_storm_test v0.1.2/0.1.3: fog removes the gas and not the particle; storms remove the particle and not the gas), appended to the Storm-Events-mask sentence.'
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100at (2026-10-15" in t: sys.exit("already present -- nothing done")
    assert t.count(A) == 1, ("anchor", t.count(A)); t = t.replace(A, N); L = t.split("\n"); ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CH); t = "\n".join(L)
    open(F, "w", encoding="utf-8", newline="\n").write(t); print("after: ", len(t), hashlib.sha1(t.encode()).hexdigest()[:12], "| 8.4.5 asymmetry sentence appended; changelog after L%d" % (ich + 1))
def selftest():
    global F; F = "_fx_v7100at.tex"; open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100as: z", "x " + A + " A stack", "end"]))
    main(); s = open(F, encoding="utf-8").read(); assert N in s and s.split("\n")[1] == CH and N.count("$") % 2 == 0 and N.count("{") == N.count("}")
    for w in (" carry", "register", " ledger", "Importantly", "notably", " say "): assert w not in N, w
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
