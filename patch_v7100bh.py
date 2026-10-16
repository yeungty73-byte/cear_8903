#!/usr/bin/env python
r"""patch_v7100bh.py (2026-10-15, CEAR v1.0.25 -> v7.100bh)
1. 8.2 Network-shift dlw restated on hh_network_shift v0.1.6 (network_shift_stdout_v6.txt): the ba patch had anchored on the
   changelog comment, so the stationary-bootstrap clause and the Jacobian-corrected tau never reached the PDF and the typeset
   paragraph still carried v0.1.1 numbers (pre26 tau 0.013, "nil", 15 stations). Bibitem pattonpolitiswhite2009 added.
2. Ban batch 4: 32 recompositions of read/reading/reads/register/closed outside their justified senses.
3. Slash batch 4: 47 prose slashes recomposed; tab:screen split into one row per direction (removes 18 pair slashes that
   typeset as quotients and the 16.7 pt overfull hbox at 1126--1135).
4. Compile hygiene: tab:openings p-columns raggedright (underfull 1062, 1063); \allowbreak in the state tuple (underfull 329).
Every edit reports its count; an edit whose count differs from the expected count is skipped and listed. Idempotent.
Usage: python patch_v7100bh.py [selftest]"""
import re, sys, hashlib
TEX = "hh_preliminary_analysis.tex"
E = [
(r"\textbf{Reading via measure-theoretic SIGNPOST}", r"\textbf{Navigating by the measure-theoretic SIGNPOST}", 1),
(r"\textbf{Why it reads this way.}", r"\textbf{Why it is built this way.}", 1),
(r"the same storm and fog hours, read against matched dry hours", r"the same storm and fog hours, set against matched dry hours", 1),
(r"the figure records the Gaussian reading on which", r"the figure records the Gaussian fit on which", 1),
(r"the ramp is a reading of a few heavy-tailed days by a Gaussian likelihood", r"the ramp is what a Gaussian likelihood makes of a few heavy-tailed days", 1),
(r"withdraws the ramp reading of (ii)", r"withdraws the ramp interpretation of (ii)", 1),
(r"is a Gaussian-likelihood reading of a few extreme days", r"is an artefact of a Gaussian likelihood fitted to a few extreme days", 1),
(r"pre-register the placebo set so that", r"fix the placebo set in advance so that", 1),
(r"so the 10~m KSAV reading stands in for", r"so the 10~m KSAV observation stands in for", 1),
(r"so the open-road reading rests on", r"so the open-road assumption rests on", 1),
(r"on which the surface-layer inputs are closed", r"on which every surface-layer input is fixed by observation", 1),
(r"where the surface-layer inputs are closed", r"where every surface-layer input is fixed by observation", 1),
(r"the monthly reading is the remark below", r"the month-by-month account is the remark below", 1),
(r"which is the no-step reading of \tabref{tab:tadawin}", r"which is the no-step outcome of \tabref{tab:tadawin}", 1),
(r"the offset re-reading of the same shares is \tabref{tab:so2place}", r"the same shares, recomputed after the offset correction, are in \tabref{tab:so2place}", 1),
(r"that reading is \secref{sec:s844}", r"that placement is the subject of \secref{sec:s844}", 1),
(r"are read against each other in \tabref{tab:so2place}", r"are set against each other in \tabref{tab:so2place}", 1),
(r"its identity is read from the emissions inventory", r"its identity is taken from the emissions inventory", 1),
(r"the re-zero months read from the monthly floor", r"the re-zero months identified from the monthly floor", 1),
(r"conditions the SO$_2$ reading as it does the PM one", r"conditions the SO$_2$ record as it does the PM one", 1),
(r"the fresh-plume rule of p.~990 read on this record", r"the fresh-plume rule of p.~990 applied to this record", 1),
(r"510138/519216 classifier events from 2025Q4, not read", r"510138 and 519216 classifier events from 2025Q4, not interpreted", 1),
(r"8--43 h per window and read nothing", r"8--43 h per window and show no signal", 1),
(r"the downslope cells read nothing,", r"the downslope cells show no signal,", 1),
(r"1--5 October, read by \repofile{hh_tada_capture_ingest.py}", r"1--5 October, parsed by \repofile{hh_tada_capture_ingest.py}", 1),
(r"\tabref{tab:tadawin} can read it against $\mathcal W$", r"\tabref{tab:tadawin} can set it against $\mathcal W$", 1),
(r"the test is read in both directions, since", r"the test is two-sided, since", 1),
(r"before the wind alignment the same cells read $-1.15", r"before the wind alignment the same cells gave $-1.15", 1),
(r"Mercer read $1.54$ \emph{below}", r"Mercer ran $1.54$ \emph{below}", 1),
(r"the gate-side site read $1.54$ below", r"the gate-side site ran $1.54$ below", 1),
(r"the receptors read less on the Garden City bearing", r"the receptors record less on the Garden City bearing", 1),
(r"The remarks that read this table", r"The remarks that interpret this table", 1),
(r"both directions listed E/W or N/S.", r"each direction on its own row, east before west and north before south.", 1),
(r"Jimmy DeLoach ext.; I-16/I-95; SR~307 overpass", r"Jimmy DeLoach extension; I-16 at I-95 interchange; SR~307 overpass", 1),
(r"I-516/SR~25/SR~21/US~80 junction", r"junction of I-516, SR~25, SR~21 and US~80", 2),
(r"SR~17/Jimmy DeLoach", r"SR~17 (Jimmy DeLoach)", 1),
(r"SR~25/US~17", r"SR~25 (US~17)", 1),
(r"a before/after year", r"a before-and-after year", 1),
(r"the dichotomy heavy-tailed/Gaussian", r"the dichotomy heavy-tailed versus Gaussian", 1),
(r"inputs $=$ AERMET/AERMINUTE items", r"inputs $=$ AERMET and AERMINUTE items", 1),
(r"so day/night contrasts at 1002", r"so day--night contrasts at 1002", 1),
(r"by day/night $\Rightarrow$", r"by day and by night $\Rightarrow$", 1),
(r"Day/night variation of", r"Day--night variation of", 1),
(r"which Turner/Golder is", r"which the Turner--Golder scheme is", 1),
(r"ISD $T$/sky cover", r"ISD $T$ and sky cover", 1),
(r"(convective/stable)", r"(convective, then stable)", 1),
(r"stability S/N/U,", r"stability S, N, U,", 1),
(r"the Main~St/Louisville path", r"the Main~St--Louisville path", 2),
(r"(London M25/A2:", r"(London M25--A2:", 1),
(r"county's one FRM/FEM PM$_{2.5}$ record", r"county's one FRM or FEM PM$_{2.5}$ record", 1),
(r"$\Leftarrow$ FRM/FEM record", r"$\Leftarrow$ FRM or FEM record", 1),
(r"county FRM/FEM PM$_{2.5}$ sites", r"county FRM or FEM PM$_{2.5}$ sites", 1),
(r"rows in ctrl25/pre26/post26 against", r"rows in ctrl25, pre26 and post26 against", 1),
(r"covered in ctrl25/pre26/post26 (79 each)", r"covered in ctrl25, pre26 and post26 (79 each)", 1),
(r"three more on I-16/I-516,", r"three more on I-16 and I-516,", 1),
(r"a year earlier (y/y);", r"a year earlier (year on year, y-o-y);", 1),
(r"Grange y/y ratios", r"Grange y-o-y ratios", 1),
(r"seq.\ and y/y ratios", r"seq.\ and y-o-y ratios", 1),
(r"& $p$ & y/y & 5--95\% pre", r"& $p$ & y-o-y & 5--95\% pre", 1),
(r"NAICS 484/493/488/482/483 or SIC 42xx/40xx/44xx/4731", r"NAICS 484, 493, 488, 482 or 483, or SIC 42xx, 40xx, 44xx or 4731", 1),
(r"Form~71 current/historical and", r"Form~71 current and historical and", 1),
(r"Kayton/Frazier", r"Kayton--Frazier", 1),
(r"Liberty City/Summerside", r"Liberty City--Summerside", 1),
(r"PM$_{2.5}$/O$_3$/SO$_2$", r"PM$_{2.5}$, O$_3$ and SO$_2$", 1),
(r"510138/519216 confirmed", r"510138 and 519216 confirmed", 1),
(r"path/great-circle 2.6", r"path-to-great-circle ratio 2.6", 1),
(r"AQS 0021/1002 series", r"AQS 0021 and 1002 series", 1),
(r"Port of Los Angeles / Long Beach Clean Truck", r"Ports of Los Angeles and Long Beach Clean Truck", 1),
(r"Ocean Terminal calls 504/451/251/101/158 by FY", r"Ocean Terminal calls of 504, 451, 251, 101 and 158 in FY22--26", 2),
(r"SR~21 Spur/Brampton Rd", r"SR~21 Spur at Brampton Rd", 1),
(r"SR~307/Bourne", r"SR~307 at Bourne", 1),
(r"SR~404 Spur/I-16", r"SR~404 Spur at I-16", 1),
(r"in 374/712 PM$_{2.5}$ hours", r"in 374 of 712 PM$_{2.5}$ hours", 1),
(r"the \arefmark{A2}/\chkref{C5} variance step", r"the \arefmark{A2} and \chkref{C5} variance step", 1),
(r"\chkref{C4}/\chkref{C9} at wv", r"\chkref{C4} and \chkref{C9} at wv", 1),
(r"single/dual)", r"single or dual)", 1),
(r"(61103/61104, 2014--)", r"(61103 and 61104, 2014--)", 1),
(r"nonlinear/non-Gaussian", r"nonlinear, non-Gaussian", 1),
(r"$(y,n,m,\mathrm{Port},\mathrm{Adv},\mathrm{Smoke},\mathrm{Win})$", r"$(y,n,m,\allowbreak\mathrm{Port},\allowbreak\mathrm{Adv},\allowbreak\mathrm{Smoke},\allowbreak\mathrm{Win})$", 1),
(r"\stripes\begin{tabular}{@{}p{.30\columnwidth}p{.26\columnwidth}p{.14\columnwidth}p{.16\columnwidth}@{}}\toprule \headrow event & document & date & sensitivity",
 r"\stripes\begin{tabular}{@{}>{\raggedright\arraybackslash}p{.30\columnwidth}>{\raggedright\arraybackslash}p{.26\columnwidth}>{\raggedright\arraybackslash}p{.14\columnwidth}>{\raggedright\arraybackslash}p{.16\columnwidth}@{}}\toprule \headrow event & document & date & sensitivity", 1),
]
DLW_OLD = r"\dlw{\textsc{Network shift}, 27 stations, three baselines."
DLW_NEW = r"""\dlw{\textsc{Network shift}, eleven stations, three baselines. For each Drakewell station $s$ with $\ge4$ weekday-weeks in both windows and a heavy share of at least $0.02$ (the classification guard sets twelve stations aside, the camera site 510138 among them, and four more are too thin to model), $y_{sb}=\log\bar H_{s,\mathrm{post26}}-\log\bar H_{s,b}$ on weekly heavy (FHWA 8--13) volume. The sampling variance of each window mean comes from the stationary bootstrap \cite{politisromano1994}, geometric blocks of mean three weeks wrapped circularly, because 19 of 61 station-windows have lag-2 autocorrelation above $0.2$, a dependence that an AR(1) inflation would not see; the plug-in rule of Politis and White in its corrected form \cite{pattonpolitiswhite2009}, evaluated on the pooled weekly $\rho_1=0.14$ and on $\rho_2=0.2$ at $n=12$ weeks, puts the variance-optimal mean block at $1.0$--$1.7$ weeks, so three weeks errs toward the lag-2 dependence and the shorter block is the pre-registered sensitivity (\repofile{literature/METHOD_NOTES_v1_add_CY.md}). $\theta_s\sim N(\mu_b,\tau_b^2)$, flat $\mu_b$, half-Cauchy$(0.25)$ on $\tau_b$, with the $\tau$ step carrying the log-grid Jacobian whose omission simulation-based calibration exposed (\secref{sec:modelchecks}{\S7.6}; \cite{talts2018}). Against pre26: $\mu=+0.022$ $[-0.015,\,0.057]$ and $\tau=0.040$ $[0.013,\,0.088]$; one station's interval excludes zero, 290189 on the far interstate at 33~km ($+0.047$ $[0.019,\,0.074]$), three more on or beside the connector side have $\Pr(\theta_s>0)>0.95$ with intervals that touch zero (510700, 510129 and Louisville 510649), and none moves down $\Rightarrow$ in its first twelve weeks the connector did not shift weekday heavy volume across the network relative to the eleven weeks before it, and the between-station spread it leaves is about four per cent, small and not zero. Against ctrl25: $\mu=+0.002$ $[-0.094,\,0.097]$, $\tau=0.145$ $[0.088,\,0.249]$; up: Brampton 510107 $+0.16$ $[0.10,\,0.22]$, Grange 511113 $+0.17$ $[0.10,\,0.24]$, I-516 at W~Bay 510129 $+0.09$ $[0.04,\,0.15]$ (7 post weeks); down: Louisville $-0.12$ $[-0.19,\,-0.05]$, SR~404 Spur 519216 $-0.29$ $[-0.41,\,-0.16]$. Against summer24: $\tau=0.154$ $[0.095,\,0.270]$; Louisville $+0.22$ $[0.11,\,0.33]$, Grange $+0.19$, 510129 $+0.22$; SR~404 Spur $-0.21$. Finding: the between-year dispersion at $\tau$ is three to four times the between-street dispersion; Louisville's sign reverses between the two prior summers, so its ctrl25 contrast belongs to the year, as \tabref{tab:tadawin} already shows; the one relation that holds against both prior summers is the approach pair up and the SR~404 Spur down, and pre26 places both before 15~July. Set aside: 510138 (I-516 at SR~204, camera site, heavy share $0.8\%$) until its classifier record is checked; direction channels are summed; 510129 stands on seven post weeks; Fig.~\ref{fig:networkprofile} draws the diurnal profiles and their JS distances.}{\repofile{hh_drakewell_compact.py} v0.1; \repofile{hh_network_shift.py} v0.1.6; \repofile{network_shift_stdout_v6.txt}; \repofile{met/hh_network_shift_v1.csv}; \repofile{met/hh_network_shift_pooled_v1.csv}; \repofile{met/hh_network_shift_pooled_jacobian_check_v1.csv}; \repofile{met/drakewell_station_geometry_v1.csv}}"""
BIB_AFTER = r"\bibitem{politisromano1994}"
BIB_NEW = r"\bibitem{pattonpolitiswhite2009} A. Patton, D. N. Politis and H. White, ``Correction to `Automatic block-length selection for the dependent bootstrap' by D. Politis and H. White,'' \emph{Econometric Reviews}, vol.~28, no.~4, pp.~372--375, 2009."
CHANGELOG = r"% v7.100bh (2026-10-15, chat v1.0.25): 8.2 Network-shift dlw restated on hh_network_shift v0.1.6 (the ba clause had landed in a changelog comment; pre26 tau 0.040 [0.013, 0.088] replaces 0.013 and `nil'), PPW-2009 block-length check and bibitem; ban batch 4 (32 recompositions); slash batch 4 (47 prose slashes; tab:screen one row per direction); tab:openings raggedright; state-tuple allowbreak."
RX = re.compile(r"^(?P<name>.*?) (?P<kind>heavy|total), (?P<d1>E|N) / (?P<d2>W|S) & \$2\\times(?P<wk>\d+)\$ wk & --- \$\\cdot\\,(?P<a1>[\d.]+)/(?P<a2>[\d.]+)\\cdot(?P<b1>[\d.]+)/(?P<b2>[\d.]+)\$ & \$(?P<r1>[\d.]+)\$ / \$(?P<r2>[\d.]+)\$ & (?P<g1>\$>\$)?(?P<l1>\d+) / (?P<g2>\$>\$)?(?P<l2>\d+)(?P<bd> bd)? & \$1\\cdot(?P<c1>[\d.]+)/(?P<c2>[\d.]+)\\cdot(?P<e1>[\d.]+)/(?P<e2>[\d.]+)\\cdot(?P<f1>[\d.]+)/(?P<f2>[\d.]+)\$ & (?P<unit>.*)\\\\$")
DN = {"E": "east", "W": "west", "N": "north", "S": "south"}
def split_row(line):
    m = RX.match(line)
    if not m: return None
    g = m.groupdict(); out = []
    for i, d in enumerate([g["d1"], g["d2"]], 1):
        lag = (g["g%d" % i] or "") + g["l%d" % i] + " bd"
        head = "%s %s, %s" % (g["name"], g["kind"], DN[d]) if i == 1 else "\\quad " + DN[d]
        out.append("%s & $%s$ wk & --- $\\cdot\\,%s\\cdot%s$ & $%s$ & %s & $1\\cdot%s\\cdot%s\\cdot%s$ & %s\\\\" % (
            head, g["wk"], g["a%d" % i], g["b%d" % i], g["r%d" % i], lag, g["c%d" % i], g["e%d" % i], g["f%d" % i], g["unit"] if i == 1 else ""))
    return "\n".join(out)
