#!/usr/bin/env python
r"""patch_v7100bc.py -- TeX v7.100bc (2026-10-15, chat v1.0.25).  One edit and its fallback anchors, plus changelog.
The bb patch found no line holding `hh\_bridge\_neutral\_log' (the ay sentence is written with another escaping or was never applied), so
the 8.3 statement of the two re-runs goes in here on the first anchor that exists, in order: (A1) a line matching the regex
hh.?_?bridge.?_?neutral.?_?log (any escaping); (A2) the v7.100ap neutral-slice sentence, identified by `1.5, 1.3 and 2.1'; (A3) the line holding
`tercile ratio' and `all-class'.  The sentence is appended at the end of the anchored line's text (inside its closing braces if any), is skipped
if already present, and every candidate line number is printed so the placement can be checked by eye.  No banned token, no slash outside
file paths.  Usage: python patch_v7100bc.py [selftest]"""
import re, sys, hashlib, os
S = (r" Two re-runs of that verdict on other scales were fixed in advance and are now in hand. On $\log_{10}X$ the receptors part: at wv the "
     r"lower-five and upper-five decile slopes agree to a factor of 1.4 and the slope is $0.47\,(0.25,\,0.67)\,\mu$g\,m$^{-3}$ per decade of "
     r"$X$ on 2,319 hours, tercile ratio 2.0 against an all-class 338, so wv keeps the bridge verdict on a scale on which its response is "
     r"linear; at og the two decile slopes are 0.54 and 0.06, concave again, and at hh 984 hours decide nothing. On the kernel's own "
     r"saturation form $x = X\,(X + X_{\mathrm{half}})^{-1}$, with $X_{\mathrm{half}}$ chosen by least squares on a grid of slice quantiles, "
     r"wv is linear a second time ($X_{\mathrm{half}}=0.014$, near its median dose; slope $1.14\,(0.59,\,1.65)$ per unit of $x$; tercile "
     r"ratio 1.6), while og passes the decile rule only with $X_{\mathrm{half}}$ at the grid floor ($1.3\times10^{-4}$, a twentieth of its "
     r"median dose), nine deciles sitting above $x=0.75$ with no trend among them and the lowest decile alone 0.67 below the rest---the shape "
     r"of an indicator, the kernel placing near-zero dose when the wind is off the two roads, so that at og $X$ near zero is a direction and "
     r"not a volume. The test that separates the two, a split at the lowest-decile boundary with the within-exposed slope on $\log_{10}X$ "
     r"beside the between-group difference (hh\_bridge\_neutral\_sector.py), is pre-registered in METHOD\_NOTES CS and its result is the next "
     r"sentence here (met/hh\_bridge\_neutral\_log\_summary\_v1.csv, met/hh\_bridge\_neutral\_sat\_summary\_v1.csv).")
CHANGE = r"% v7.100bc (2026-10-15, chat v1.0.25): 8.3 the log10 X and saturation re-runs stated (wv bridge on both linear scales; og an indicator shape with X_half at the grid floor; hh undecided); sector test pre-registered (CS)."
def md5(s): return hashlib.md5(s.encode()).hexdigest()[:12]
def append_in_braces(l, s):
    m = re.search(r"(\}+\s*)$", l.rstrip()); return (l.rstrip()[:m.start()] + s + m.group(1)) if m else l.rstrip() + s
def main(path):
    t = open(path, encoding="utf-8").read(); L = t.split("\n"); print("before", len(L), md5(t))
    if "Two re-runs of that verdict" in t: print("already present -- nothing done"); return
    anchors = [("A1 log-tool token", re.compile(r"hh.?_?bridge.?_?neutral.?_?log", re.I)), ("A2 ap sentence", re.compile(r"1\.5,\s*1\.3 and 2\.1")),
               ("A3 tercile/all-class", re.compile(r"tercile ratio.*all-class", re.I))]
    done = False
    for nm, rx in anchors:
        ix = [k for k, l in enumerate(L) if rx.search(l) and not l.lstrip().startswith("%")]
        print(f"{nm}: candidate lines {[k+1 for k in ix]}")
        if len(ix) == 1 and not done: L[ix[0]] = append_in_braces(L[ix[0]], S); print(f"8.3 re-run sentence appended at L{ix[0]+1} via {nm}"); done = True
    if not done: print("no unique anchor -- paste: findstr /N /C:\"neutral-slice\" hh_preliminary_analysis.tex | findstr /V \"^[0-9]*:%\"")
    cl = [k for k, l in enumerate(L) if l.startswith("% v7.100")]
    if done and cl and CHANGE not in L: L.insert(cl[-1] + 1, CHANGE); print(f"changelog after L{cl[-1]+1}")
    t = "\n".join(L); open(path, "w", encoding="utf-8").write(t); print("after", len(L), md5(t))
def selftest():
    fx = "\n".join(["% v7.100bb x", r"\dlw{Neutral slice}{the tercile ratio of slopes being 1.5, 1.3 and 2.1 at og, hh and wv against all-class ratios (\path{hh_bridge_neutral.py} v0.1.1).}", "other"])
    p = "_bc_fixture.tex"; open(p, "w", encoding="utf-8").write(fx); main(p); u = open(p, encoding="utf-8").read(); main(p); os.remove(p)
    assert u.count("Two re-runs") == 1 and "summary\\_v1.csv).}" in u, u
    for w in (" read", "ledger", "carry", " close", " matter", " name", " say"): assert w not in S, w
    assert "/" not in S.replace("met/", ""), "slash"
    print("selftest ok")
if __name__ == "__main__": selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main("hh_preliminary_analysis.tex")
