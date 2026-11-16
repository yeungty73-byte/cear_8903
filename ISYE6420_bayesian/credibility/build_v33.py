"""build_v33.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v33.tex from credibility_report_v32.tex. Text only; no number changes except the coverage counts that Figure 2B already prints.
(1) carry / hold / say / close: each use rebuilt around the relation it stood for. (2) The coverage counts are read from Figure 2B and are no longer repeated in the text."""
import io, os, re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v32.tex")
if not os.path.exists(src): stop("credibility_report_v32.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n"); n0 = len(tex)
def rep(old, new):
    global tex
    if tex.count(old) != 1: stop("expected 1 of %r, found %d" % (old[:70], tex.count(old)))
    tex = tex.replace(old, new)
rep("the training set holds 767 class-years", "the training set comprises 767 class-years")
rep("the test set holds $N=128$ classes", "the test set comprises $N=128$ classes")
rep("When $\\phi$ is held at $10^6$", "When $\\phi$ is fixed at $10^6$")
rep("which carry 2.5 of the 2.7 and in 13 of which $K=76$ is the closer.", "which account for 2.5 of the 2.7 and in 13 of which $K=76$ errs the less.")
rep("in which bin $q$ holds $O_q=E_qH_q$ classes", "in which bin $q$ contains $O_q=E_qH_q$ classes")
rep("I hold, accordingly, that", "I conclude, accordingly, that")
rep("Each carries its $p$,", "Each is printed with its $p$,")
a, b = "The observed number lies inside the range for \\Mref{M3} (", "\\Mref{M2} (112 against 114--125)."
i = tex.find(a); j = tex.find(b, i)
if tex.count(a) != 1 or j < 0: stop("the coverage sentence of Section 6 was not found")
tex = tex[:i] + "The observed number lies inside that range for \\Mref{M3} alone." + tex[j + len(b):]
body = tex[tex.find("\\section{Question"):tex.find("\\begin{thebibliography}")]
left = sorted(set(m.group(0) for m in re.finditer(r"\b(carr(?:y|ies|ied|ying)|holds?|holding|held|says?|said|saying|clos(?:e|es|ed|er|est|ing|ely))\b", body)) - {"Held"})
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v33.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v33.tex written (%d characters, %d fewer than v32); banned words left in sections 1-7: %s" % (len(tex), n0 - len(tex), left or "none"))
