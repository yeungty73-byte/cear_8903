#!/usr/bin/env python
r"""hh_wall_scaffold.py v0.1 -- CEAR 8903 (2026-10-17)
Locates prose walls in the TeX and writes, for each, the original text beside a sentential-logic
scaffold, so the rewrite into derivation-box form is done against the exact source lines.
  prose_words(l) := words of l outside $..$, \(..\), \[..\] and \commands
  wall(l)       :<=> prose_words(l) >= W   (default W = 45)
Scaffold map (applied clause-wise, never inside math):
  because|since|as shown by -> "$\Leftarrow$"     therefore|so|hence|thus|which means -> "$\Rightarrow$"
  but|whereas|while|although -> "$\wedge$ (contrast)"   if ... then -> "[P] $\Rightarrow$ Q"
  and (between clauses)     -> "$\wedge$"          or (between clauses) -> "$\vee$"
Banned tokens (SKILL D7 list + 'survive'): flagged with line and form.
Usage:
  python hh_wall_scaffold.py --selftest
  python hh_wall_scaffold.py hh_preliminary_analysis.tex --W 45 --top 40   -> tex_staged/walls_v1.md, met/walls_v1.csv
"""
import argparse, os, re, sys
import pandas as pd
BAN = r"\b(register\w*|close[sd]?|closing|ledger\w*|carr(?:y|ies|ied|ying)|say(?:s|ing)?|said|matter\w*|name[sd]?|naming|read(?:s|ing)?|survive\w*|surviv\w*)\b"
MATH = re.compile(r"\$\$.*?\$\$|\$.*?\$|\\\(.*?\\\)|\\\[.*?\\\]", re.S)
CMD = re.compile(r"\\[A-Za-z@]+\*?(\[[^\]]*\])?")
TITLE = re.compile(r"title\s*=\s*\{(.+?)\}\s*[,\]]|\\begin\{derivation\}\{(.+?)\}|\\(?:sub)*section\*?\{(.+?)\}")

def prose(l):
    t = MATH.sub(" ", l); t = re.sub(r"\\(?:ref|eqref|cite\w*|label|tabref|chkref|modref|arefmark|stmtref|Dref|Dax)\{[^}]*\}", " ", t)
    t = CMD.sub(" ", t); t = re.sub(r"[{}~\\]", " ", t)
    return re.findall(r"[A-Za-z][A-Za-z\-']+", t)

RULES = [(r"\b(because|since|as shown by)\b", r"$\\Leftarrow$"), (r"\b(therefore|hence|thus|which means|so that|so)\b", r"$\\Rightarrow$"),
         (r"\b(but|whereas|while|although)\b", r"$\\wedge$ (contrast)"), (r",?\s+and\s+(?=[a-z]+\s+(?:is|are|was|were|has|have|does|do|falls|rises|stays|holds|moves|returns))", r" $\\wedge$ "),
         (r",?\s+or\s+(?=[a-z]+\s+(?:is|are|was|were|has|have))", r" $\\vee$ ")]

def scaffold(line):
    out = []; body = line
    for k, sent in enumerate([s for s in re.split(r"(?<=[\.;])\s+(?=[A-Z\\$(])", body) if s.strip()], 1):
        pieces = []; last = 0
        for m in MATH.finditer(sent):
            pieces.append(("t", sent[last:m.start()])); pieces.append(("m", m.group())); last = m.end()
        pieces.append(("t", sent[last:]))
        s2 = ""
        for kind, p in pieces:
            if kind == "t":
                for pat, rep in RULES:
                    p = re.sub(pat, rep, p, flags=re.I)
                p = re.sub(r"\bif\b(.+?),\s*then\b", r"[\1] $\\Rightarrow$", p, flags=re.I)
            s2 += p
        out.append(f"(P{k}) {s2.strip()}")
    return out

def audit(lines, W=45):
    rows, title = [], ""
    for i, l in enumerate(lines, 1):
        m = TITLE.search(l)
        if m:
            title = next(g for g in m.groups() if g)[:90]
        if l.lstrip().startswith("%"):
            continue
        w = prose(l)
        if len(w) >= W:
            bans = sorted(set(x.lower() for x in re.findall(BAN, MATH.sub(" ", l), flags=re.I)))
            kind = "dlw" if "\\dlw{" in l else "dl" if "\\dl{" in l else "caption" if "\\caption" in l else "prose"
            rows.append(dict(line=i, kind=kind, prose_words=len(w), title=title, banned=";".join(bans), text=l.rstrip("\n")))
    return pd.DataFrame(rows, columns=["line", "kind", "prose_words", "title", "banned", "text"])

def write(df, top, path_md="tex_staged/walls_v1.md"):
    os.makedirs("tex_staged", exist_ok=True); os.makedirs("met", exist_ok=True)
    df = df.sort_values("prose_words", ascending=False).head(top)
    df.drop(columns="text").to_csv("met/walls_v1.csv", index=False)
    with open(path_md, "w", encoding="utf-8") as f:
        f.write("# Prose walls, worst first (hh_wall_scaffold v0.1)\n\n")
        for r in df.itertuples():
            f.write(f"## L{r.line} [{r.kind}] {r.prose_words} words -- {r.title}\nbanned: {r.banned or 'none'}\n\n```tex\n{r.text}\n```\n\nscaffold:\n```tex\n")
            f.write("\n".join(scaffold(r.text)) + "\n```\n\n")
    print(f"walls {len(df)} written; worst L{df.line.iloc[0] if len(df) else '-'}; banned-token lines {int((df.banned != '').sum())}")
    print(df[["line", "kind", "prose_words", "banned", "title"]].to_string(index=False))

def selftest():
    L = ["\\begin{derivation}{Foundation: does counted traffic coincide}",
         "\\dl{Status. Refuted at the counted stations because the dose slope $T_1$ stays inside zero, and the contrast is negative, so the foundation holds only as timing; we say this carries over to the night hours, which means the cone result survives the weight while the reading of hh is unchanged and the record is closed for now and every other cell returns none.}",
         "\\dl{Oath 1. $X_{s,t}=\\sum_j q_j w_j$.}"]
    df = audit(L, W=30)
    assert len(df) == 1 and df.line.iloc[0] == 2, df
    b = df.banned.iloc[0]
    for t in ("say", "carries", "survives", "reading", "closed"):
        assert t in b, b
    sc = "\n".join(scaffold(L[1]))
    assert "\\Leftarrow" in sc and "\\Rightarrow" in sc and "$T_1$" in sc, sc
    assert df.title.iloc[0].startswith("Foundation"), df.title
    print("selftest ok: wall found at L2 under its panel title; banned forms flagged (" + b + "); math kept intact; connectives mapped")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("tex", nargs="?"); ap.add_argument("--W", type=int, default=45)
    ap.add_argument("--top", type=int, default=40); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest or not a.tex:
        selftest(); sys.exit()
    lines = open(a.tex, encoding="utf-8", errors="replace").read().splitlines()
    write(audit(lines, a.W), a.top)
