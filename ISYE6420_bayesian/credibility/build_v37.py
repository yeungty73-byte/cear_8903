"""build_v37.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v37.tex from credibility_report_v36.tex. One hyphen: dyslexia-induced."""
import io, os, re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v36.tex")
if not os.path.exists(src): stop("credibility_report_v36.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
pat = re.compile(r"dyslexia(\s+)induced(\s+)panic")
n = len(pat.findall(tex))
if n != 1: stop("expected 1 of 'dyslexia induced panic', found %d" % n)
tex = pat.sub(lambda m: "dyslexia-induced" + m.group(2) + "panic", tex)
io.open(os.path.join(d, "credibility_report_v37.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v37.tex written (%d characters); 'dyslexia-induced' hyphenated" % len(tex))
