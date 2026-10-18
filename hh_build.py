#!/usr/bin/env python
r"""hh_build.py v0.2 (2026-10-18, CEAR v1.0.29) -- compile the preliminary analysis locally, so the log no longer has to be pasted.
v0.2, from TL's first run: the local TeX is TinyTeX (TeX Live 2025, %APPDATA%\TinyTeX), which ships few packages, and the first pass
stopped at '! LaTeX Error: File `tocloft.sty' not found'. v0.2 reads every such error, asks tlmgr which package holds the file
(tlmgr search --global --file /<name>), installs it, and recompiles, up to --max-installs packages. It also prints every '!' error line,
and it writes prelim_log.txt ONLY after a successful build; a failed build's log goes to tex_staged/build_fail_log.txt, so a broken
local log can no longer overwrite the last good one (v0.1 did, and that log was pushed).
Steps: hh_tex_hygiene.py -> [install missing packages] -> pdflatex twice -> prelim_log.txt and cear_8903_prelim.pdf -> every warning and
box traced to input line, page and nearest \label in tex_staged/warn_trace_v1.md. Exit 0 clean, 1 TeX error, 2 no TeX on PATH.
Usage: python hh_build.py [--tex hh_preliminary_analysis.tex] [--max-installs 40] [--no-install] [--no-hygiene]  |  --selftest"""
import argparse, os, re, shutil, subprocess, sys
PAT = re.compile(r"(LaTeX Warning|Package \S+ Warning|Overfull|Underfull)")
MISS = re.compile(r"! LaTeX Error: File `([^']+)' not found")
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
def package_for(fname, run):
    r = run(["tlmgr", "search", "--global", "--file", "/" + fname])
    for line in (r or "").split("\n"):
        m = re.match(r"^([A-Za-z0-9_.\-]+):\s*$", line.strip())
        if m and m.group(1) not in ("tlmgr",): return m.group(1)
    return os.path.splitext(fname)[0]
def sh(cmd):
    try: r = subprocess.run(cmd, capture_output=True, text=True, errors="replace", shell=(os.name == "nt")); return r.stdout + r.stderr
    except Exception as e: return str(e)
def compile_once(eng, tex):
    return subprocess.run([eng, "-interaction=nonstopmode", "-halt-on-error", tex], capture_output=True, text=True, errors="replace").returncode
def build(a, compile_fn=None, run=sh, readlog=None):
    eng = shutil.which(a.engine) if compile_fn is None else a.engine
    if not eng: print(f"{a.engine} not on PATH: no local TeX; keep the Overleaf route"); return 2
    base = os.path.splitext(a.tex)[0]; compile_fn = compile_fn or (lambda: compile_once(eng, a.tex))
    readlog = readlog or (lambda: open(base + ".log", encoding="latin-1").read() if os.path.exists(base + ".log") else "")
    installed = []
    while True:
        code = compile_fn(); log = readlog(); miss = MISS.findall(log)
        if code == 0 or not miss or a.no_install or len(installed) >= a.max_installs: break
        pkg = package_for(miss[0], run)
        if pkg in installed: print(f"installed {pkg} but {miss[0]} is still missing; stopping"); break
        print(f"missing {miss[0]} -> tlmgr install {pkg}", flush=True); print(run(["tlmgr", "install", pkg])[-300:]); installed.append(pkg)
    if code == 0: code = compile_fn(); log = readlog()
    for l in log.split("\n"):
        if l.startswith("!"): print("  TeX:", l.strip()[:200])
    os.makedirs("tex_staged", exist_ok=True)
    if code == 0:
        open("prelim_log.txt", "w", encoding="utf-8").write(log)
        if os.path.exists(base + ".pdf"): shutil.copyfile(base + ".pdf", "cear_8903_prelim.pdf")
    else: open("tex_staged/build_fail_log.txt", "w", encoding="utf-8").write(log); print("build failed: log in tex_staged/build_fail_log.txt; prelim_log.txt left as it was")
    T = trace(log, open(a.tex, encoding="utf-8", errors="replace").read() if os.path.exists(a.tex) else "")
    with open("tex_staged/warn_trace_v1.md", "w", encoding="utf-8") as f:
        f.write("| kind | input line | page | nearest label | log text |\n|---|---|---|---|---|\n")
        for t in T: f.write(f"| {t['kind']} | {t['line']} | {t['page']} | {t['near']} | {t['text']} |\n")
    print(f"packages installed: {installed or 'none'}; {len(T)} warning or box lines; trace in tex_staged/warn_trace_v1.md")
    for t in T: print(f"  {t['kind']:<22} line {t['line']}  page {t['page']}  near {t['near']}")
    return 0 if code == 0 else 1
def selftest():
    import tempfile; os.chdir(tempfile.mkdtemp())
    tex = "a\n\\begin{figure}\\label{fig:rose}\n\\end{figure}\nb\n\\begin{table}\\label{tab:codes}\\end{table}\nc\n"
    log = "[1] [2]\nOverfull \\hbox (6.5pt too wide) in paragraph at lines 6--7\n[3]\nOverfull \\vbox (106.2pt too high) has occurred while \\output is active []\nLaTeX Warning: Reference `x' on page 3 undefined on input line 3.\n"
    T = trace(log, tex); assert len(T) == 3 and T[0]["near"] == "tab:codes" and T[1]["near"].startswith("page-level") and T[2]["near"] == "fig:rose", T
    state = {"have": set(), "calls": []}
    need = ["tocloft.sty", "placeins.sty"]
    def comp(): return 0 if all(n in state["have"] for n in need) else 1
    def rl():
        m = [n for n in need if n not in state["have"]]; return ("! LaTeX Error: File `%s' not found.\n" % m[0]) if m else log
    def run(cmd):
        state["calls"].append(cmd)
        if cmd[1] == "search": return "tlmgr: package repository x\n%s:\n\ttexmf-dist/tex/latex/%s/%s\n" % (cmd[-1][1:-4], cmd[-1][1:-4], cmd[-1][1:])
        if cmd[1] == "install": state["have"].add(cmd[2] + ".sty"); return "install ok"
    open("x.tex", "w").write(tex); open("prelim_log.txt", "w").write("GOOD OLD LOG")
    a = argparse.Namespace(engine="stub", tex="x.tex", max_installs=5, no_install=False)
    assert build(a, comp, run, rl) == 0 and state["have"] == {"tocloft.sty", "placeins.sty"} and "Overfull" in open("prelim_log.txt").read()
    open("prelim_log.txt", "w").write("GOOD OLD LOG"); a.no_install = True; state["have"] = set()
    assert build(a, comp, run, rl) == 1 and open("prelim_log.txt").read() == "GOOD OLD LOG" and os.path.exists("tex_staged/build_fail_log.txt")
    assert build(argparse.Namespace(engine="no_such_tex_engine_x", tex="x.tex", max_installs=1, no_install=False)) == 2
    print("selftest ok: missing .sty -> tlmgr package lookup and install -> rebuild; failed build keeps the last good prelim_log; traces as v0.1; no TeX exits 2")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--tex", default="hh_preliminary_analysis.tex"); ap.add_argument("--engine", default="pdflatex")
    ap.add_argument("--max-installs", type=int, default=40); ap.add_argument("--no-install", action="store_true"); ap.add_argument("--no-hygiene", action="store_true")
    ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest: selftest(); sys.exit()
    if not a.no_hygiene and os.path.exists("hh_tex_hygiene.py"): subprocess.run([sys.executable, "hh_tex_hygiene.py"])
    sys.exit(build(a))
