r"""patch_v7100av.py -- CEAR TeX v7.100au-intent -> v7.100av (2026-10-15, chat v1.0.24). Three repairs. (1) The paragraph that opens `Posture.' is not a
line-initial \lead (v7.100au's anchor found nothing); it is located by its Corburn quotation wherever it sits, its lead word becomes
`Positionality.' and its subject `an analyst', per the ruling of record, and it is recomposed as one period with the role as the wrapper and
the residents' instruments and co-production inside the modifiers; both citations and both references are harvested from the live span.
(2) L1534: the counters Reading was appended twice to one line (a patch applied twice); the duplicate is removed. (3) L282: `would close the
first two' -> `would decide the first two' (close-as-settle is on the banlist, AZ.2). Changelog. Refuses to run twice. Usage: python patch_v7100av.py [selftest]"""
import hashlib, re, sys
F = "hh_preliminary_analysis.tex"
CH = "% v7.100av (2026-10-15, chat v1.0.24): `Posture.' -> `Positionality.' and `an analyst' (ruling of record), the paragraph recomposed by the dialectic with cites/refs re-placed; duplicated counters Reading at the powermap line removed; `close' struck from the carrier Reading."
QUOTE1 = "increase the"; QUOTE2 = "iterative process"
def harvest(p):
    return re.findall(r"\\cite(?:\[[^\]]*\])?\{[^}]*\}", p), re.findall(r"\\(?:tabref|secref|ref|figref)\{[^}]*\}(?:\{[^}]*\})?", p)
def compose(lead_macro, cites, refs):
    c1 = cites[0]; c2 = cites[-1] if len(cites) > 1 else cites[0]
    adm = next((r for r in refs if "tab:adm" in r), "\\tabref{tab:adm}"); pend = next((r for r in refs if "pending" in r.lower() or "sec:next" in r), "")
    pend_txt = (" of " + pend) if pend else " of the pending-data section"
    return (lead_macro + "{Positionality.} Because the residents described where the trucks run, when they run and what the air smells of, and because three instruments of this study---the receptor placements, the storm mask and the perimeter-street request" + pend_txt + "---were built from those descriptions, an analyst's part here is the one Corburn reserves for the intermediary, who ``do[es] not speak for local people, but merely work[s] to increase the `standing' of what they have described'' " + c1 + ": " + adm + " is that standing stated in the instruments' terms, a list of which descriptions the measurements confirm, which they leave open and which they do not reach; and the iteration in which a description became a placement and a placement became a measurement is co-production in his sense, ``science and politics are interdependent, each drawing from the other in a dynamic iterative process'' " + c2 + ".")
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100av (2026-10-15" in t: sys.exit("already present -- nothing done")
    # (1) Positionality
    m = re.search(r"(\\[A-Za-z]+)\{Posture\.\}", t); assert m, "no {Posture.} lead found -- paste the line"
    start = m.start(); lead_macro = m.group(1)
    i2 = t.index(QUOTE2, start); mc = re.compile(r"\\cite(?:\[[^\]]*\])?\{[^}]*\}").search(t, i2); end = mc.end() if mc and mc.start() - i2 < 200 else t.index(".", i2) + 1
    if t[end:end + 1] == ".": end += 1
    old = t[start:end]; assert QUOTE1 in old and "standing" in old and len(old) < 2500, ("span", len(old))
    cites, refs = harvest(old); assert cites, "no \\cite in the span"
    new = compose(lead_macro, cites, refs); t = t[:start] + new + t[end:]
    # (2) duplicated counters Reading
    L = t.split("\n"); dup = [k for k, l in enumerate(L) if l.count("\\lead{Reading.} The counters form a graph") == 2]
    for k in dup:
        a = L[k]; j = a.index("\\lead{Reading.} The counters form a graph", 1); first, second = a[:j], a[j:]
        if first.strip() == second.strip(): L[k] = first.rstrip() if not second.endswith("\n") else first
        else: print("  L%d: two counters Readings differ (%d vs %d chars) -- kept the second" % (k + 1, len(first), len(second))); L[k] = second
    t = "\n".join(L)
    # (3) close -> decide
    A3 = "the two inputs that would close the first two"; n3 = t.count(A3); t = t.replace(A3, "the two inputs that would decide the first two")
    L = t.split("\n"); ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CH); t = "\n".join(L)
    open(F, "w", encoding="utf-8", newline="\n").write(t)
    print("after: ", len(t), hashlib.sha1(t.encode()).hexdigest()[:12], "| Positionality via %s (%d cites, %d refs); duplicate Reading lines removed: %s; `close' struck: %d; changelog after L%d" % (lead_macro, len(cites), len(refs), [k + 1 for k in dup], n3, ich + 1))
def selftest():
    global F; F = "_fx_v7100av.tex"
    post = "x \\lead{Posture.} The analyst's role here is the one Corburn reserves for the intermediary, who ``do[es] not speak for local people, but merely work[s] to increase the `standing' of what they have described'' \\cite[p.~220]{corburn2005}. The residents described where the trucks run; the perimeter-street request in \\secref{sec:next}{\\S9 Pending Data} came from them, and \\tabref{tab:adm} is the statement. That is co-production in his sense: ``science and politics are interdependent, each drawing from the other in a dynamic iterative process'' \\cite[p.~8]{corburn2005}. Next sentence stays."
    rd = "\\lead{Reading.} The counters form a graph whose x.\\lead{Reading.} The counters form a graph whose x."
    open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100au: z", post, rd, "the two inputs that would close the first two, a count", "end"]))
    main(); s = open(F, encoding="utf-8").read().split("\n")
    assert s[1] == CH and s[2].startswith("x \\lead{Positionality.} Because") and "an analyst's part" in s[2] and s[2].endswith("\\cite[p.~8]{corburn2005}. Next sentence stays.") and "\\secref{sec:next}" in s[2] and "\\tabref{tab:adm}" in s[2], s[2]
    assert s[3].count("\\lead{Reading.}") == 1 and "would decide the first two" in s[4] and s[2].count("{") == s[2].count("}"), s
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
