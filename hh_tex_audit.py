# hh_tex_audit.py v0.1 -- 2026-10-23 CEAR v1.0.34 (turn 14). The manuscript audit that the thesis restructuring starts from. Reads hh_preliminary_analysis.tex and writes four tables:
#   met/tex_audit_outline_v1.csv   every \section, \subsection, \subsubsection and \begin{derivation}{...} with its line, so section 9 and every box can be addressed by number;
#   met/tex_audit_figures_v1.csv   every figure label, its file, the script that writes that file (grep over fig*.py, hh_figures*.py, hh_map.py for the file stem), and a caption-grammar
#                                  check: Object, Premise or Comparison, Rule, judgement, back-link (\secref, \tabref, \ref, \hyperref) each present or absent;
#   met/tex_audit_style_v1.csv     per paragraph of prose (outside math, derivation lines, captions and bibitems): banned tokens (register, close, ledger, carry, say, matter, name, read,
#                                  honest), be-verb + participle constructions (the noun-passive tic), adjacent plural-noun pairs (the count-noun tic), slashes outside \repofile,
#                                  \url, \href and \frac, and the word count; sorted so the worst paragraphs come first;
#   met/tex_audit_summary_v1.csv   the totals, with section 9's heading and the count of RITIS and GPA mentions (the limitation section's raw material).
# Rules written before the run: W1 a paragraph is a run of non-empty lines outside environments named derivation, figure, table, tabular, thebibliography and equation;
# W2 the passive test is a be-form (is are was were be been being) followed within two tokens by a word ending in -ed or -en, or an irregular participle from a short list;
# W3 the count-noun test is two adjacent tokens both ending in -s that are not in a stoplist of adjectives and verbs ending in -s (this, is, was, has, its, less, unless, across, thus,
# always, perhaps, towards, versus) -- it over-flags and is a reading aid, not a verdict; W4 nothing is edited: the tool reads and writes CSVs only.
# Usage: python hh_tex_audit.py [--tex hh_preliminary_analysis.tex]      python hh_tex_audit.py --selftest
import re, os, glob, argparse, numpy as np, pandas as pd
BANNED = ("register", "close", "ledger", "carry", "say", "matter", "name", "read", "honest")
IRREG = ("made", "built", "held", "set", "read", "shown", "taken", "given", "drawn", "written", "kept", "left", "found", "put", "run", "seen", "known", "done", "said", "thought", "brought", "bound", "cut", "hit", "led", "lost", "met", "paid", "sent", "sold", "told", "won", "spent", "lent", "fed", "bent", "dealt", "felt", "meant")
STOPS = {"this", "is", "was", "has", "its", "less", "unless", "across", "thus", "always", "perhaps", "towards", "versus", "does", "as", "us", "yes", "plus", "minus", "various", "previous", "obvious", "serious", "numerous", "continuous", "analysis", "basis", "hypothesis", "thesis", "focus", "status", "census", "bus", "gas", "class", "mass", "process", "excess", "access", "address", "progress", "regress", "success", "witness", "business", "series"}
ENV_SKIP = ("derivation", "figure", "figure*", "table", "table*", "tabular", "tabularx", "thebibliography", "equation", "align", "longtable")
def strip_math(s): return re.sub(r"\$[^$]*\$", " ", re.sub(r"\\\[.*?\\\]", " ", s, flags=re.S))
def slashes_outside(s):
    s2 = re.sub(r"\\(?:repofile|url|href|frac|path|texttt|lstinline)\{[^}]*\}(?:\{[^}]*\})?", " ", s); s2 = re.sub(r"\\[A-Za-z]+", " ", s2); s2 = re.sub(r"\d\s*/\s*\d", " ", s2)
    return len(re.findall(r"/", s2))
def passives(words):
    out = 0
    for i, w in enumerate(words):
        if w in ("is", "are", "was", "were", "be", "been", "being"):
            win = words[i + 1:i + 3]
            if any(x.endswith("ed") and len(x) > 4 or x in IRREG for x in win): out += 1
    return out
def count_noun_pairs(words):
    out = []
    for a, b in zip(words, words[1:]):
        if a.endswith("s") and b.endswith("s") and a not in STOPS and b not in STOPS and len(a) > 3 and len(b) > 3 and not a.endswith("ss") and not b.endswith("ss"): out.append(a + " " + b)
    return out
