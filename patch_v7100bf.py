#!/usr/bin/env python
r"""patch_v7100bf.py -- TeX v7.100bf (2026-10-15, chat v1.0.25).  Three passes, every edit count-guarded and reported.
 (1) House conventions on this chat's own additions (ba..be): every repository file through \repofile{}, every figure through Fig.~\ref{},
     METHOD_NOTES through \repofile{literature/METHOD_NOTES_v1.md}, and the fig:neutralslice caption given its \tabback{} to 8.3 (the
     section title is taken from the \label{sec:s83} heading in the file, so the display text is whatever the file says).
 (2) The font-shape warning: \textsc inside math in that caption -> \mathrm.
 (3) Ban batch 3 from dump part 2 (reading, reads, say, said, the INSTRUMENT `read's) and slash batch 1 (paired table cells, enumerations,
     and the quotients inside $...$ that become \frac).  Road-junction names (I-516/SR~25), B/A as a channel label in headers, the section
     title `What the Evidence Lets Us Say' and `pre-register' are left by design.
Usage: python patch_v7100bf.py [selftest]"""
import re, sys, hashlib, os
R = [
 # (1) conventions
 (r"(hh\_network\_shift.py v0.1.6)", r"(\repofile{hh_network_shift.py} v0.1.6)", 1),
 (r"(met/hh\_network\_shift\_pooled\_jacobian\_check\_v1.csv)", r"(\repofile{met/hh_network_shift_pooled_jacobian_check_v1.csv})", 1),
 (r"hh\_sbc\_pool.py, met/hh\_sbc\_pool\_summary\_v1.csv)", r"\repofile{hh_sbc_pool.py}; \repofile{met/hh_sbc_pool_summary_v1.csv})", 1),
 (r"(hh\_bridge\_neutral\_sat.py), the last one-parameter rescaling", r"(\repofile{hh_bridge_neutral_sat.py}), the last one-parameter rescaling", 1),
 (r"(hh\_bridge\_neutral\_sector.py), is pre-registered in METHOD\_NOTES CS and its result is the next sentence here (met/hh\_bridge\_neutral\_log\_summary\_v1.csv, met/hh\_bridge\_neutral\_sat\_summary\_v1.csv).",
  r"(\repofile{hh_bridge_neutral_sector.py}), is pre-registered in \repofile{literature/METHOD_NOTES_v1.md} (CS), and its result is the next sentence and Fig.~\ref{fig:neutralslice} (\repofile{met/hh_bridge_neutral_log_summary_v1.csv}; \repofile{met/hh_bridge_neutral_sat_summary_v1.csv}).", 1),
 (r"on 984 hours (met/hh\_bridge\_neutral\_sector\_v1.csv). For og this", r"on 984 hours (\repofile{met/hh_bridge_neutral_sector_v1.csv}; Fig.~\ref{fig:neutralslice}b). For og this", 1),
 (r"hh\_bridge\_neutral\_sector.py v0.1; hh\_fig\_neutral\_slice.py v0.1.}}", r"\repofile{hh_bridge_neutral_sector.py} v0.1; \repofile{hh_fig_neutral_slice.py}; \repofile{met/hh_bridge_neutral_sector_v1.csv}.} \tabback{sec:s83}{@S83@}}", 1),
 (r"(hh\_bridge\_neutral\_log.py; met/hh\_bridge\_neutral\_log\_summary\_v1.csv)", r"(\repofile{hh_bridge_neutral_log.py}; \repofile{met/hh_bridge_neutral_log_summary_v1.csv})", 0),
 # (2) font shape
 (r"$\textsc{indicator}\Leftrightarrow", r"$\mathrm{indicator}\Leftrightarrow", 1),
 (r"$\textsc{dose}\Leftrightarrow", r"$\mathrm{dose}\Leftrightarrow", 1),
 # (3) ban batch 3
 (r"the hedge held since the first NWR reading is withdrawn", r"the hedge held since the first NWR estimate is withdrawn", 1),
 (r"$p_{99}$ median, ppb & reading\\", r"$p_{99}$ median, ppb & verdict\\", 1),
 (r"raw / T640 & B/A & reading\\", r"raw to T640 & B to A & verdict\\", 1),
 (r"the secular-decline reading is withdrawn", r"the secular-decline hypothesis is withdrawn", 1),
 (r"the pooling-in-a-hollow reading is withdrawn", r"the pooling-in-a-hollow conjecture is withdrawn", 1),
 (r"Two facts from that reading are confirmed by the extract", r"Two facts from that inspection are confirmed by the extract", 1),
 (r"The one reading from them that the extract later overturned", r"The one inference from them that the extract later overturned", 1),
 (r"\lead{How the station list was read before the extract.}", r"\lead{How the station list was assessed before the extract.}", 1),
 (r"\tabref{tab:tada} reads the 20 live on opening day", r"\tabref{tab:tada} sets the 20 live on opening day", 1),
 (r"Reading: the between-year dispersion is large", r"Finding: the between-year dispersion is large", 1),
 (r"as \tabref{tab:tadawin} already reads it;", r"as \tabref{tab:tadawin} already shows;", 1),
 (r"Three readings: the profile maximiser", r"Three summaries: the profile maximiser", 1),
 (r"$\mathrm{Adv}_{s\to s'}$ reads: air at $s$", r"$\mathrm{Adv}_{s\to s'}$ means: air at $s$", 1),
 (r"\S6 Descriptive Results} reads the DiD of", r"\S6 Descriptive Results} states the DiD of", 1),
 (r"where $S\succ H$ reads ``statement $S$ rests on $H$''", r"where $S\succ H$ means ``statement $S$ rests on $H$''", 1),
 (r"\dgoal{Define the objects every subsection of heading not found reads, and the arrows between them.}", r"\dgoal{Define the objects every subsection of \S8 uses, and the arrows between them.}", 1),
 (r"the two metrics Section 8 reads without having screened them", r"the two metrics Section 8 uses without having screened them", 1),
 (r"the remark `Receptor health' reads them.", r"the remark `Receptor health' interprets them.", 1),
 (r"the port-sector hours of 2026 read lower than those of 2025", r"the port-sector hours of 2026 ran lower than those of 2025", 1),
 (r"the two baselines the count side now reads beside ctrl25", r"the two baselines the count side now sets beside ctrl25", 1),
 (r"(\tabref{tab:adm}: what can be said now, with its evidence)", r"(\tabref{tab:adm}: what can be stated now, with its evidence)", 1),
 (r"Which statements can be said in a hearing", r"Which statements can be made in a hearing", 1),
 (r"\dgoal{Record what GDOT said and what followed.}", r"\dgoal{Record GDOT's answer and what followed.}", 1),
 (r"all four sensors read lower against the Savannah", r"all four sensors ran lower against the Savannah", 1),
 (r"is read on the later code alone", r"is taken on the later code alone", 1),
 (r"have been read by month.", r"have been checked by month.", 1),
 (r"Station list and export log as read 2026-10-07", r"Station list and export log as retrieved 2026-10-07", 1),
 (r"attributed to a named, dated source", r"attributed to an identified, dated source", 2),
 # slash batch 1
 (r"$\beta_\sigma/\beta_t\approx0.9$ (median VOR/VOT)", r"$\frac{\beta_\sigma}{\beta_t}\approx0.9$ (median VOR to VOT)", 1),
 (r"$\beta_\rho/\beta_t\approx0.9$", r"$\frac{\beta_\rho}{\beta_t}\approx0.9$", 1),
 (r"$\mathrm{Pe}=uL/K\gg1$", r"$\mathrm{Pe}=\frac{uL}{K}\gg1$", 1),
 (r"$\bar B/\sqrt{S_T}\approx1.2$", r"$\frac{\bar B}{\sqrt{S_T}}\approx1.2$", 2),
 (r"$p_{90}/p_{10}$ of $\sigma_\theta$", r"$\frac{p_{90}}{p_{10}}$ of $\sigma_\theta$", 1),
 (r"$\Delta q_{510129}/\Delta q_{\mathrm{Grange}}=0.65$", r"$\frac{\Delta q_{510129}}{\Delta q_{\mathrm{Grange}}}=0.65$", 1),
 (r"The channel ratio $B/A$ and the raw/T640 ratio", r"The channel ratio $\frac{B}{A}$ and the raw-to-T640 ratio", 1),
 (r"$\lesssim\$2.4$/trip", r"$\lesssim\$2.4$ a trip", 1),
 (r"$L=-35/+9.7$~m", r"$L=-35$ and $+9.7$~m", 1),
 (r"($-2.54/-2.03$ in 2017--18, $-2.91/-2.34/-2.64$ in 2021--22, $-2.01/-4.11$ in 2023)", r"($-2.54$ and $-2.03$ in 2017--18; $-2.91$, $-2.34$ and $-2.64$ in 2021--22; $-2.01$ and $-4.11$ in 2023)", 1),
 (r"Within $1/2/5$~km: og $0/6/23$, hh $2/7/28$, wv $2/3/28$, ty $0/0/0$", r"Within 1, 2 and 5~km: og 0, 6, 23; hh 2, 7, 28; wv 2, 3, 28; ty 0, 0, 0", 1),
 (r"port hours (og, hh, wv): 137/91/188, 221/176/256, 332/310/333.", r"port hours (og, hh, wv): 137, 91, 188; 221, 176, 256; 332, 310, 333.", 1),
 (r"(three processors: 2.2.0 / 2.4.0 / 2.5.0)", r"(three processors: 2.2.0, 2.4.0 and 2.5.0)", 1),
 (r"yet moves og/wv estimates $\le0.4$", r"yet moves the og and wv estimates $\le0.4$", 1),
 (r"moves og/wv by at most $0.4$", r"moves og and wv by at most $0.4$", 1),
 (r"SO$_2$ at $P$/og/hh $0.20$--$0.21$~ppb", r"SO$_2$ at $P$, og and hh $0.20$--$0.21$~ppb", 1),
 (r"only if the A/B screen passes", r"only if the A--B channel screen passes", 1),
 (r"og & none & 3 / 6 & $-0.43$ / $-0.55$ & 0.40 & 0.16 / 0.14 & 155 / 143\\", r"og & none & 3; 6 & $-0.43$; $-0.55$ & 0.40 & 0.16; 0.14 & 155; 143\\", 1),
 (r"og & ty & 3 / 6 & $-0.59$ / $-0.62$ & 0.30 & 0.11 / 0.05 & 43 / 36\\", r"og & ty & 3; 6 & $-0.59$; $-0.62$ & 0.30 & 0.11; 0.05 & 43; 36\\", 1),
 (r"og & loo & 3 / 6 & $-0.50$ / $-0.50$ & 0.20 & 0.05 / 0.03 & 16 / 11\\", r"og & loo & 3; 6 & $-0.50$; $-0.50$ & 0.20 & 0.05; 0.03 & 16; 11\\", 1),
 (r"wv & none & 3 / 6 & $-0.27$ / $-0.34$ & 0.38 & 0.21 / 0.16 & 115 / 103\\", r"wv & none & 3; 6 & $-0.27$; $-0.34$ & 0.38 & 0.21; 0.16 & 115; 103\\", 1),
]
CHANGE = r"% v7.100bf (2026-10-15, chat v1.0.25): house conventions on the v1.0.25 additions (\repofile{}, Fig.~\ref{}, \tabback{} on fig:neutralslice); \textsc->\mathrm in math (font-shape warning); ban batch 3 (dump part 2: reading, reads, say, said, instrument reads) and slash batch 1 (table pairs, enumerations, \frac for quotients)."
def md5(s): return hashlib.md5(s.encode()).hexdigest()[:12]
def s83_title(t):
    m = re.search(r"\\(?:sub)*section\*?\{([^}]*)\}[^\n]*\\label\{sec:s83\}", t) or re.search(r"\\mappedsection\{([^}]*)\}[^\n]*\\label\{sec:s83\}", t)
    if not m: return "8.3"
    s = re.sub(r"\\[A-Za-z]+\*?(\[[^\]]*\])?\{([^}]*)\}", r"\2", m.group(1)); return s.strip()
