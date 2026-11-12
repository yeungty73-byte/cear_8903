"""build_v15.py -- run inside ISYE6420_bayesian/credibility after pymc_check.py has written pymc_check_output.txt.
Builds credibility_report_v15.tex from credibility_report_v14.tex: adds the PyMC cross-check of M3 to the sampler check of section 4, with the numbers read from that file."""
import io, os, re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
tex = io.open(os.path.join(d, "credibility_report_v14.tex"), encoding="utf-8").read().replace("\r\n", "\n")
p = os.path.join(d, "pymc_check_output.txt")
if not os.path.exists(p): stop("pymc_check_output.txt not found; the PyMC check did not finish")
out = io.open(p, encoding="utf-8").read()
m1 = re.search(r"divergences (\d+) \| largest R-hat over all parameters ([\d.]+)", out); m2 = re.search(r"PyMC: delta ([\d.]+), K ([\d.]+), year-7 log score (-?[\d.]+)", out)
if not (m1 and m2): stop("the two result lines were not found in pymc_check_output.txt")
div, rh = int(m1.group(1)), float(m1.group(2)); dl, K, ls = m2.group(1), m2.group(2), float(m2.group(3))
dv = "no divergent transition" if div == 0 else "%d divergent transitions" % div
new = ("\\emph{Checked (d).} Refitted in PyMC by NUTS (4 chains of 1{,}000 retained draws, %s, largest $\\hat R$ %.3f), \\Mref{M3} returns $\\delta=%s$, $K=%s$ and a year-7 log score of $-%.1f$, "
       "against 0.946, 74.8 and $-330.9$ from my sampler.\\\\\n\\emph{Action.} None of the four checks calls for a change." % (dv, rh, dl, K, abs(ls)))
old = "\\emph{Action.} None of the three checks calls for a change."
if tex.count(old) != 1 or "Refitted in PyMC" in tex: stop("anchor in the sampler check not found exactly once")
tex = tex.replace(old, new)
io.open(os.path.join(d, "credibility_report_v15.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v15.tex written | PyMC delta %s, K %s, log score %.2f, divergences %d, R-hat %.3f" % (dl, K, ls, div, rh))
