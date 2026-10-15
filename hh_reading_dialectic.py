r"""hh_reading_dialectic.py v0.2.3 (table rows excluded; flat by connectives per sentence; overlong spares a lone period) -- CEAR CS 8903, 2026-10-14 (chat v1.0.23). Audit of every Reading paragraph in the TeX under TL's rule:
a Reading is a legal-brief period -- kernel (one subject, one verb, one asserted relation), limbs in front of it as subordinate clauses,
a payoff a later paragraph spends -- and not a flat exposition. v0.2 over v0.1: raw docstring (the \l warning); Reading detection widened to
\lead{Reading...}, \paragraph{Reading...}, \textbf{Reading...}, bare "Reading." paragraphs, and dl/dlw lines carrying \textsc{Reading.};
"so" and "and so" counted as connectives; flat threshold 0.33 (a six-sentence Reading with two bare declaratives is flat enough);
"overlong" flag at mean words per sentence above 60 (a period is one sentence, not three run together); an LLM-speak lexicon audit per
Reading that prints each hit with its sentence so the dialectic (does the word serve a specific contextual purpose, or is it filler a
synonym or a restructuring would replace?) is done on the output, not from memory; and met/tex_readings_dump_v1.md, every Reading with its
line number in full, for the judgement pass that no metric replaces.
Lexicon (TL's ban list plus the common LLM markers): register, close/closes/closing (as verb of an argument), ledger, carry/carries,
say/says (attribution to a table or figure), matter/matters, name/names (as verb), shape (as noun of an argument), a priori, in other words,
importantly, crucially, notably, robust, nuanced, landscape, delve, underscore, highlight, leverage, holistic, testament, navigate, tapestry,
pivotal, seamless, comprehensive, multifaceted, at its core, it is worth noting, serves as, speaks to.
Output met/tex_reading_dialectic_v1.csv (one row per Reading), met/tex_reading_llmspeak_v1.csv (one row per hit), met/tex_readings_dump_v1.md.
Usage: python hh_reading_dialectic.py [tex] | --selftest
"""
import re, sys, os
import pandas as pd
SUB = r"\b(because|since|so that|therefore|hence|while|although|whereas|which is why|unless|insofar|and so|so)\b|\\Rightarrow|\\therefore"
LEX = [r"\bregisters?\b", r"\bclos(e|es|ing)\b(?! to)", r"\bledgers?\b", r"\bcarr(y|ies|ied)\b", r"\bsays?\b", r"\bmatters?\b", r"\bnames?\b(?= (the|a|an|it|its|this))",
       r"\bshape\b", r"\ba priori\b", r"\bin other words\b", r"\bimportantly\b", r"\bcrucially\b", r"\bnotably\b", r"\brobust\b", r"\bnuanced?\b", r"\blandscape\b",
       r"\bdelv(e|es|ing)\b", r"\bunderscor(e|es|ing)\b", r"\bhighlight(s|ing)?\b", r"\bleverag(e|es|ing)\b", r"\bholistic\b", r"\btestament\b", r"\bnavigat(e|es|ing)\b",
       r"\btapestry\b", r"\bpivotal\b", r"\bseamless(ly)?\b", r"\bcomprehensive\b", r"\bmultifaceted\b", r"\bat its core\b", r"\bit is worth noting\b", r"\bserves? as\b", r"\bspeaks? to\b"]
HEADS = (r"\lead{Reading", r"\paragraph{Reading", r"\textbf{Reading", "Reading.")
def is_reading(l):
    s = l.lstrip()
    if " & " in s and "\\\\" in s: return False
    return s.startswith(HEADS) or ((s.startswith(r"\dl{") or s.startswith(r"\dlw{")) and r"\textsc{Reading.}" in s)
def plain(p):
    p = re.sub(r"\$[^$]*\$", " M ", p); p = re.sub(r"\\[A-Za-z]+\*?(\[[^\]]*\])?\{[^{}]*\}", " R ", p); p = re.sub(r"\\[A-Za-z]+", " ", p); p = re.sub(r"[{}]", "", p)
    return re.sub(r"---", " -- ", p)
def sentences(p):
    parts = re.split(r"(?<=[.;:])\s+(?=[A-Z\\])", plain(p).strip()); return [s.strip() for s in parts if len(s.split()) >= 3]
