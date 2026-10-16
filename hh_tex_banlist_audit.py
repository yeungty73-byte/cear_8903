#!/usr/bin/env python
r"""hh_tex_banlist_audit.py v0.1 (2026-10-15, CEAR v1.0.25) -- every sentence of the prelim TeX holding a banned token, and every slash
that is not arithmetic, each with its line number and a context class, written in parts small enough to travel through the connector.
Banned tokens (word-bounded, case-insensitive; the rule since v1.0.24, now extended to `read'): read, reads, reading, readings, readable,
register, ledger, carry, carries, carried, close, closes, closed, closely, say, says, said, matter, matters, name, names, named.
Context classes for `read': INSTRUMENT (an analyser or sensor subject within 6 words: monitor, sensor, analyser, T640, PurpleAir, FEM,
gauge, instrument, cell, counter, station) -- justifiable but still listed; LEAD (a paragraph-lead token `Reading.'); IDIOM (`read as',
`is read', `reading rule', `reads as'); OTHER.  Slash classes: EXEMPT_PATH (inside a file path, URL, \cite, \ref, \label, \includegraphics,
a date or an O.C.G.A. section); EXEMPT_CELL (site/spec cell labels og|wv|hh|ty / none|ty|loo, declared in the Notation as labels, never
quotients); MATH_DIV (a slash inside $...$ or an equation body -- \frac wanted); UNIT (m/s, g/m^3, km/h, veh/h and the like); PROSE (and/or,
pre/post, A/B and every remaining case).  Comment lines (% ...) are skipped.  Outputs: met/tex_banlist_v1.csv (token, class, line, sentence),
met/tex_slash_v1.csv, met/tex_banlist_dump_v1.partK.md (<= 18 KB each, sorted by class then line), and a count table to stdout.
Usage: python hh_tex_banlist_audit.py [hh_preliminary_analysis.tex]"""
import re, sys, os, pandas as pd
BAN = ["read", "reads", "reading", "readings", "readable", "register", "registers", "ledger", "carry", "carries", "carried", "close", "closes", "closed", "closely",
       "say", "says", "said", "matter", "matters", "name", "names", "named"]
INSTR = re.compile(r"\b(monitor|sensor|analyser|analyzer|T640|PurpleAir|FEM|FRM|gauge|instrument|cell|counter|station|thermometer|anemometer)\b", re.I)
IDIOM = re.compile(r"\b(read|reads|is read|are read|was read|were read)\s+as\b|\breading rule\b|\bthe reading\b", re.I)
def sentences(line):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\\$(])", line); return [p for p in parts if p.strip()]
def ban_rows(L):
    rows = []; pat = re.compile(r"\b(" + "|".join(BAN) + r")\b", re.I)
    for i, line in enumerate(L, 1):
        if line.lstrip().startswith("%"): continue
        for s in sentences(line):
            for m in pat.finditer(s):
                tok = m.group(1).lower(); cls = "OTHER"
                if tok.startswith("read"):
                    if re.search(r"\bReading\.(\}|\s|$)", s) and m.start() < 12: cls = "LEAD"
                    elif IDIOM.search(s[max(0, m.start() - 12): m.end() + 6]): cls = "IDIOM"
                    elif INSTR.search(s[max(0, m.start() - 60): m.start()]): cls = "INSTRUMENT"
                rows.append(dict(token=tok, cls=cls, line=i, sentence=s.strip()[:600]))
    return pd.DataFrame(rows)
