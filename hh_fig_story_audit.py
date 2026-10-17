#!/usr/bin/env python
r"""hh_fig_story_audit.py v0.1 (2026-10-17, CEAR v1.0.28) -- figure story audit and private-speech audit.
A figure states its argument iff its caption carries the four SIGNPOST roles and its script carries the same roles:
  Object (what is drawn) ; Rule (the decision criterion, written before the run) ; Status (the verdict the marks show) ;
  back-link (\tabback, \figback or \hyperref to the text that uses it).  Comparison (old beside new) is checked where a
  method was replaced.
Private speech := tokens that point outside the manuscript: METHOD_NOTES, READING_NOTES, assumption register, CHECKPOINT,
  notes-letter references (e.g. 'DM s.3', 'DO 3'), script version tags in prose (v0.3). Each hit is translated into an
  internal anchor (\ref to a panel, table or section). Candidates only: e.g. CR1 (cluster-robust) also matches; review by eye.
Outputs: met/fig_story_audit_v1.csv (one row per float), met/fig_script_audit_v1.csv (figure scripts),
         tex_staged/fig_story_v1.md (each caption with its flags, worst first), tex_staged/private_speech_v1.md.
Usage: python hh_fig_story_audit.py [--tex hh_preliminary_analysis.tex] | --selftest"""
import argparse, glob, os, re, sys
import pandas as pd
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
BAN = r"\b(register\w*|close[sd]?|closing|ledger\w*|carr(?:y|ies|ied|ying)|say(?:s|ing)?|said|matter\w*|name[sd]?|naming|read(?:s|ing)?|surviv\w*)\b"
PRIV = r"METHOD[\\_ ]*NOTES|READING[\\_ ]*NOTES|assumption[\\_ ]*register|CHECKPOINT|\b(?:D[A-Z]|C[A-Z]|B[A-Z])\s*(?:s\.\s*)?\d\b|\bD[A-Z]\s+s\.\d|\bv\d+\.\d+(?:\.\d+)?\b"
ROLES = {"object": r"\\textsc\{Object|Object\.", "rule": r"\\textsc\{Rule|Rule\b|:\\Longleftrightarrow|:<=>", "status": r"\\textsc\{Status|Status\.",
         "backlink": r"\\tabback|\\figback|\\hyperref|\\secref", "comparison": r"\(old\)|\(new\)|old method|new method|beside|\\textsc\{Comparison"}
def match_brace(t, i):
    d = 0
    for j in range(i, len(t)):
        if t[j] == "{" and t[j - 1] != "\\": d += 1
        elif t[j] == "}" and t[j - 1] != "\\":
            d -= 1
            if d == 0: return j
    return len(t) - 1
