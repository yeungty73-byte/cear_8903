# patch_femrecon_vbox_v1.py -- 2026-10-22 CEAR v1.0.34 (turn 2). D20: the one standing compile warning is "Overfull \vbox (3.0047pt too high) has occurred
# while \output is active" on the fig_femrecon page (input line 1959, vbox_context_t22.txt). Rule: a page overfull by 3 pt is removed by taking 4 pt out of the figure
# column, so the includegraphics call for fig_femrecon receives a \vspace*{-4pt} immediately before it. Guard: exactly one includegraphics of fig_femrecon; refuses a second run; CRLF kept.
import re, sys, shutil
P = "hh_preliminary_analysis.tex"; MARK = "\\vspace*{-4pt}% D20 femrecon page overfull 3.0 pt"
def apply(s):
    hits = [m for m in re.finditer(r"^([ \t]*)(\\includegraphics\[[^\]]*\]\{fig_femrecon(?:\.pdf)?\})", s, flags=re.M)]
    if len(hits) != 1: return None, f"expected one includegraphics of fig_femrecon, found {len(hits)}"
    if MARK in s: return None, "already applied"
    m = hits[0]; return s[:m.start()] + m.group(1) + MARK + "\n" + s[m.start():], "vspace*{-4pt} inserted before the fig_femrecon includegraphics"
def fixture():
    stub = "\\begin{figure}[t]\n  \\centering\n  \\includegraphics[width=\\textwidth]{fig_femrecon.pdf}\n  \\caption{x}\n\\end{figure}\n"
    s, msg = apply(stub); assert s and s.index(MARK) < s.index("\\includegraphics") and s.count("\\includegraphics") == 1, msg
    s2, msg2 = apply(s); assert s2 is None and "already" in msg2; print("fixture passed: one insertion before the call, idempotent")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, msg = apply(raw.replace("\r\n", "\n"))
    if s is None: sys.exit(msg)
    shutil.copy(P, P + ".bak_femrecon"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(msg)
