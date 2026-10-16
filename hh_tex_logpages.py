#!/usr/bin/env python
"""hh_tex_logpages.py v0.1 (2026-10-16, CEAR v1.0.25) -- place every page-level LaTeX complaint on its page and name the floats there.
Overfull \vbox `while \output is active' and `Text page N contains only floats' carry no input line; this maps each to the page
shipped next (the `[N' marker in the raw log) and lists the labels that the .aux file puts on that page.
Usage: python hh_tex_logpages.py prelim_log.txt hh_preliminary_analysis.aux     python hh_tex_logpages.py --selftest"""
import re, sys
PAGE = re.compile(r"\[(\d+)(?=[\s\]<{])"); EVT = re.compile(r"(Overfull \\vbox \([\d.]+pt too high\) has occurred while \\output is active|Text page (\d+) contains only floats)")
def events(log):
    out = []
    for m in EVT.finditer(log):
        if m.group(2): out.append((m.group(1), int(m.group(2)))); continue
        nxt = PAGE.search(log, m.end()); out.append((m.group(1), int(nxt.group(1)) if nxt else None))
    return out
def labels(aux):
    pages = {}
    for m in re.finditer(r"\\newlabel\{((?:tab|fig|eq|sec):[^}]*)\}\{\{[^}]*\}\{(\d+)\}", aux): pages.setdefault(int(m.group(2)), []).append(m.group(1))
    return pages
def main(logf, auxf):
    log = open(logf, encoding="utf-8", errors="replace").read(); i = log.find("Raw logs"); log = log[i:] if i >= 0 else log
    P = labels(open(auxf, encoding="utf-8", errors="replace").read())
    for e, pg in events(log):
        near = {p: P.get(p, []) for p in (pg - 1, pg, pg + 1)} if pg else {}
        print(f"{e}\n   page {pg}: " + "; ".join(f"p{p}: {', '.join(v) or '-'}" for p, v in near.items()))
def selftest():
    log = "Raw logs\n... [41] Overfull \\vbox (12.6353pt too high) has occurred while \\output is active []\n [42 <x>] LaTeX Warning: Text page 43 contains only floats.\n [43]"
    aux = "\\newlabel{tab:a}{{3}{42}{c}{table.3}{}}\n\\newlabel{fig:b}{{4}{43}{c}{figure.4}{}}"
    E = events(log); assert E == [("Overfull \\vbox (12.6353pt too high) has occurred while \\output is active", 42), ("Text page 43 contains only floats", 43)], E
    assert labels(aux) == {42: ["tab:a"], 43: ["fig:b"]}; print("selftest ok:", E)
if __name__ == "__main__": selftest() if sys.argv[1:] == ["--selftest"] else main(sys.argv[1], sys.argv[2])