def floats(t):
    out = []
    for m in re.finditer(r"\\begin\{(figure\*?|table\*?)\}", t):
        kind = m.group(1); e = t.find(r"\end{%s}" % kind, m.end()); env = t[m.start():e]
        lab = re.search(r"\\label\{([^}]+)\}", env); inc = re.search(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", env)
        c = env.find(r"\caption{"); cap = env[c + 8: match_brace(env, c + 8) + 1][1:-1] if c >= 0 else ""
        line = t.count("\n", 0, m.start()) + 1
        plain = re.sub(r"\$.*?\$", " ", cap); plain = re.sub(r"\\[A-Za-z]+\*?", " ", plain); words = len(re.findall(r"[A-Za-z]{2,}", plain))
        row = dict(line=line, kind=kind.rstrip("*"), label=lab.group(1) if lab else "", file=inc.group(1) if inc else "", words=words,
                   banned=";".join(sorted(set(x.lower() for x in re.findall(BAN, plain, re.I)))), private=";".join(sorted(set(re.findall(PRIV, cap)))),
                   **{f"has_{k}": bool(re.search(v, cap)) for k, v in ROLES.items()}, caption=cap)
        row["missing"] = ",".join(k for k in ("object", "rule", "status", "backlink") if not row[f"has_{k}"])
        row["score"] = 4 - len([x for x in row["missing"].split(",") if x]) - (1 if row["banned"] else 0) - (1 if row["private"] else 0) - (words > 120)
        out.append(row)
    return pd.DataFrame(out)
def scripts():
    rows = []
    for f in sorted(set(glob.glob("hh_fig*.py") + glob.glob("hh_figures*.py") + glob.glob("fig_*.py") + ["hh_map.py", "hh_style.py"])):
        if not os.path.exists(f): continue
        s = open(f, encoding="utf-8", errors="replace").read(); doc = re.search(r'"""(.*?)"""', s, re.S); d = doc.group(1) if doc else ""
        outs = sorted(set(re.findall(r"""["']((?:fig|basemap)[\w\-]*\.(?:pdf|png))["']""", s)))
        rows.append(dict(script=f, outputs=";".join(outs), doc_object=bool(re.search(r"Object|draws?|panel", d, re.I)),
                         doc_rule=bool(re.search(r"Rule|:<=>|verdict|decides", d, re.I)), doc_oldnew=bool(re.search(r"old|beside|v0\.\d.*v0\.\d", d, re.I)),
                         palette=("hh_palette_v2" if "hh_palette_v2" in s else "hh_style" if "hh_style" in s else "own"), audit=("audit(" in s)))
    return pd.DataFrame(rows)
def private_lines(t):
    return [(i, l.strip()) for i, l in enumerate(t.splitlines(), 1) if re.search(PRIV, l) and not l.lstrip().startswith("%")]
def run(tex):
    t = open(tex, encoding="utf-8", errors="replace").read(); Fl = floats(t); S = scripts(); P = private_lines(t)
    os.makedirs("met", exist_ok=True); os.makedirs("tex_staged", exist_ok=True)
    Fl.drop(columns="caption").to_csv("met/fig_story_audit_v1.csv", index=False); S.to_csv("met/fig_script_audit_v1.csv", index=False)
    with open("tex_staged/fig_story_v1.md", "w", encoding="utf-8") as f:
        for r in Fl.sort_values("score").itertuples():
            f.write(f"## L{r.line} {r.label} [{r.kind}] file={r.file} words={r.words} score={r.score}\nmissing: {r.missing or 'none'} | banned: {r.banned or 'none'} | private: {r.private or 'none'}\n\n```tex\n{r.caption}\n```\n\n")
    with open("tex_staged/private_speech_v1.md", "w", encoding="utf-8") as f:
        f.write(f"# Private-speech lines: {len(P)}\n\n"); [f.write(f"- L{i}: `{l[:400]}`\n") for i, l in P]
    pd.set_option("display.width", 220)
    print(Fl[["line", "label", "file", "words", "missing", "banned", "private", "score"]].sort_values("score").to_string(index=False))
    print(S.to_string(index=False)); print(f"private-speech lines in the TeX: {len(P)}")
def selftest():
    fx = (r"\begin{figure}\includegraphics{fig_a.pdf}\caption{Two hypotheses, each with the bar that decides it; see METHOD\_NOTES DM s.3 (v0.3).}\label{fig:a}\end{figure}" "\n"
          r"\begin{figure*}\includegraphics[width=1\linewidth]{fig_b.pdf}\caption{\textsc{Object.} x. \textsc{Rule.} $A:\Longleftrightarrow B$. \textsc{Status.} y. \tabback{sec:s}{S}}\label{fig:b}\end{figure*}" "\n")
    D = floats(fx).set_index("label")
    assert D.loc["fig:a", "missing"] == "object,rule,status,backlink" and "METHOD" in D.loc["fig:a", "private"] and "v0.3" in D.loc["fig:a", "private"], D.loc["fig:a"]
    assert D.loc["fig:b", "missing"] == "" and D.loc["fig:b", "private"] == "", D.loc["fig:b"]
    assert len(private_lines(fx)) == 1
    print("selftest ok: role-less caption flagged (4 roles missing, private speech METHOD_NOTES and v0.3); SIGNPOST caption passes")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--tex", default="hh_preliminary_analysis.tex"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    selftest() if a.selftest else run(a.tex)
