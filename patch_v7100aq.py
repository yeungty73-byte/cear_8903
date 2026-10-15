"""patch_v7100aq.py -- CEAR TeX v7.100ap -> v7.100aq (2026-10-15, chat v1.0.24). Page 45: the derivation `Placebo dates on the FEM and the
sensors: what a moved tau returns' runs off the page. Two repairs. (1) The 172-word Placebo-dates line becomes six relation lines, one date per
line, the second argument (repository files) kept on the last; the line is located by its two markers and parsed by brace matching, so no
text is assumed beyond the markers. (2) If the derivation box is a tcolorbox defined without `breakable', the option is added so the box may
break across columns; the definition lines found are printed either way. Changelog. Refuses to run twice. Usage: python patch_v7100aq.py [selftest]"""
import hashlib, re, sys
F = "hh_preliminary_analysis.tex"
NEW = ["\\dl{\\textsc{Placebo dates.} The same model, on the aligned wind and with $\\gamma_a\\,ty$, is refitted on the pre-opening record with the opening moved to a placebo date $\\tau'$; the test is read in both directions, since a $\\tau'$ that returns an interaction of either sign counts against the design, not for the effect}{}", "\\dl{$\\tau'=2025$-$11$-$01$ $\\Rightarrow$ $-0.69\\pm0.47$ on the T640 and $-0.55\\pm0.32$ at og, about three-quarters of the true-$\\tau$ values, intervals $\\ni0$; before the wind alignment the same cells read $-1.15\\pm0.43$ and $-0.70\\pm0.30$, $\\not\\ni0$}{}", "\\dl{$\\tau'=2025$-$09$-$01$ $\\Rightarrow$ $-0.56\\pm0.39$ at og, $-0.29$ on the T640}{}", "\\dl{$\\tau'=2025$-$07$-$15$ $\\Rightarrow$ sign reversed: $+1.56\\pm0.54$ on the T640, $+0.60\\pm0.23$ at wv, $\\not\\ni0$ on the positive side}{}", "\\dl{$\\tau'\\in\\{2026$-$01$-$15,\\;2026$-$04$-$01\\}$ $\\Rightarrow$ every estimate within $\\pm0.7$ of zero}{}", '\\dl{thirteen months of pre-opening data $\\Rightarrow$ a placebo is identified inside the calendar-month effects from a few summer-against-summer contrasts, and those contrasts return nominally significant interactions of either sign according to the date chosen $\\therefore$ this design cannot place the port-sector difference at $\\tau$, and the T640 result, matched by its own placebos, adds no discrimination}{@B@}']
CH = "% v7.100aq (2026-10-15, chat v1.0.24): p.45 overflow -- the Placebo-dates line of the FEM derivation split into six relation lines (one placebo date per line, repository files on the last); derivation box made breakable where it was a tcolorbox without the option."
def args2(s):
    """s starts at '\\dl{' or '\\dlw{'; return (macro, A, B, end_index) by brace matching."""
    m = re.match(r"\\(dlw?)\{", s); assert m, s[:30]; i = m.end(); out = []; start = i
    for _ in range(2):
        depth = 1; j = start
        while depth:
            c = s[j]; depth += (c == "{") - (c == "}"); j += 1
        out.append(s[start:j - 1]); assert s[j:j + 1] == "{" or len(out) == 2, s[j:j + 10]; start = j + 1
    return m.group(1), out[0], out[1], j
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100aq (2026-10-15" in t: sys.exit("already present -- nothing done")
    L = t.split("\n")
    ip = [k for k, l in enumerate(L) if "Placebo dates." in l and "placebo_tau" in l]; assert len(ip) == 1, ("Placebo line", ip)
    line = L[ip[0]]; s = line.lstrip(); indent = line[: len(line) - len(s)]
    macro, A, B, end = args2(s); tail = s[end:]
    assert "placebo_tau" in B or "placebo_tau" in A, "second argument lacks the repofile; inspect"
    new = [indent + x.replace("@B@", B if "placebo_tau" in B else "\\repofile{hh_placebo_tau.py}") for x in NEW]
    if macro == "dlw": new = [x.replace("\\dl{", "\\dlw{", 1) for x in new]
    new[-1] += tail
    L[ip[0]: ip[0] + 1] = new
    defs = [k for k, l in enumerate(L) if re.search(r"\\(?:new|New|renew)tcolorbox\*?\s*(?:\[[^\]]*\])?\s*\{derivation\}", l) or re.search(r"\\(?:new|renew)environment\{derivation\}", l)]
    made = 0
    for k in defs:
        if "tcolorbox" in L[k] and "breakable" not in L[k]:
            L[k] = re.sub(r"(\{derivation\}\s*(?:\[[^\]]*\]\s*)*\{)", r"\1breakable, ", L[k], count=1); made += 1
    ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CH); t2 = "\n".join(L)
    open(F, "w", encoding="utf-8", newline="\n").write(t2)
    print("after: ", len(t2), hashlib.sha1(t2.encode()).hexdigest()[:12], "| Placebo line L%d -> %d relation lines (%s); derivation definitions at %s, breakable added to %d; changelog after L%d" % (ip[0] + 1, len(new), macro, [d + 1 for d in defs] or "none found -- paste them", made, ich + 1))
    for k in defs: print("  def:", L[k][:160])
def selftest():
    global F; F = "_fx_v7100aq.tex"
    fx = ["% v7.100ap: z", r"\newtcolorbox{derivation}[2][]{enhanced, colback=white, title=#2, #1}",
          r"  \dl{Placebo dates. The same model is fitted \emph{to} the data {recorded} before the true opening, with $\tau'$. Placing it at 15~July 2025 reverses the sign.}{\repofile{hh_placebo_tau.py}; \repofile{met/hh_placebo_tau_v1.csv}} % trailing",
          "end"]
    open(F, "w", encoding="utf-8", newline="\n").write("\n".join(fx)); main(); L = open(F, encoding="utf-8").read().split("\n")
    assert L[1] == CH and "breakable, " in L[2] and L[3].startswith("  \\dl{\\textsc{Placebo dates.}") and L[8].endswith("}} % trailing") and "hh_placebo_tau.py" in L[8] and L[9] == "end", L
    for x in NEW: assert x.count("{") == x.count("}") and x.count("$") % 2 == 0, x[:40]
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
