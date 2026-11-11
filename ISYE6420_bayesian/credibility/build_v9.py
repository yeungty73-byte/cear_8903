"""build_v9.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v9.tex from credibility_report_v8.tex:
(1) wall time as measured locally; (2) Buhlmann-Straub restriction to linear estimators cited at source; (3) defined terms M1, M2, M3, S96 and OMPS
get a coloured anchor where they are defined and a coloured link back wherever they recur in running text. Writes nothing unless every check passes."""
import io, os, re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
tex = io.open(os.path.join(d, "credibility_report_v8.tex"), encoding="utf-8").read().replace("\r\n", "\n")
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
if len(tex) < 53000 or tex.count("\\bibitem{") != 28 or "\\Mref" in tex: stop("credibility_report_v8.tex is not the expected v8 source")
pairs = [
("the wall time is 16 to 19 seconds per model on one core.", "the wall time is about 23 seconds per model on one core of a laptop."),
("treats the estimate as a known constant \\cite{bs1970}, \\cite[\\S4.8]{bg2005};",
 "treats the estimate as a known constant, having confined itself from the outset to estimators that are linear in the observations \\cite[p.~116]{bs1970}, \\cite[\\S4.8]{bg2005};"),
("&\\text{M1: }V(m)=m", "&\\text{\\Mdef{M1}: }V(m)=m"),
("&\\text{M2: }V(m)=m+", "&\\text{\\Mdef{M2}: }V(m)=m+"),
("&\\text{M3: }V(m)=(1+\\delta)m", "&\\text{\\Mdef{M3}: }V(m)=(1+\\delta)m"),
("which I label S96, is", "which I label \\Mdef{S96}, is"),
("OMPS denotes $", "\\Mdef{OMPS} denotes $"),
("\\begin{document}", "\\DeclareRobustCommand{\\Mdef}[1]{\\hypertarget{term:#1}{\\textcolor{bbgolddark}{\\textbf{#1}}}}\n\\DeclareRobustCommand{\\Mref}[1]{\\hyperlink{term:#1}{\\textcolor{bbgolddark}{#1}}}\n\\begin{document}")]
for old, new in pairs:
    if tex.count(old) != 1: stop("anchor found %d times: %r" % (tex.count(old), old[:60]))
    tex = tex.replace(old, new)
a, b = "\\clearpage\\twocolumn", "\\FloatBarrier\\markright{References}"
if tex.count(a) != 1 or tex.count(b) != 1: stop("body markers not found exactly once")
i, j = tex.index(a) + len(a), tex.index(b); body = tex[i:j]
skip = re.compile(r"(\$[^$]*\$|\\\[.*?\\\]|\\begin\{(equation|align|aligned)\*?\}.*?\\end\{\2\*?\}"
                  r"|\\(?:label|ref\*?|cite|hyperlink|hypertarget|hyperref|secref|tabref|figref|eqnref|drref|figback|includegraphics|section|subsection|markright|lead|Mdef)(?:\[[^\]]*\])*(?:\{[^{}]*\})+|%[^\n]*\n)", re.S)
term = re.compile(r"(?<![A-Za-z0-9\\{])(M[123]|S96|OMPS)(?![A-Za-z0-9}])"); n = [0]
def link(seg):
    def f(m): n[0] += 1; return "\\Mref{" + m.group(1) + "}"
    return term.sub(f, seg)
parts = skip.split(body); out = []; k = 0
while k < len(parts):
    out.append(link(parts[k]))                      # free text
    if k + 1 < len(parts): out.append(parts[k + 1]) # protected segment, unchanged
    k += 3                                          # skip the inner capture group
body2 = "".join(out)
if re.sub(r"\\Mref\{(M[123]|S96|OMPS)\}", r"\1", body2) != body: stop("term linking changed something other than the terms")
if n[0] < 40: stop("only %d term links made; expected many more" % n[0])
tex = tex[:i] + body2 + tex[j:]
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v9.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v9.tex written (%d characters, %d term links)" % (len(tex), n[0]))
