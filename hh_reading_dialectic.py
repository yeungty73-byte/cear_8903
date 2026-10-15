"""hh_reading_dialectic.py v0.1 -- CEAR CS 8903, 2026-10-14 (chat v1.0.23). Audit of every Reading paragraph (lines beginning \lead{Reading.})
under TL's rule: a Reading is not a flat exposition; it is a legal-brief period -- kernel (one subject, one verb, one asserted relation),
limbs in front of it as subordinate clauses, a payoff a later paragraph spends -- and, where the panel's lines already carry the facts,
the Reading unnests them into the one sentence the panel was for.
Measures per paragraph: n_sent; mean words per sentence; flat_share = share of sentences that begin with a determiner or a bare noun
phrase and run under 22 words with no subordinator (the "The X is Y." pattern); connectives = count of because/since/so that/therefore/
hence/while/although/whereas/which is why/=>/therefore-symbol; payoff = count of stmtref/tabref/secref/Fig refs in the final sentence;
pointer_tail = 1 if the last sentence is a figure/table pointer ("Figures N draw ..."), which is a list, not a kernel.
Flag "flat" when flat_share >= 0.5 and connectives <= 1; flag "no-kernel" when the final sentence has no connective and no payoff.
Output met/tex_reading_dialectic_v1.csv, ranked. Usage: python hh_reading_dialectic.py [tex] | --selftest
"""
import re, sys, os
import pandas as pd
SUB = r"\b(because|since|so that|therefore|hence|while|although|whereas|which is why|unless|insofar)\b|\\Rightarrow|\\therefore"
def sentences(p):
    p = re.sub(r"\$[^$]*\$", " M ", p); p = re.sub(r"\\[A-Za-z]+\*?(\[[^\]]*\])?\{[^{}]*\}", " R ", p); p = re.sub(r"\\[A-Za-z]+", " ", p); p = re.sub(r"[{}]", "", p)
    p = re.sub(r"---", " -- ", p); parts = re.split(r"(?<=[.;:])\s+(?=[A-Z\\])", p.strip()); return [s.strip() for s in parts if len(s.split()) >= 3]
def measure(par):
    S = sentences(par); n = len(S)
    if n == 0: return dict(n_sent=0)
    words = [len(s.split()) for s in S]; flat = 0; conn = 0
    for s, w in zip(S, words):
        has_sub = re.search(SUB, s, re.I) is not None; conn += len(re.findall(SUB, s, re.I))
        if (not has_sub) and w < 22 and re.match(r"^(The|This|That|These|Those|A|An|Its|Their|[A-Z][a-z]+ [a-z]+ (is|are|was|were|has|have|did|does))\b", s): flat += 1
    last = S[-1]; payoff = len(re.findall(r"\bR\b", last)) + len(re.findall(r"\bFig", last))
    pointer_tail = 1 if re.match(r"^(Figures?|Tables?)\b.*\b(draw|drawn|show|shows|give|gives)\b", last) else 0
    flat_share = flat / n; flags = []
    if flat_share >= 0.5 and conn <= 1: flags.append("flat")
    if re.search(SUB, last, re.I) is None and payoff == 0: flags.append("no-kernel")
    if pointer_tail: flags.append("pointer-tail")
    return dict(n_sent=n, mean_words=round(sum(words) / n, 1), flat_share=round(flat_share, 2), connectives=conn, payoff_refs_last=payoff, pointer_tail=pointer_tail, flag=";".join(flags), head=par[:80])
def main(path):
    L = open(path, encoding="utf-8").read().replace("\r\n", "\n").split("\n"); rows = []
    for i, l in enumerate(L):
        if l.lstrip().startswith("\\lead{Reading.}"):
            m = measure(l); m["line"] = i + 1; rows.append(m)
    D = pd.DataFrame(rows).sort_values(["flag", "flat_share"], ascending=[False, False]); os.makedirs("met", exist_ok=True); D.to_csv("met/tex_reading_dialectic_v1.csv", index=False)
    pd.set_option("display.width", 230); pd.set_option("display.max_colwidth", 60)
    print(f"{len(D)} Reading paragraphs | flat {(D.flag.str.contains('flat')).sum()} | no-kernel {(D.flag.str.contains('no-kernel')).sum()} | pointer-tail {D.pointer_tail.sum()}")
    print(D[["line", "n_sent", "mean_words", "flat_share", "connectives", "payoff_refs_last", "flag", "head"]].to_string(index=False))
def selftest():
    bad = ("\\lead{Reading.} The weather of the post-opening window is ordinary and its sector mix cannot move a receptor by more than a tenth of a microgram per cubic metre. "
           "The window mean did not change on sensors or on the regulatory instrument. The port-sector hours of 2026 read lower than those of 2025 on every instrument, and placebo opening dates in 2025 recover interactions of either sign, so the design cannot place the difference at the opening. "
           "The one-minute wind panel measures the turbulence variance the kernel misses. The regulatory network on the west side has contracted from three sites to one since 2012. Figures 16, 17 and 18 draw the two-year placebo grid, the L\\&A envelope with the SO$_2$ series, and the two-source test.")
    good = ("\\lead{Reading.} Because the weather of the post-opening window is ordinary and its sector mix can move no receptor by more than a tenth of a microgram per cubic metre, because the window mean did not change while the port-sector hours of 2026 read lower than those of 2025 on every instrument, and because placebo dates recover interactions of either sign, the design measures the comparison year and not the opening, so that the pre-opening window and the summer of 2024 are the instruments that decide which year is the odd one (\\tabref{tab:tadawin}).")
    b, g = measure(bad), measure(good)
    assert "flat" in b["flag"] and b["pointer_tail"] == 1, b
    assert b["flat_share"] >= 0.5 and g["flag"] == "" and g["connectives"] >= 3 and g["payoff_refs_last"] >= 1, (b, g)
    print("selftest ok: bad -> flat_share %.2f, connectives %d, flags %s | good -> connectives %d, payoff %d, flags '%s'" % (b["flat_share"], b["connectives"], b["flag"], g["connectives"], g["payoff_refs_last"], g["flag"]))
if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main(next((a for a in sys.argv[1:] if a.endswith(".tex")), "hh_preliminary_analysis.tex"))