def paragraphs(lines):
    env = []; cur = []; start = None; out = []
    for i, ln in enumerate(lines, 1):
        b = re.match(r"\s*\\begin\{([^}]+)\}", ln); e = re.match(r"\s*\\end\{([^}]+)\}", ln)
        if b: env.append(b.group(1))
        inside = any(x in ENV_SKIP for x in env)
        if e and env and env[-1] == e.group(1): env.pop()
        skip = inside or b or e or ln.strip().startswith(("%", "\\section", "\\subsection", "\\subsubsection", "\\bibitem", "\\caption", "\\label", "\\dl{", "\\dgoal", "\\usepackage", "\\newcommand", "\\renewcommand", "\\def", "\\input", "\\include", "\\documentclass"))
        if ln.strip() and not skip:
            if start is None: start = i
            cur.append(ln.rstrip())
        else:
            if cur: out.append((start, " ".join(cur))); cur = []; start = None
    if cur: out.append((start, " ".join(cur)))
    return out
def audit(tex, scripts):
    lines = open(tex, encoding="utf-8", errors="ignore").read().replace("\r\n", "\n").split("\n")
    outline = [dict(line=i, kind=m.group(1), title=m.group(2)) for i, ln in enumerate(lines, 1) for m in [re.match(r"\s*\\(section|subsection|subsubsection)\*?\{(.*)\}", ln)] if m]
    outline += [dict(line=i, kind="derivation", title=m.group(1)) for i, ln in enumerate(lines, 1) for m in [re.search(r"\\begin\{derivation\}\{([^}]*)\}", ln)] if m]
    O = pd.DataFrame(sorted(outline, key=lambda d: d["line"]))
    txt = "\n".join(lines); figs = []
    for m in re.finditer(r"\\begin\{figure\*?\}(.*?)\\end\{figure\*?\}", txt, flags=re.S):
        blk = m.group(1); lab = re.search(r"\\label\{([^}]*)\}", blk); files = re.findall(r"\\(?:includegraphics|figfile)(?:\[[^\]]*\])?\{([^}]*)\}", blk); cap = re.search(r"\\caption(?:\[[^\]]*\])?\{(.*)\}", blk, flags=re.S)
        cap_t = cap.group(1) if cap else ""; stem = os.path.splitext(os.path.basename(files[0]))[0] if files else ""
        writers = [s for s in scripts if stem and stem in open(s, encoding="utf-8", errors="ignore").read()] if stem else []
        figs.append(dict(label=lab.group(1) if lab else "", file=";".join(files), writer=";".join(writers), has_object=bool(re.search(r"Object|\\textbf\{[^}]*\}|^\s*\([a-z]\)", cap_t)), has_premise_or_comparison=("Premise" in cap_t or "Comparison" in cap_t or "against" in cap_t), has_rule=("Rule" in cap_t or "rule" in cap_t), has_judgement=bool(re.search(r"\\Pr|supported|unresolved|verdict|Judgement", cap_t)), has_backlink=bool(re.search(r"\\(?:secref|tabref|ref|hyperref|figref)\b", cap_t)), caption_words=len(re.findall(r"[A-Za-z]{2,}", strip_math(cap_t)))))
    F = pd.DataFrame(figs)
    rows = []
    for start, p in paragraphs(lines):
        t = strip_math(p); words = re.findall(r"[A-Za-z][A-Za-z\-']*", t.lower()); low = " " + " ".join(words) + " "
        ban = {b: len(re.findall(r"\b" + b + r"\b", low)) for b in BANNED}; cn = count_noun_pairs(words)
        rows.append(dict(line=start, words=len(words), passives=passives(words), count_noun_pairs=len(cn), count_noun_examples=";".join(cn[:4]), slashes=slashes_outside(p), **{"ban_" + k: v for k, v in ban.items()}, ban_total=sum(ban.values()), head=t.strip()[:90]))
    S = pd.DataFrame(rows); S["score"] = S.passives * 2 + S.count_noun_pairs + S.ban_total * 3 + S.slashes * 3; S = S.sort_values(["score", "words"], ascending=False)
    sec = O[O.kind == "section"].reset_index(drop=True); s9 = sec.iloc[8].title if len(sec) >= 9 else ""
    summ = dict(sections=int((O.kind == "section").sum()), subsections=int((O.kind == "subsection").sum()), derivation_boxes=int((O.kind == "derivation").sum()), figures=len(F), figures_without_writer=int((F.writer == "").sum()) if len(F) else 0, captions_missing_backlink=int((~F.has_backlink).sum()) if len(F) else 0, prose_paragraphs=len(S), prose_words=int(S.words.sum()), passives=int(S.passives.sum()), count_noun_pairs=int(S.count_noun_pairs.sum()), banned_tokens=int(S.ban_total.sum()), slashes_outside=int(S.slashes.sum()), section9_title=s9, ritis_mentions=len(re.findall(r"RITIS|NPMRDS", txt)), gpa_mentions=len(re.findall(r"\bGPA\b|Georgia Ports", txt)))
    return O, F, S, pd.DataFrame([summ])
