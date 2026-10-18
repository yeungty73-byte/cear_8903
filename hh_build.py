#!/usr/bin/env python
r"""hh_build.py v0.1 (2026-10-18, CEAR v1.0.29) -- compile the preliminary analysis locally, so the log no longer has to be pasted.
Needs a local TeX distribution with pdflatex on PATH (MiKTeX: winget install MiKTeX.MiKTeX, then let it install missing packages on the fly;
or TeX Live). Without one it says so and exits 2, and the Overleaf route stays in use.
Steps: hh_tex_hygiene.py (directive 16) -> pdflatex twice (nonstopmode, halt on error) -> the .log copied to prelim_log.txt and the PDF to
cear_8903_prelim.pdf -> every warning, overfull and underfull line printed with its input line, page and nearest preceding \label, and
written to tex_staged/warn_trace_v1.md (directive 15). Exit 0 on a clean build, 1 on a TeX error, 2 without TeX.
Usage: python hh_build.py [--tex hh_preliminary_analysis.tex] [--engine pdflatex] [--no-hygiene]   |  python hh_build.py --selftest"""
import argparse, os, re, shutil, subprocess, sys
PAT = re.compile(r"(LaTeX Warning|Package \S+ Warning|Overfull|Underfull)")
def trace(logtxt, tex):
    labels = [(i, m.group(1)) for i, l in enumerate(tex.split("\n"), 1) for m in re.finditer(r"\\label\{([^}]+)\}", l)]
    out, page = [], 1
    for line in logtxt.split("\n"):
        m = re.search(r"\[(\d+)", line); page = int(m.group(1)) if m else page
        if PAT.search(line):
            n = re.search(r"lines? (\d+)", line) or re.search(r"input line (\d+)", line); ln = int(n.group(1)) if n else None
            lab = max((l for l in labels if ln and l[0] <= ln), default=(None, "?"))[1] if ln else "page-level (no input line)"
            out.append(dict(kind=PAT.search(line).group(1), line=ln, page=page, near=lab, text=line.strip()[:160]))
    return out
def main(a):
    eng = shutil.which(a.engine)
    if not eng: print(f"{a.engine} not on PATH: no local TeX; keep the Overleaf route (or install MiKTeX)"); return 2
    if not a.no_hygiene and os.path.exists("hh_tex_hygiene.py"): subprocess.run([sys.executable, "hh_tex_hygiene.py"])
    base = os.path.splitext(a.tex)[0]
    for k in (1, 2):
        r = subprocess.run([eng, "-interaction=nonstopmode", "-halt-on-error", a.tex], capture_output=True, text=True, errors="replace")
        print(f"pass {k}: exit {r.returncode}")
        if r.returncode != 0: break
    log = open(base + ".log", encoding="latin-1").read() if os.path.exists(base + ".log") else ""
    open("prelim_log.txt", "w", encoding="utf-8").write(log)
    if os.path.exists(base + ".pdf"): shutil.copyfile(base + ".pdf", "cear_8903_prelim.pdf")
    T = trace(log, open(a.tex, encoding="utf-8", errors="replace").read()); os.makedirs("tex_staged", exist_ok=True)
    with open("tex_staged/warn_trace_v1.md", "w", encoding="utf-8") as f:
        f.write("| kind | input line | page | nearest label | log text |\n|---|---|---|---|---|\n")
        for t in T: f.write(f"| {t['kind']} | {t['line']} | {t['page']} | {t['near']} | {t['text']} |\n")
    print(f"{len(T)} warning or box lines; trace in tex_staged/warn_trace_v1.md")
    for t in T: print(f"  {t['kind']:<22} line {t['line']}  page {t['page']}  near {t['near']}")
    return 0 if r.returncode == 0 else 1
def selftest():
    tex = "a\n\\begin{figure}\\label{fig:rose}\n\\end{figure}\nb\n\\begin{table}\\label{tab:codes}\\end{table}\nc\n"
    log = "[1] [2]\nOverfull \\hbox (6.5pt too wide) in paragraph at lines 6--7\n[3]\nOverfull \\vbox (106.2pt too high) has occurred while \\output is active []\nLaTeX Warning: Reference `x' on page 3 undefined on input line 3.\n"
    T = trace(log, tex); assert len(T) == 3 and T[0]["near"] == "tab:codes" and T[1]["near"].startswith("page-level") and T[2]["near"] == "fig:rose", T
    assert main(argparse.Namespace(engine="no_such_tex_engine_x", tex="x.tex", no_hygiene=True)) == 2
    print("selftest ok: warnings traced to input line, page and nearest label; page-level boxes flagged; missing TeX exits 2")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--tex", default="hh_preliminary_analysis.tex"); ap.add_argument("--engine", default="pdflatex")
    ap.add_argument("--no-hygiene", action="store_true"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest: selftest(); sys.exit()
    sys.exit(main(a))
