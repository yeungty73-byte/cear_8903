#!/usr/bin/env python
r"""patch_v7100bb.py -- TeX v7.100bb (2026-10-15, chat v1.0.25).  (1) 8.3: the log10 X re-run stated after the sentence that named it
(anchor: the one line holding `hh\_bridge\_neutral\_log'); wv stays bridge on a linear scale, og is concave on both scales and goes to
the saturation form, hh decides nothing.  (2) Ban batch 1, mechanical and prose-only (comment lines skipped), each pattern counted and its
lines printed: the lead token `Reading.' -> `Finding.'; `reading rule' -> `decision rule'; `is/are/was/were read as' -> `is/are/was/were
taken as'; `reads as' -> `stands as'; `and/or' -> `or'; `+/-' -> `$\pm$'; `g/m^3' and `g/m$^3$' -> `g\,m$^{-3}$'.  Nothing else is touched;
the remaining instances travel in met/tex_banlist_dump_v1.part*.md (hh_tex_banlist_audit.py) for recomposition by hand next turn.
(3) changelog.  Every edit reports applied or skipped.  Usage: python patch_v7100bb.py [selftest]"""
import re, sys, hashlib, os
S83 = (r" On that scale the verdict splits by receptor: at wv the lower-five and upper-five decile slopes agree to a factor of 1.4 and the "
       r"slope is $0.47\,(0.25,\,0.67)\,\mu$g\,m$^{-3}$ per decade of $X$ on 2,319 hours, with a tercile ratio of 2.0 against an all-class "
       r"ratio of 338, so wv keeps the bridge verdict on a scale on which its response is linear; at og the two decile slopes are 0.54 and "
       r"0.06 even on $\log_{10}X$, so the response is concave on both scales, no slope on either scale is a property of the trucks, og's "
       r"verdict stands undecided, and the slice goes to the kernel's own saturation form $x = X\,(X + X_{\mathrm{half}})^{-1}$ "
       r"(hh\_bridge\_neutral\_sat.py), the last one-parameter rescaling before the open term becomes the kernel's form rather than its "
       r"scale; at hh 984 hours decide nothing on either scale (met/hh\_bridge\_neutral\_log\_summary\_v1.csv).")
SUBS = [("lead Reading.", re.compile(r"\bReading\.(?=\})"), "Finding."),
        ("lead Reading. (brace-open)", re.compile(r"(\{)Reading\.(\s)"), r"\1Finding.\2"),
        ("reading rule", re.compile(r"\breading rule\b"), "decision rule"),
        ("aux read as", re.compile(r"\b(is|are|was|were|be|been)\s+read\s+as\b"), r"\1 taken as"),
        ("reads as", re.compile(r"\breads\s+as\b"), "stands as"),
        ("and/or", re.compile(r"\band/or\b"), "or"),
        ("+/-", re.compile(r"\+/-"), r"$\\pm$"),
        ("g/m^3", re.compile(r"g/m(\^\{?3\}?|\$\^3\$|\^3)"), r"g\\,m$^{-3}$")]
CHANGE = r"% v7.100bb (2026-10-15, chat v1.0.25): 8.3 log10 X re-run stated (wv bridge on a linear scale; og concave on both scales -> saturation form; hh undecided); ban batch 1 mechanical (Reading.->Finding., reading rule->decision rule, aux read as->taken as, reads as->stands as, and/or, +/-, g/m^3)."
def md5(s): return hashlib.md5(s.encode()).hexdigest()[:12]
def main(path):
    t = open(path, encoding="utf-8").read(); L = t.split("\n"); print("before", len(L), md5(t))
    ix = [k for k, l in enumerate(L) if "hh\\_bridge\\_neutral\\_log" in l and "On that scale the verdict splits" not in l]
    if len(ix) == 1:
        l = L[ix[0]]; p = l.find("hh\\_bridge\\_neutral\\_log"); q = l.find(". ", p)
        if q < 0:
            m = re.search(r"(\}+\s*)$", l.rstrip()); L[ix[0]] = (l.rstrip()[:m.start()] + S83 + m.group(1)) if m else l.rstrip() + S83
        else: L[ix[0]] = l[:q + 1] + S83 + l[q + 1:]
        print(f"8.3 log-scale sentence at L{ix[0]+1}")
    else: print(f"8.3: {len(ix)} anchor lines -- skipped")
    for nm, rx, rep in SUBS:
        hits = []
        for k, l in enumerate(L):
            if l.lstrip().startswith("%"): continue
            n = len(rx.findall(l))
            if n: L[k] = rx.sub(rep, l); hits.append(f"L{k+1}x{n}")
        print(f"{nm}: {sum(int(h.split('x')[1]) for h in hits)} replaced" + (f" at {' '.join(hits[:12])}{' ...' if len(hits) > 12 else ''}" if hits else ""))
    cl = [k for k, l in enumerate(L) if l.startswith("% v7.100")]
    if cl and CHANGE not in L: L.insert(cl[-1] + 1, CHANGE); print(f"changelog after L{cl[-1]+1}")
    t = "\n".join(L); open(path, "w", encoding="utf-8").write(t); print("after", len(L), md5(t))
def selftest():
    fx = "\n".join(["% v7.100ba x", r"so the verdict is re-run on $\log_{10}X$ (hh\_bridge\_neutral\_log.py; met/x.csv). \tabref{tab:pgclass} gives.",
                    r"\lead{Reading.} The monitor is read as a step and/or a ramp of +/- 2 g/m^3; the reading rule reads as fixed. {Reading. Next}", "% Reading. in a comment stays"])
    p = "_bb_fixture.tex"; open(p, "w", encoding="utf-8").write(fx); main(p); u = open(p, encoding="utf-8").read(); os.remove(p)
    assert "met/x.csv). On that scale" in u and u.count("Finding.") == 3 and "is taken as" in u and "stands as fixed" in u and "decision rule" in u, u
    assert "step or a ramp" in u and r"$\pm$ 2 g\,m$^{-3}$" in u and "% Reading. in a comment" in u, u
    for w in (" read", "ledger", "carry", " close", " matter", " name"): assert w not in S83, w
    assert "/" not in S83.replace("hh\\_", "").replace("met/", "").replace("$^{-3}$", ""), "slash in S83"
    print("selftest ok")
if __name__ == "__main__": selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main("hh_preliminary_analysis.tex")