def measure(par):
    S = sentences(par); n = len(S)
    if n == 0: return dict(n_sent=0)
    words = [len(s.split()) for s in S]; flat = 0; conn = 0
    for s, w in zip(S, words):
        s2 = re.sub(r"^(R|M)\s+", "", s); has_sub = re.search(SUB, s2, re.I) is not None; conn += len(re.findall(SUB, s2, re.I))
        if (not has_sub) and w < 22 and re.match(r"^(The|This|That|These|Those|A|An|Its|Their|[A-Z][a-z]+ [a-z]+ (is|are|was|were|has|have|did|does))\b", s2): flat += 1
    last = S[-1]; payoff = len(re.findall(r"\bR\b", last)) + len(re.findall(r"\bFig", last))
    pointer_tail = 1 if re.match(r"^(Figures?|Tables?)\b.*\b(draw|drawn|show|shows|give|gives)\b", last) else 0
    flat_share = flat / n; mean_w = sum(words) / n; flags = []
    if flat_share >= 0.33 and conn / n <= 0.34: flags.append("flat")
    if re.search(SUB, last, re.I) is None and payoff == 0: flags.append("no-kernel")
    if pointer_tail: flags.append("pointer-tail")
    if (n >= 2 and mean_w > 60) or (n == 1 and words[0] > 110): flags.append("overlong")
    text = plain(par); hits = []
    for pat in LEX:
        for m in re.finditer(pat, text, re.I):
            sent = next((s for s in S if m.group(0).lower() in s.lower()), text[max(0, m.start() - 60):m.end() + 60])
            hits.append(dict(term=m.group(0), sentence=sent[:160]))
    return dict(n_sent=n, mean_words=round(mean_w, 1), flat_share=round(flat_share, 2), connectives=conn, payoff_refs_last=payoff, pointer_tail=pointer_tail,
                llm_hits=len(hits), flag=";".join(flags), head=par[:80], _hits=hits)
def main(path):
    L = open(path, encoding="utf-8").read().replace("\r\n", "\n").split("\n"); rows = []; hits = []; dump = ["# Reading paragraphs, hh_preliminary_analysis.tex (hh_reading_dialectic.py v0.2)\n"]
    for i, l in enumerate(L):
        if is_reading(l):
            m = measure(l); m["line"] = i + 1
            for h in m.pop("_hits"): hits.append(dict(line=i + 1, **h))
            rows.append(m); dump.append(f"## L{i + 1}  [{m['flag'] or 'ok'}; {m['n_sent']} sent, {m['mean_words']} w/sent, llm_hits {m['llm_hits']}]\n\n{l}\n")
    D = pd.DataFrame(rows).sort_values(["flag", "mean_words"], ascending=[False, False]); os.makedirs("met", exist_ok=True)
    D.to_csv("met/tex_reading_dialectic_v1.csv", index=False); pd.DataFrame(hits).to_csv("met/tex_reading_llmspeak_v1.csv", index=False)
    open("met/tex_readings_dump_v1.md", "w", encoding="utf-8", newline="\n").write("\n".join(dump))
    pd.set_option("display.width", 230); pd.set_option("display.max_colwidth", 60)
    print(f"{len(D)} Reading paragraphs | flat {(D.flag.str.contains('flat')).sum()} | no-kernel {(D.flag.str.contains('no-kernel')).sum()} | pointer-tail {int(D.pointer_tail.sum())} | overlong {(D.flag.str.contains('overlong')).sum()} | llm-speak hits {len(hits)}")
    print(D[["line", "n_sent", "mean_words", "flat_share", "connectives", "payoff_refs_last", "llm_hits", "flag", "head"]].to_string(index=False))
    if hits:
        print("\n== LLM-speak hits (term | line | sentence):"); H = pd.DataFrame(hits); pd.set_option("display.max_colwidth", 120)
        print(H[["term", "line", "sentence"]].to_string(index=False))
    print("\nwrote met/tex_readings_dump_v1.md -- attach it for the judgement pass")
def selftest():
    bad = (r"\lead{Reading.} The weather of the post-opening window is ordinary and its sector mix cannot move a receptor by more than a tenth of a microgram per cubic metre. "
           r"The window mean did not change on sensors or on the regulatory instrument. The port-sector hours of 2026 read lower than those of 2025 on every instrument, and placebo opening dates in 2025 recover interactions of either sign. "
           r"The one-minute wind panel measures the turbulence variance the kernel misses. Importantly, the regulatory network on the west side has contracted from three sites to one since 2012; the record carries that. Figures 16, 17 and 18 draw the two-year placebo grid, the L\&A envelope with the SO$_2$ series, and the two-source test.")
    good = (r"\lead{Reading.} Because the weather of the post-opening window is ordinary and its sector mix can move no receptor by more than a tenth of a microgram per cubic metre, because the window mean did not change while the port-sector hours of 2026 read lower than those of 2025 on every instrument, and because placebo dates recover interactions of either sign, the design measures the comparison year and not the opening, so that the pre-opening window and the summer of 2024 are the instruments that decide which year is the odd one (\tabref{tab:tadawin}).")
    b, g = measure(bad), measure(good)
    assert "flat" in b["flag"] and b["pointer_tail"] == 1 and b["llm_hits"] >= 2, b
    assert g["flag"] == "" and g["connectives"] >= 3 and g["payoff_refs_last"] >= 1 and g["llm_hits"] == 0, g
    assert is_reading(r"\dl{\textsc{Reading.} x}{y}") and is_reading(r"\paragraph{Reading.} x") and not is_reading(r"\dl{\textsc{Note.} x}{y}")
    print("selftest ok: bad -> flat_share %.2f, connectives %d, llm hits %d (%s), flags %s | good -> connectives %d, payoff %d, flags '%s'"
          % (b["flat_share"], b["connectives"], b["llm_hits"], ", ".join(h["term"] for h in b["_hits"]), b["flag"], g["connectives"], g["payoff_refs_last"], g["flag"]))
if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main(next((a for a in sys.argv[1:] if a.endswith(".tex")), "hh_preliminary_analysis.tex"))