def slash_rows(L):
    rows = []
    exempt = re.compile(r"(\\(cite|ref|eqref|label|input|include|includegraphics|url|href|chkref|secref)\w*\{[^}]*\})|([\w\-.]+/[\w\-./]+\.(csv|py|pdf|png|md|tex|txt|json|gpkg))|(https?://\S+)|(\b\d{1,4}/\d{1,2}(/\d{2,4})?\b)|(\b\d+-\d+-\d+\([a-z]\)\(\d+\)(\([A-Z]\))?)|(met/|tools/|open_data/|tex_staged/|literature/|tada_raw/|text_lit/)[\w\-./]*")
    cell = re.compile(r"\b(og|wv|hh|ty|1002|T640)\s*/\s*(none|ty|loo|\\mathrm\{(none|ty|loo)\})", re.I)
    unit = re.compile(r"(m\s*/\s*s|g\s*/\s*m\^?\{?3|km\s*/\s*h|veh\s*/\s*h|trains?\s*/\s*d|per\s*/)", re.I)
    for i, line in enumerate(L, 1):
        if line.lstrip().startswith("%") or "/" not in line: continue
        masked = exempt.sub(lambda m: " " * len(m.group(0)), line)
        for m in re.finditer("/", masked):
            ctx = line[max(0, m.start() - 40): m.end() + 40]; near = line[max(0, m.start() - 12): m.end() + 12]
            if cell.search(near): cls = "EXEMPT_CELL"
            elif unit.search(near): cls = "UNIT"
            else:
                before = masked[:m.start()]; inmath = before.count("$") % 2 == 1 or bool(re.search(r"\\\[|\\begin\{(equation|align|aligned|gather)", before)) and not re.search(r"\\\]|\\end\{(equation|align|aligned|gather)", before)
                cls = "MATH_DIV" if inmath else "PROSE"
            rows.append(dict(cls=cls, line=i, context=ctx.strip()))
    return pd.DataFrame(rows)
def main(path):
    import sys as _s
    if not path.lower().endswith(".tex"): _s.exit("usage: python hh_tex_banlist_audit.py [file.tex] > stdout.txt")
    L = open(path, encoding="utf-8").read().split("\n"); B = ban_rows(L); S = slash_rows(L)
    B = B if len(B) else pd.DataFrame(columns=["token", "cls", "line", "sentence"]); S = S if len(S) else pd.DataFrame(columns=["cls", "line", "context"]);  # v0.1.1 guard os.makedirs("met", exist_ok=True)
    B.to_csv("met/tex_banlist_v1.csv", index=False); S.to_csv("met/tex_slash_v1.csv", index=False)
    print("banned tokens by token x class:"); print(B.pivot_table(index="token", columns="cls", values="line", aggfunc="count", fill_value=0).to_string() if len(B) else "none")
    print("slashes by class:"); print(S.cls.value_counts().to_string() if len(S) else "none")
    order = ["LEAD", "IDIOM", "OTHER", "INSTRUMENT"]; B["o"] = B.cls.map({c: k for k, c in enumerate(order)}).fillna(9)
    md = ["# tex banlist dump v1 -- banned tokens by class, then line\n"]
    for _, r in B.sort_values(["o", "token", "line"]).iterrows(): md.append(f"- L{r.line} [{r.token}/{r.cls}] {r.sentence}")
    md.append("\n# slashes outside arithmetic\n")
    for _, r in S[S.cls.isin(["PROSE", "MATH_DIV", "UNIT"])].sort_values(["cls", "line"]).iterrows(): md.append(f"- L{r.line} [{r.cls}] ...{r.context}...")
    parts, cur, k = [], [], 0
    for m in md:
        if sum(len(x) + 1 for x in cur) + len(m) > 18000: parts.append(cur); cur = []
        cur.append(m)
    parts.append(cur)
    for j, p in enumerate(parts, 1): open(f"met/tex_banlist_dump_v1.part{j}.md", "w", encoding="utf-8").write("\n".join(p))
    print(f"{len(B)} banned-token sentences, {len(S)} slashes -> met/tex_banlist_dump_v1.part1..{len(parts)}.md")
def selftest():
    L = [r"% comment with read and a/b", r"The monitor reads 3.2 and the reading rule is fixed. Reading.} A sentence we read as a step.",
         r"The cell og/loo gives $a/b$ with 5 m/s on 2025/07/15 and met/hh_x_v1.csv; and/or a close call; the ledger name.", r"Clean line."]
    B = ban_rows(L); S = slash_rows(L)
    assert set(B.cls) >= {"INSTRUMENT", "IDIOM", "LEAD"} and (B.token == "ledger").any() and (B.token == "close").any(), B
    assert set(S.cls) == {"EXEMPT_CELL", "MATH_DIV", "UNIT", "PROSE"} and len(S) == 4, S
    print("selftest ok:", B.cls.value_counts().to_dict(), S.cls.value_counts().to_dict())
if __name__ == "__main__": selftest() if (len(sys.argv) > 1 and sys.argv[1] == "--selftest") else main(sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex")
