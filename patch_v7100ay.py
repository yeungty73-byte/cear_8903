r"""patch_v7100ay.py -- CEAR TeX v7.100ax -> v7.100ay (2026-10-15, chat v1.0.24). One substring append in 8.3 after the neutral-slice sentence's
repofile pair: the verdict rule in sentential form and the concavity caveat. Anchor once; refuses to run twice; skips with a report if the other
session has already moved the sentence. Usage: python patch_v7100ay.py [selftest]"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
A = '(\\repofile{hh_bridge_neutral.py} v0.1.1; \\repofile{met/hh_bridge_neutral_summary_v1.csv}).'
N = '(\\repofile{hh_bridge_neutral.py} v0.1.1; \\repofile{met/hh_bridge_neutral_summary_v1.csv}). The rule by which that verdict was reached was fixed before the run: with $r_D$ the tercile ratio inside class D and $r_{\\mathrm{all}}$ the all-class ratio, $(r_D<3)\\wedge(r_{\\mathrm{all}}>10)\\Rightarrow$ bridge, $r_D\\ge10\\Rightarrow\\neg u_\\ast$, otherwise undecided. One premise of that rule failed on inspection: the decile check of \\repofile{hh_bridge_neutral.py} v0.1.2 reports $\\frac{\\partial^2 y}{\\partial X^2}<0$ on the neutral slice at all three receptors (lower-five-decile slopes $35$--$186$ against upper-five $2$--$3$), the concavity \\tabref{tab:bridge} had found on all hours, so the slopes above are scale-dependent summaries and the verdict is re-run on $\\log_{10}X$, the scale on which the decile means are linear (\\repofile{hh_bridge_neutral_log.py}; \\repofile{met/hh_bridge_neutral_log_summary_v1.csv}).'
CH = '% v7.100ay (2026-10-15, chat v1.0.24): 8.3 neutral-slice sentence -- the verdict rule in sentential form ((r_D<3) and (r_all>10) => bridge; r_D>=10 => not u_*) and the concavity finding of v0.1.2 with the log10 X re-run named (assumption register: neutral-slice linearity VIOLATED -> remedy).'
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100ay (2026-10-15" in t: sys.exit("already present -- nothing done")
    c = t.count(A); print("  anchor x%d" % c)
    if c == 1: t = t.replace(A, N)
    else: print("  neutral sentence anchor not unique -- paste: findstr /N /C:\"hh_bridge_neutral_summary_v1\" hh_preliminary_analysis.tex")
    L = t.split("\n"); ich = max(i for i, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CH); t = "\n".join(L)
    open(F, "w", encoding="utf-8", newline="\n").write(t); print("after: ", len(t), hashlib.sha1(t.encode()).hexdigest()[:12], "| applied: %s; changelog after L%d" % (c == 1, ich + 1))
def selftest():
    global F; F = "_fx_v7100ay.tex"; open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100ax: z", "x " + A + " y", "end"])); main(); s = open(F, encoding="utf-8").read()
    assert N in s and N.count("$") % 2 == 0 and N.count("{") == N.count("}"); import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