def run(a):
    scripts = sorted(set(glob.glob("fig*.py") + glob.glob("hh_figures*.py") + glob.glob("hh_map.py") + glob.glob("hh_fig*.py")))
    O, F, S, M = audit(a.tex, scripts); os.makedirs("met", exist_ok=True)
    O.to_csv("met/tex_audit_outline_v1.csv", index=False); F.to_csv("met/tex_audit_figures_v1.csv", index=False); S.to_csv("met/tex_audit_style_v1.csv", index=False); M.to_csv("met/tex_audit_summary_v1.csv", index=False)
    pd.set_option("display.width", 220); pd.set_option("display.max_colwidth", 70)
    print("[outline] sections and boxes:"); print(O[O.kind != "subsubsection"].to_string(index=False)); print("[figures] label, file, writer, caption grammar:"); print(F.to_string(index=False) if len(F) else "(none)")
    print("[style] the twelve worst prose paragraphs:"); print(S.head(12)[["line", "words", "passives", "count_noun_pairs", "ban_total", "slashes", "head"]].to_string(index=False)); print("[summary]"); print(M.T.to_string(header=False))
def selftest():
    import tempfile; d = tempfile.mkdtemp(); tex = os.path.join(d, "t.tex"); scr = os.path.join(d, "fig_demo.py"); open(scr, "w").write("# writes fig_demo.pdf\n")
    body = "\\section{One}\nThe effect was measured by the roads counts and it is read as a close carry.\n\nA second sentence with 3/4 of a slash and a path \\repofile{met/x.csv}.\n\n\\begin{derivation}{Box A}\n\\dl{\\textsc{Rule.} x\\dqed}{y}\n\\end{derivation}\n\\begin{figure}\\includegraphics{fig_demo.pdf}\\caption{Object: x. Premise: y. Rule: z. $\\Pr=0.9$, unresolved \\secref{sec:one}.}\\label{fig:demo}\\end{figure}\n" + "".join(f"\\section{{S{i}}}\nPlain active prose about trucks.\n\n" for i in range(2, 10)) + "\\section{Nine}\nRITIS and GPA requests.\n"
    open(tex, "w").write(body); cwd = os.getcwd(); os.chdir(d)
    try:
        O, F, S, M = audit(tex, [scr])
    finally: os.chdir(cwd)
    m = M.iloc[0]; s0 = S.sort_values("line").iloc[0]
    assert m.sections == 10 and m.derivation_boxes == 1 and m.figures == 1 and F.iloc[0].writer.endswith("fig_demo.py") and bool(F.iloc[0].has_backlink), (m, F)
    assert s0.passives >= 1 and s0.count_noun_pairs >= 1 and s0.ban_total >= 3 and s0.slashes == 0, s0.to_dict()
    assert S.sort_values("line").iloc[1].slashes == 0, "a digit/digit slash is arithmetic and must not be flagged"
    assert m.section9_title == "S9" and m.ritis_mentions == 1 and m.gpa_mentions == 1, m.to_dict()
    print(f"selftest passed: outline {m.sections} sections and {m.derivation_boxes} box; figure writer found and caption grammar read; planted paragraph scored passives {s0.passives}, count-noun pairs {s0.count_noun_pairs} ({s0.count_noun_examples}), banned {s0.ban_total}; arithmetic slash not flagged; section 9 located")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--tex", default="hh_preliminary_analysis.tex"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args(); selftest() if a.selftest else run(a)
