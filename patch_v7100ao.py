"""patch_v7100ao.py -- CEAR TeX v7.100an -> v7.100ao (2026-10-15, chat v1.0.24). Formulation rule: `/' only for arithmetic. Two quotients
in the C6 check line (L715) rewritten with \frac; changelog. Each anchor must occur exactly once; refuses to run twice. Usage: python patch_v7100ao.py [selftest]"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
A1 = r"$\sigma_z = h_0 + \sigma_w x/U$"; N1 = r"$\sigma_z = h_0 + \frac{\sigma_w x}{U}$"
A2 = r"the governing ratio is $\sigma_w/U$ at the road"; N2 = r"the governing ratio is $\frac{\sigma_w}{U}$ at the road"
CH = "% v7.100ao (2026-10-15, chat v1.0.24): C6 check line -- sigma_z = h_0 + sigma_w x/U and sigma_w/U set with \\frac (quotients are formulation, not arithmetic); no wording change."
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100ao (2026-10-15" in t: sys.exit("already present -- nothing done")
    for a in (A1, A2): assert t.count(a) == 1, ("anchor", a, t.count(a))
    t = t.replace(A1, N1).replace(A2, N2); L = t.split("\n"); ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CH); t = "\n".join(L)
    open(F, "w", encoding="utf-8", newline="\n").write(t); print("after: ", len(t), hashlib.sha1(t.encode()).hexdigest()[:12], "| 2 quotients set with \\frac; changelog after L%d" % (ich + 1))
def selftest():
    global F; F = "_fx_v7100ao.tex"; open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100an: z", "In the kernel's own closed form, " + A1 + ", " + A2 + ", which", "end"]))
    main(); s = open(F, encoding="utf-8").read(); assert N1 in s and N2 in s and A1 not in s and s.split("\n")[1] == CH, s
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
