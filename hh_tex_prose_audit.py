"""hh_tex_prose_audit.py v0.1 -- CEAR CS 8903, 2026-10-14 (chat v1.0.23). Two audits of hh_preliminary_analysis.tex, Section 8 by default.
(A) Wall-of-text audit, under the SIGNPOST rule: inside derivation panels every dl/dlw line is to be a relation -- math, logical connectives,
    stmt/tab/fig references and domain key phrases -- not a paragraph. For each dl/dlw line and each prose paragraph the script measures
    prose_words (words outside $...$, outside macro arguments that are references or paths, and not in the domain lexicon), math_chars
    (characters inside $...$ plus \\Rightarrow, \\wedge, \\therefore, \\vdash, \\le, \\ge and friends), verbs_adverbs (a lexicon of the English
    verbs/adverbs/adjectives the rule replaces: is/are/was/were/has/have/does/stays/moves/falls/rises/shows/finds/leaves/remains/holds,
    therefore/so/because/while/although/whether, every/only/also/still/now/then, and the -ly adverbs), and the ratio prose_words / (1 + math_chars).
    Lines with prose_words >= 40 or ratio >= 2 are flagged 'formalise'. Output met/tex_prose_audit_v1.csv, ranked.
(B) Overflow audit: a derivation environment and a dl/dlw line are unbreakable boxes. The script sums, per derivation, the estimated set
    length of its lines (characters of text after macros are stripped, at ~95 chars per line and ~52 lines per column-page at footnotesize,
    i.e. ~4,900 chars per page) and flags any derivation whose estimate exceeds 0.85 page as 'overflow risk', naming it by its title; it also
    flags single dl/dlw lines above 1,400 chars. No Overfull hbox appears for these in the log because the box leaves the page vertically.
Usage: python hh_tex_prose_audit.py [hh_preliminary_analysis.tex] [--all]   (default: Section 8 only)   | --selftest
"""
import re, sys, os
import pandas as pd
LEX_DOMAIN = set("""port sector receptor receptors kernel plume stability class classes window windows baseline weekday weekdays heavy count counts
dose terminal connector opening placebo bootstrap posterior prior likelihood bayes factor interval credible regime episode exceedance exceedances
mdl ppb pm2.5 so2 no2 fem frm t640 aqs ksav drakewell purpleair tempo tropomi kriging nugget sill range covariance semivariogram separability
anisotropy driscoll kraay bandwidth dlm mdm arc node parent parents discount gaussian lognormal poisson binomial gamma student wedge bearing
azimuth sector-conditional source apportionment inventory emission emissions stack mill truck trucks drayage gate queue turn-time dwell
residual residuals autocorrelation lag lags block blocks week weeks month months year years summer winter night dusk dawn day hour hours
brampton louisville grange parkway deloach i-516 sr21 sr25 us17 ogeecheeton woodville hudson tybee savannah garden city chatham""".split())
VERBS = set("""is are was were be been being has have had does do did stays stay moves move moved falls fall fell rises rise rose shows show showed
finds find found leaves leave left remains remain holds hold held keeps keep kept gives give gave takes take took puts put makes make made sits sit sat
lies lie lay carries carry carried reads read says say said means mean meant tells tell told reaches reach appears appear seems seem goes go went
comes come came returns return gains gain loses lose lost dates date dated attributes attribute matches match stands stand stood covers cover
therefore so because while although whether every only also still now then already yet rather exactly nearly roughly about almost quite very
same other another both either neither""".split())
MATH_TOKENS = ["\\Rightarrow", "\\Leftarrow", "\\wedge", "\\vee", "\\neg", "\\therefore", "\\vdash", "\\models", "\\le", "\\ge", "\\leq", "\\geq",
               "\\in", "\\forall", "\\exists", "\\perp", "\\to", "\\mapsto", "\\sum", "\\int", "\\frac", "\\Prob", "\\E", "\\Pr"]
REF_MACROS = r"\\(?:repofile|tabref|secref|stmtref|chkref|eqnref|remref|modref|ref|cite|label|tabback|figfile|textsc|dqed)\*?(?:\[[^\]]*\])?\{[^{}]*\}"
def strip_refs(s): return re.sub(REF_MACROS, " ", s)
def measure(line):
    body = line
    math = re.findall(r"\$[^$]*\$", body); math_chars = sum(len(m) for m in math) + sum(body.count(t) * 3 for t in MATH_TOKENS)
    text = re.sub(r"\$[^$]*\$", " ", strip_refs(body)); text = re.sub(r"\\[A-Za-z]+\*?", " ", text); text = re.sub(r"[{}\[\]~%&]", " ", text)
    words = [w.lower().strip(".,;:()'`\"-") for w in text.split()]; words = [w for w in words if w and not re.fullmatch(r"[\d.,:\-+/%]+", w)]
    prose = [w for w in words if w not in LEX_DOMAIN]; va = [w for w in words if w in VERBS or (w.endswith("ly") and len(w) > 4)]
    set_len = len(re.sub(r"\\[A-Za-z]+\*?|[{}]", "", body))
    return dict(words=len(words), prose_words=len(prose), math_chars=math_chars, verbs_adverbs=len(va), ratio=len(prose) / (1 + math_chars), set_chars=set_len,
                sample_verbs=" ".join(sorted(set(va))[:8]))