def main(path):
    t = open(path, encoding="utf-8").read(); print("before", len(t.split("\n")), md5(t)); ok = sk = 0; title = s83_title(t); print("8.3 title for \\tabback:", title)
    for old, new, k in R:
        new = new.replace("@S83@", title); c = t.count(old)
        if k == 0:
            if c: t = t.replace(old, new); ok += 1
            continue
        if c == k: t = t.replace(old, new); ok += 1
        else: sk += 1; print(f"skipped (count {c} != {k}): {old[:70]}")
    print(f"{ok} applied, {sk} skipped")
    L = t.split("\n"); cl = [k for k, l in enumerate(L) if l.startswith("% v7.100")]
    if cl and CHANGE not in L: L.insert(cl[-1] + 1, CHANGE); print(f"changelog after L{cl[-1]+1}")
    t = "\n".join(L); open(path, "w", encoding="utf-8").write(t); print("after", len(L), md5(t))
def selftest():
    fx = "\n".join(["% v7.100be x", r"\subsection{Stability and the kernel}\label{sec:s83}", r"cap hh\_bridge\_neutral\_sector.py v0.1; hh\_fig\_neutral\_slice.py v0.1.}}\label{fig:neutralslice}",
                    r"a $\textsc{indicator}\Leftrightarrow 0$ and $\bar B/\sqrt{S_T}\approx1.2$ then $\bar B/\sqrt{S_T}\approx1.2$; attributed to a named, dated source; attributed to a named, dated source."])
    p = "_bf_fixture.tex"; open(p, "w", encoding="utf-8").write(fx); main(p); u = open(p, encoding="utf-8").read(); os.remove(p)
    assert r"\tabback{sec:s83}{Stability and the kernel}" in u and r"\mathrm{indicator}" in u and u.count(r"\frac{\bar B}{\sqrt{S_T}}") == 2 and u.count("identified, dated") == 2, u
    rx = re.compile(r"\b(read|reads|reading|readings|ledger|carry|carries|close|closes|matter|say|says|said)\b", re.I)
    for old, new, k in R: assert not rx.search(new), new
    print("selftest ok")
if __name__ == "__main__": selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main("hh_preliminary_analysis.tex")