def sha(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
def apply(T):
    log = []; skipped = []
    for old, new, n in E:
        c = T.count(old)
        if c == 0 and new in T: log.append("  present  " + old[:60]); continue
        if c != n: skipped.append("%s (found %d, expected %d)" % (old[:70], c, n)); continue
        T = T.replace(old, new); log.append("  %d x  %s" % (c, old[:60]))
    L = T.split("\n"); k = 0
    for i, line in enumerate(L):
        s = split_row(line)
        if s: L[i] = s; k += 1
    T = "\n".join(L); log.append("  tab:screen rows split: %d (expect 6, or 0 if already split)" % k)
    if DLW_OLD in T:
        L = T.split("\n"); hits = [i for i, x in enumerate(L) if x.startswith(DLW_OLD)]
        if len(hits) == 1: L[hits[0]] = DLW_NEW; T = "\n".join(L); log.append("  8.2 network dlw replaced at L%d" % (hits[0] + 1))
        else: skipped.append("network dlw: %d anchor lines" % len(hits))
    elif DLW_NEW.split(".")[0] in T: log.append("  present  network dlw")
    else: skipped.append("network dlw anchor absent")
    if "\\bibitem{pattonpolitiswhite2009}" not in T:
        L = T.split("\n"); hits = [i for i, x in enumerate(L) if x.startswith(BIB_AFTER)]
        if len(hits) == 1: L.insert(hits[0] + 1, BIB_NEW); T = "\n".join(L); log.append("  bibitem pattonpolitiswhite2009 after L%d" % (hits[0] + 1))
        else: skipped.append("bib anchor: %d" % len(hits))
    if "% v7.100bh" not in T:
        L = T.split("\n"); hits = [i for i, x in enumerate(L) if x.startswith("% v7.100bg")]
        if hits: L.insert(hits[-1] + 1, CHANGELOG); T = "\n".join(L); log.append("  changelog after L%d" % (hits[-1] + 1))
        else: skipped.append("changelog anchor % v7.100bg absent")
    return T, log, skipped
def run(path):
    raw = open(path, "rb").read(); crlf = b"\r\n" in raw; T0 = raw.replace(b"\r\n", b"\n").decode("utf-8")
    T, log, skipped = apply(T0)
    print("before %d lines %s" % (T0.count("\n") + 1, sha(T0))); print("\n".join(log))
    for s in skipped: print("  SKIP " + s)
    print("after %d lines %s; %d skipped" % (T.count("\n") + 1, sha(T), len(skipped)))
    if T != T0:
        out = T.replace("\n", "\r\n") if crlf else T
        open(path, "wb").write(out.encode("utf-8"))
def selftest():
    fx = "\n".join(["% v7.100bg x", r"Brampton 510107 heavy, E / W & $2\times57$ wk & --- $\cdot\,0.07/0.08\cdot0.15/0.15$ & $0.44$ / $0.44$ & 8 / 10 bd & $1\cdot0.48/0.47\cdot0.39/0.37\cdot0.16/0.15$ & week\\",
                    r"the Mercer read $1.54$ \emph{below} and Kayton/Frazier.", DLW_OLD + " rest}{x}", BIB_AFTER + " D. N. Politis."])
    T, log, sk = apply(fx); T2, log2, sk2 = apply(T)
    assert "heavy, east" in T and "\\quad west" in T and "0.07/0.08" not in T, T
    assert "Mercer ran" in T and "Kayton--Frazier" in T and "eleven stations" in T and "pattonpolitiswhite2009" in T and "% v7.100bh" in T
    assert T2 == T, "not idempotent"
    print("selftest ok: %d edits on fixture, second pass unchanged" % len([x for x in log if " x " in x]))
if __name__ == "__main__":
    selftest() if len(sys.argv) > 1 and sys.argv[1] == "selftest" else run(TEX)
