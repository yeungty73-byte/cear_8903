#!/usr/bin/env python
r"""patch_v7100bg.py -- TeX v7.100bg (2026-10-15, chat v1.0.25).  (1) 8.3, the omitted-sink clause quantified from Slinn (Liss-Slinn 1983,
pp. 369-382): dry deposition of 0.1-1 um particles is far too slow over a 200-500 m fetch to be the stability signature, so the clause
`a joint signature of trapping and of a switched-off sink' is restated as trapping alone with the sink bounded (anchor: `switched-off sink.').
(2) The fig:neutralslice \tabback display text: bf wrote `8.3' because the heading macro on the \label{sec:s83} line was not a plain
\subsection; this pass finds the heading text on that line or the three lines above it under \subsection, \mappedsection or \section and
substitutes it, printing what it found; if nothing is found the line is printed for TL and the text is left.  (3) changelog.
Usage: python patch_v7100bg.py [selftest]"""
import re, sys, hashlib, os
OLD = r"so the stability-class increment is a joint signature of trapping and of a switched-off sink."
NEW = (r"so the stability-class increment would be a joint signature of trapping and of a switched-off sink were the sink of any size at "
       r"this range; it is not: in the two-layer form of \cite[pp.~369--375]{slinn1983} the turbulent transfer velocity through the "
       r"constant-flux layer is $C_D u_h$, about 0.65~cm\,s$^{-1}$ at 5~m\,s$^{-1}$, gravitational settling reaches 1~cm\,s$^{-1}$ only above "
       r"$10\,\mu$m, and Brownian transfer through the deposition layer falls with the Schmidt number to well under 0.1~cm\,s$^{-1}$ for the "
       r"0.1--1~$\mu$m particles that hold PM$_{2.5}$ mass, so that over the 40--100~s a parcel needs to cross 200--500~m at 5~m\,s$^{-1}$ a "
       r"plume 10~m deep loses under one per cent of its mass to the ground, and the E--G cells of \tabref{tab:pgclass} are trapping, not an "
       r"absent sink.")
BIB = r"\bibitem{slinn1983} Slinn, W.~G.~N. (1983). Air-to-sea transfer of particles. In P.~S. Liss and W.~G.~N. Slinn (eds.), \emph{Air--Sea Exchange of Gases and Particles}, NATO ASI Series C 108, pp. 299--405. Reidel, Dordrecht."
CHANGE = r"% v7.100bg (2026-10-15, chat v1.0.25): 8.3 omitted-sink clause bounded from Slinn 1983 (two-layer model: v_d << 1 cm/s for 0.1-1 um; under 1% depletion over the receptor fetch) -> trapping alone; bibitem slinn1983; fig:neutralslice tabback title from the sec:s83 heading."
def md5(s): return hashlib.md5(s.encode()).hexdigest()[:12]
def heading_near(L, k):
    for j in range(k, max(k - 4, -1), -1):
        m = re.search(r"\\(?:mappedsection|subsection\*?|section\*?|subsubsection\*?)\{([^}]*)\}", L[j])
        if m:
            s = m.group(1); s = re.sub(r"\\[A-Za-z]+\*?\s*", "", s).replace("{", "").replace("}", "").replace("~", " ").replace("\\ ", " "); return s.strip()
    return None
def main(path):
    t = open(path, encoding="utf-8").read(); L = t.split("\n"); print("before", len(L), md5(t)); n = 0
    if t.count(OLD) == 1 and "slinn1983" not in t:
        t = t.replace(OLD, NEW); n += 1; print("8.3 sink clause bounded")
        bi = t.find(r"\bibitem{stull2015}"); e = t.find("\n", bi)
        if bi > 0: t = t[:e + 1] + BIB + "\n" + t[e + 1:]; print("bibitem slinn1983 after stull2015")
    else: print(f"sink clause: count {t.count(OLD)}, slinn1983 present={'slinn1983' in t} -- skipped")
    L = t.split("\n")
    if r"\tabback{sec:s83}{8.3}" in t:
        ks = [k for k, l in enumerate(L) if r"\label{sec:s83}" in l]
        if len(ks) == 1:
            h = heading_near(L, ks[0])
            if h: h2 = h if re.match(r"8\.3", h) else "8.3\\ " + h; t = t.replace(r"\tabback{sec:s83}{8.3}", r"\tabback{sec:s83}{" + h2 + "}"); n += 1; print("tabback title:", h)
            else: print("no heading macro near \\label{sec:s83}; the line is:", L[ks[0]][:160])
        else: print(f"\\label{{sec:s83}} occurs {len(ks)} times -- tabback left")
    L = t.split("\n"); cl = [k for k, l in enumerate(L) if l.startswith("% v7.100")]
    if n and cl and CHANGE not in L: L.insert(cl[-1] + 1, CHANGE); print(f"changelog after L{cl[-1]+1}")
    t = "\n".join(L); open(path, "w", encoding="utf-8").write(t); print("after", len(L), md5(t))
def selftest():
    fx = "\n".join(["% v7.100bf x", r"\mappedsection{8.3\ \ Stability}{8.3 --- Stability and the kernel}{Stability}\label{sec:s83}", "text " + OLD + " more", r"\tabback{sec:s83}{8.3}}", r"\bibitem{stull2015} Stull.", "end"])
    p = "_bg_fixture.tex"; open(p, "w", encoding="utf-8").write(fx); main(p); u = open(p, encoding="utf-8").read(); main(p); os.remove(p)
    assert "slinn1983" in u and u.count(r"\bibitem{slinn1983}") == 1 and r"\tabback{sec:s83}{8.3  Stability}" in u, u
    rx = re.compile(r"\b(read|reads|reading|ledger|carry|close|closes|matter|name|say)\b", re.I); assert not rx.search(NEW); assert "/" not in NEW.replace("\\,", ""); print("selftest ok")
if __name__ == "__main__": selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main("hh_preliminary_analysis.tex")
