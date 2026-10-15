"""patch_v7100ai.py -- CEAR TeX v7.100ah -> v7.100ai (2026-10-14, chat v1.0.23). Twelve exact substring replacements (each must occur exactly once)
and the changelog. Refuses to run twice. Usage: python patch_v7100ai.py [selftest]"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
S = [('$\\sigma_z=h_0+\\sigma_w x/U$ \\cite[p.~104]{schulte2018}', '$\\sigma_z=h_0+\\frac{\\sigma_w x}{U}$ \\cite[p.~104]{schulte2018}'), ('$\\sigma_v/\\sigma_w>1$ reads as the statically stable case', '$\\frac{\\sigma_v}{\\sigma_w}>1$ reads as the statically stable case'), ('$\\pi=n_Tb/1440$, $\\E[d]=\\pi b/2$, $\\mathrm{Var}[d]=\\pi b^2/3-(\\pi b/2)^2$', '$\\pi=\\frac{n_T b}{1440}$, $\\E[d]=\\frac{\\pi b}{2}$, $\\mathrm{Var}[d]=\\frac{\\pi b^2}{3}-\\left(\\frac{\\pi b}{2}\\right)^2$'), ('$\\mathrm{d}n/n=2\\Delta t/T_{\\mathrm{cyc}}=0.9\\%,1.7\\%,2.6\\%$', '$\\frac{\\mathrm{d}n}{n}=\\frac{2\\Delta t}{T_{\\mathrm{cyc}}}=0.9\\%,1.7\\%,2.6\\%$'), ('$\\therefore$ gate lever $/$ road lever $\\in[5,20]\\ \\forall\\Delta t\\le5$~min', '$\\therefore$ $\\frac{\\text{gate lever}}{\\text{road lever}}\\in[5,20]\\ \\forall\\Delta t\\le5$~min'), ('$\\Rightarrow q_{\\mathrm{conn}}/(q_{\\mathrm{conn}}+q_{\\mathrm{leg}})$ unidentified', '$\\Rightarrow \\frac{q_{\\mathrm{conn}}}{q_{\\mathrm{conn}}+q_{\\mathrm{leg}}}$ unidentified'), ('$\\rho_s=\\bar H_B/\\hat\\sigma_s$', '$\\rho_s=\\frac{\\bar H_B}{\\hat\\sigma_s}$'), ('$\\phi_s^{\\min}=2/\\rho_s^{(n)}$', '$\\phi_s^{\\min}=\\frac{2}{\\rho_s^{(n)}}$'), ('cross-covariance asymmetry $+0.16/+0.32/+0.20$ at lags $1/3/7$ bd', 'cross-covariance asymmetry $+0.16$, $+0.32$, $+0.20$ at lags 1, 3, 7 bd'), ('$k=\\lceil n/L\\rceil\\le3$ $\\Rightarrow$ width $\\downarrow$ by $(k-1)/k$', '$k=\\lceil \\frac{n}{L}\\rceil\\le3$ $\\Rightarrow$ width $\\downarrow$ by $\\frac{k-1}{k}$'), ('$\\bar y_{\\mathrm{post}}-\\bar y_{\\mathrm{base}}$, $s^2/n_{\\mathrm{eff}}$,', '$\\bar y_{\\mathrm{post}}-\\bar y_{\\mathrm{base}}$, $\\frac{s^2}{n_{\\mathrm{eff}}}$,'), ('510129 post26 rests on 33 weekdays (46 days).', '510129 post26 rests on 33 weekdays (46 days). Class 8--13 is the dose variable because the EMFAC NO$_x$ factor for trucks, $6.18$~g\\,km$^{-1}$, is thirteen times the passenger-car factor \\cite[p.~123]{schulte2018}.')]
CHANGELOG = "% v7.100ai (2026-10-14, chat v1.0.23): stylometry pass on this chat's insertions -- eleven '/' formulations to \\frac (Cycle, Route choice, Assignment, Power map, count Note, sigma_v/sigma_w dl, sigma_z line) and the lag list to commas; tab:tadawin caption gains the 13:1 NOx-factor clause for the class 8--13 choice (Schulte--Venkatram p. 123). hh_tex_slash_audit.py v0.1 is the acceptance test."
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100ai (2026-10-14" in t: sys.exit("already present -- nothing done")
    missing = [(a[:50], t.count(a)) for a, _ in S if t.count(a) != 1]; assert not missing, ("anchors not found exactly once", missing)
    for a, n in S: t = t.replace(a, n)
    L = t.split("\n"); ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CHANGELOG); s = "\n".join(L)
    open(F, "w", encoding="utf-8", newline="\n").write(s); print("after: ", len(s), hashlib.sha1(s.encode()).hexdigest()[:12], "| %d replacements; changelog after L%d" % (len(S), ich + 1))
def selftest():
    global F; F = "_fx_v7100ai.tex"; open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100ah: z"] + ["x " + a + " y" for a, _ in S] + ["end"])); main()
    t = open(F, encoding="utf-8").read(); assert all(n in t for _, n in S) and CHANGELOG in t
    for _, n in S: assert n.count("{") == n.count("}"), ("braces", n[:40])
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
