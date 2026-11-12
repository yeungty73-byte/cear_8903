r"""build_v16.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v16.tex from credibility_report_v15.tex:
every bare model name (M1-M4, S96) inside a caption becomes a coloured link (\Mref). Nothing else changes."""
import io, os, re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
tex = io.open(os.path.join(d, "credibility_report_v15.tex"), encoding="utf-8").read().replace("\r\n", "\n")
out, pos, n = [], 0, 0
for m in re.finditer(r"\\caption(?:of\{table\})?\{", tex):
    i, depth = m.end(), 1
    while depth: depth += (tex[i] == "{") - (tex[i] == "}"); i += 1
    cap, k = re.subn(r"(?<![{A-Za-z\\])(M[1-4]|S96)(?![}\w])", r"\\Mref{\1}", tex[m.end():i - 1]); n += k
    out += [tex[pos:m.end()], cap]; pos = i - 1
tex = "".join(out) + tex[pos:]
if n == 0 or tex.count("{") != tex.count("}"): sys.exit("ABORT, nothing written: %d names found" % n)
io.open(os.path.join(d, "credibility_report_v16.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v16.tex written; %d model names linked in captions" % n)
