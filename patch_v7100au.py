r"""patch_v7100au.py -- CEAR TeX v7.100at -> v7.100au (2026-10-15, chat v1.0.24). The `Posture.' paragraph recomposed by the dialectic:
purpose = the analyst's role and the status of tab:adm; exposition = three instruments came from the residents' descriptions; sentiment =
co-production. Recomposed as one because/because/colon period with the purpose as the wrapper and the exposition inside modifiers; every
\cite and \ref of the live paragraph is harvested and re-placed, so no key or page is retyped. Changelog. Refuses to run twice. Usage: python patch_v7100au.py [selftest]"""
import hashlib, re, sys
F = "hh_preliminary_analysis.tex"
CH = "% v7.100au (2026-10-15, chat v1.0.24): `Posture.' paragraph recomposed (dialectic pass: wrapper sentence = the intermediary role and tab:adm as standing; residents' three instruments and co-production as modifiers); cites and refs re-placed from the live text."
def harvest(p):
    cites = re.findall(r"\\cite(?:\[[^\]]*\])?\{[^}]*\}", p); refs = re.findall(r"\\(?:tabref|secref|ref|figref)\{[^}]*\}(?:\{[^}]*\})?", p)
    return cites, refs
def compose(cites, refs):
    c1 = cites[0]; c2 = cites[-1] if len(cites) > 1 else cites[0]
    adm = next((r for r in refs if "tab:adm" in r), "\\tabref{tab:adm}"); pend = next((r for r in refs if "pending" in r.lower() or "sec:next" in r), "")
    pend_txt = (" of " + pend) if pend else " of the pending-data section"
    return ("\\lead{Posture.} Because the residents described where the trucks run, when they run and what the air smells of, and because three instruments of this study---the receptor placements, the storm mask and the perimeter-street request" + pend_txt + "---were built from those descriptions, the analyst's part is the one Corburn reserves for the intermediary, who ``do[es] not speak for local people, but merely work[s] to increase the `standing' of what they have described'' " + c1 + ": " + adm + " is that standing stated in the instruments' terms, a list of which descriptions the measurements confirm, which they leave open and which they do not reach; and the iteration in which a description became a placement and a placement became a measurement is co-production in his sense, ``science and politics are interdependent, each drawing from the other in a dynamic iterative process'' " + c2 + ".")
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100au (2026-10-15" in t: sys.exit("already present -- nothing done")
    L = t.split("\n"); ip = [k for k, l in enumerate(L) if l.lstrip().startswith("\\lead{Posture.}")]; assert len(ip) == 1, ("Posture anchor", ip)
    old = L[ip[0]]; cites, refs = harvest(old); assert cites, "no \\cite in the Posture paragraph -- inspect"
    assert "standing" in old and "interdependent" in old, "paragraph is not the one quoted -- inspect"
    new = compose(cites, refs); L[ip[0]] = old[: len(old) - len(old.lstrip())] + new
    ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CH); t = "\n".join(L)
    open(F, "w", encoding="utf-8", newline="\n").write(t)
    print("after: ", len(t), hashlib.sha1(t.encode()).hexdigest()[:12], "| Posture L%d recomposed (%d cites, %d refs re-placed: %s); changelog after L%d" % (ip[0] + 1, len(cites), len(refs), refs, ich + 1))
def selftest():
    global F; F = "_fx_v7100au.tex"
    old = "\\lead{Posture.} The analyst's role here is the one Corburn reserves for the intermediary, who ``do[es] not speak for local people, but merely work[s] to increase the `standing' of what they have described'' \\cite[p.~220]{corburn2005}. The residents described where the trucks run, when, and what they smell; the receptor placements, the storm mask and the perimeter-street request in \\secref{sec:next}{\\S9 Pending Data} came from them, and \\tabref{tab:adm} is the analyst's statement. That is co-production in his sense: ``science and politics are interdependent, each drawing from the other in a dynamic iterative process'' \\cite[p.~8]{corburn2005}."
    open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100at: z", old, "end"])); main(); s = open(F, encoding="utf-8").read().split("\n")
    assert s[1] == CH and s[2].startswith("\\lead{Posture.} Because") and "\\cite[p.~220]{corburn2005}:" in s[2] and s[2].endswith("\\cite[p.~8]{corburn2005}.") and "\\tabref{tab:adm}" in s[2] and "\\secref{sec:next}" in s[2], s[2]
    assert s[2].count("{") == s[2].count("}"); import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