def audit(lines, start=0, end=None):
    end = len(lines) if end is None else end; rows = []; der = None; der_rows = []
    for i in range(start, end):
        l = lines[i]; s = l.strip()
        if s.startswith("\\begin{derivation}"):
            m = re.search(r"\\begin\{derivation\}\{([^}]*)\}", s); der = dict(title=(m.group(1) if m else "?"), start=i + 1, chars=0, n_lines=0); continue
        if s.startswith("\\end{derivation}") and der:
            der["end"] = i + 1; der["est_pages"] = der["chars"] / 4900.0; der_rows.append(der); der = None; continue
        kind = "dl" if s.startswith("\\dl{") else "dlw" if s.startswith("\\dlw{") else "prose" if (s and not s.startswith("%") and not s.startswith("\\") and len(s) > 120) else None
        if kind is None: continue
        m = measure(s); m.update(line=i + 1, kind=kind, derivation=der["title"] if der else "", head=re.sub(r"\\textsc\{([^}]*)\}", r"\1", s)[:70])
        m["flag"] = "formalise" if (kind in ("dl", "dlw") and (m["prose_words"] >= 40 or m["ratio"] >= 2.0)) else ("long-box" if kind in ("dl", "dlw") and m["set_chars"] > 1400 else "")
        rows.append(m)
        if der: der["chars"] += m["set_chars"]; der["n_lines"] += 1
    D = pd.DataFrame(der_rows)
    if len(D): D["flag"] = D.est_pages.apply(lambda p: "overflow risk" if p > 0.85 else "")
    return pd.DataFrame(rows), D
def section8_bounds(lines):
    s = next((i for i, l in enumerate(lines) if "\\section" in l and "What the Evidence Lets Us Say" in l), 0)
    e = next((i for i in range(s + 1, len(lines)) if lines[i].lstrip().startswith("\\section{")), len(lines)); return s, e
def main(path, whole=False):
    L = open(path, encoding="utf-8").read().replace("\r\n", "\n").split("\n"); s, e = (0, len(L)) if whole else section8_bounds(L)
    R, D = audit(L, s, e); os.makedirs("met", exist_ok=True)
    R.sort_values(["flag", "prose_words"], ascending=[True, False]).to_csv("met/tex_prose_audit_v1.csv", index=False); D.to_csv("met/tex_derivation_length_v1.csv", index=False)
    pd.set_option("display.width", 230); pd.set_option("display.max_colwidth", 70)
    print(f"range L{s + 1}--L{e} | {len(R)} measured lines ({(R.kind == 'dl').sum()} dl, {(R.kind == 'dlw').sum()} dlw, {(R.kind == 'prose').sum()} prose) | flagged formalise {(R.flag == 'formalise').sum()}, long-box {(R.flag == 'long-box').sum()}")
    print("\n== derivations by estimated length (pages at footnotesize column):"); print(D.sort_values("est_pages", ascending=False)[["title", "start", "end", "n_lines", "chars", "est_pages", "flag"]].round(2).to_string(index=False))
    print("\n== dl/dlw lines to formalise, worst first:"); F = R[R.flag == "formalise"].sort_values("prose_words", ascending=False)
    print(F[["line", "kind", "derivation", "prose_words", "math_chars", "verbs_adverbs", "ratio", "set_chars", "sample_verbs", "head"]].round(2).head(40).to_string(index=False))
def selftest():
    fx = ["\\section{8 What the Evidence Lets Us Say}", "\\begin{derivation}{Fixture panel}",
          "\\dl{$\\delta<0 \\wedge \\Prob(\\delta<0)\\ge0.98 \\Rightarrow$ \\stmtref{S9}}{\\tabref{tab:pool}}",
          "\\dlw{\\textsc{Reading.} " + "The counters are a graph that is still open and the opening leaves the arc exactly as it was, so the coupling moved the wrong way and remains undecidable while every other series stays flat. " * 4 + "}{\\repofile{met/x.csv}}",
          "\\end{derivation}", "\\section{9 Next}"]
    R, D = audit(fx, 0, len(fx)); assert len(R) == 2 and R.flag.tolist() == ["", "formalise"], R[["kind", "prose_words", "math_chars", "ratio", "flag"]]
    assert D.iloc[0].n_lines == 2 and D.iloc[0].title == "Fixture panel"; big = ["\\begin{derivation}{Big}"] + ["\\dl{" + "prose " * 300 + "}{x}"] * 4 + ["\\end{derivation}"]
    R2, D2 = audit(big, 0, len(big)); assert D2.iloc[0].flag == "overflow risk", D2
    print("selftest ok: relation line passes (prose %d, math %d); reading paragraph flagged (prose %d, verbs %d); four 1,800-char lines -> %.2f pages, overflow risk" % (R.prose_words[0], R.math_chars[0], R.prose_words[1], R.verbs_adverbs[1], D2.iloc[0].est_pages))
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest()
    else: main(next((a for a in sys.argv[1:] if a.endswith(".tex")), "hh_preliminary_analysis.tex"), whole="--all" in sys.argv)
