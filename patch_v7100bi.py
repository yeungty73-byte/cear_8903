#!/usr/bin/env python
r"""patch_v7100bi.py (2026-10-16, CEAR v1.0.25 -> v7.100bi). Rewrites 7.5 from `\lead{Scan-weighted TEMPO decay.}' to the line before
`\lead{Can the two counted roads account for' as SIGNPOST derivation panels, adds the foundation panel (eq:cone, tab:coincide), and moves
the neutral-slice panel and fig:neutralslice to just before \mappedsubsection{7.6} so that X_{s,t} (eq:xindex) is defined before it is used.
Anchors are line starts only. Idempotent. Usage: python patch_v7100bi.py [selftest]"""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"
B1 = r'''\begin{derivation}{Scan-count weighting of the TEMPO decay}
\dgoal{Decide whether weighting each TEMPO cell by its downwind scan count changes the corridor-scale verdict of Obs.~\ref{o:field}.}
\dl{\textsc{Stage.} Cells $c$ of \eqnref{eq:field}; windows ctrl25, pre26, post26 and all.}{\eqnref{eq:field}}
\dl{\textsc{Gauge.} Weighted nonlinear least squares on $\Delta_c=A\,e^{-\frac{d_c}{L}}+r_c$ with $w_c=\sqrt{n_c}$, $n_c$ the downwind scans in $c$.}{\repofile{hh_owed.py} \texttt{--only decay}}
\dl{\textsc{Oath.} A gate-local plume implies $L<10$~km and $\mathrm{NF}^P\approx1$, the values the estimator returns on the synthetic 6~km plume.}{validation line of \eqnref{eq:field}}
\dl{\textsc{Note.} Weighted $L$: $57\pm14$~km (ctrl25), $57\pm13$~km (post26), $111\pm42$~km (all); pre26 at the $200$~km bound.}{\repofile{hh_decay_weighted_v1.csv}}
\dl{\textsc{Note.} Weighted $\mathrm{NF}^P$: $+0.05$, $+0.11$, $+0.015$, $-0.12$, in the order of line~4.}{same}
\dl{\textsc{Staircase.} Unweighted to weighted, $L$ rises from $42.5$ to $57$~km (ctrl25) and from $47.7$ to $57$~km (post26); the all-window $L$ moves from $112.8$ to $111$~km, inside one standard error.}{Obs.~\ref{o:field}(iv)--(v)}
\dl{\textsc{Status.} $\min L_w=57\gg10$ and $\max|\mathrm{NF}^P_w|=0.12\ll1$ $\Rightarrow$ a gate-local plume is rejected under either weighting; \stmtref{S10} is unchanged, as \mremref{R10} records.}{3, 4, 5, 6\dqed}
\end{derivation}'''
B2 = r'''\begin{derivation}{Stability class as a source-type discriminant}
\dgoal{Derive what the Turner class can and cannot discriminate, then test the derived signature on \tabref{tab:pgclass}.}
\dl{\textsc{Stage.} Turner class $k\in\{\text{A--B},\ \text{C--D},\ \text{E--G}\}$ from KSAV 10~m wind, insolation and cloud; non-calm, smoke-free hours.}{\cite[p.~49]{turner1970}}
\dl{\textsc{Oath} (source type). Ground-level sources reach their maximum ground concentration in stable conditions; an elevated stack reaches its maximum under unstable conditions and in fumigation.}{\cite[p.~44]{turner1970}}
\dl{\textsc{Oath} (mixing). $\sigma_z$ is smallest in E--G $\Rightarrow$ a near-surface source contributes most there.}{\cite[Ch.~18]{seinfeld2016}; \cite[Ch.~3--4]{schulte2018}}
\dl{\textsc{Oath} (convection). In the mixed layer, dispersion by thermals is described only in $w_*$-scaled variables, and the Gaussian footprint has no validity there.}{\cite[pp.~750--751]{stull2015}}
\dl{\textsc{Note} (thermal speed). $W\approx\sqrt{\frac{|g|\,z_i\,(\theta_{vp}-\theta_{ve})}{C_w\,T_{ve}}}$ with $C_w\approx5$; $z_i=1$~km and a 2~K excess give $W\approx3.65$~m\,s$^{-1}$, the order of the 2--5~m\,s$^{-1}$ surface wind.}{\cite[p.~665]{stull2015}}
\dl{$\therefore$ A midday road plume rises past the 2~m inlet within tens of metres; a near-zero A--B increment does not imply an absent source.}{4, 5}
\dl{\textsc{Note} (inputs). The similarity profiles hold only in the lowest 10--15\% of the boundary layer, $L$ is not routinely measured, and above that layer the convective wind is nearly uniform with height.}{\cite[p.~772]{seinfeld2016}}
\dl{$\therefore$ The 10~m KSAV wind represents the transporting wind at the midday maximum and not at the stable night, the hours \tabref{tab:refit} misfits.}{7}
\dl{\textsc{Note} (theory). Statistical theory licenses the Gaussian $\sigma_y$ at any height and $\sigma_z$ only in the early travel of an elevated release; a ground-level line source is the excluded case.}{\cite[p.~875]{seinfeld2016}}
\dl{$\therefore$ The kernel's stability misfit lies in $\sigma_z$, the one spread term whose support is empirical only.}{9}
\dl{\textsc{Note} (coast). Onshore flow grows a thermal internal boundary layer whose depth rises with the square root of fetch; the sea-breeze head is about twice the 0.5--1~km feeder flow.}{\cite[p.~671]{stull2015}}
\dl{$\therefore$ On onshore afternoons $z_i$ depends on wind direction; the kernel's single $z_i$ omits that dependence, and the sea-breeze predicate of \chkref{C12} encodes it.}{11}
\dl{\textsc{Note} (geometry). At an open-road site Gaussian and CFD results agree, while a street canyon raised NO$_2$ up to fivefold; the west-side blocks are one and two storeys on wide lots, the open-road case.}{\cite[p.~271]{mensink2021}; \cite[p.~112]{schulte2018}}
\dl{\textsc{Invite.} Signature of a weakening road source against baseline $b$: $\Delta_{s,k}:=\mathrm{inc}^{\mathrm{post26}}_{s,k}-\mathrm{inc}^{b}_{s,k}<0$ and $|\Delta_{s,\text{E--G}}|>|\Delta_{s,\text{C--D}}|>|\Delta_{s,\text{A--B}}|$.}{2, 3}
\dl{\textsc{Staircase} ($b=$ ctrl25). og $-1.9$, $-2.4$, $-3.3$; wv $-0.8$, $-2.1$, $-2.7$ across A--B, C--D, E--G: monotone.}{\tabref{tab:pgclass}}
\dl{\textsc{Staircase} ($b=$ pre26). og $-0.3$, $-1.5$, $-0.5$; wv $-0.6$, $-1.9$, $-0.6$: not monotone.}{\tabref{tab:pgclass}}
\dl{\textsc{Note.} pre26 increments lie within $\pm0.5$ of zero in every class; ctrl25 embeds the summer seasonality that \chkref{C5} bounds; hh stands on 12--43 port hours per cell and is not interpreted.}{\tabref{tab:pgclass}}
\dl{\textsc{Status.} The signature of line~14 holds against ctrl25, where \chkref{C5} confounds it, and fails against pre26 $\Rightarrow$ the class split does not by itself place the change at a road; \stmtref{S13} rests on its wind-speed evidence alone. The contrasts are descriptive, on the scale of \tabref{tab:did}, not the conditioned $\delta_s$ of \tabref{tab:model}.}{15, 16, 17\dqed}
\end{derivation}'''
B3 = r'''\begin{equation}\label{eq:cone}\begin{aligned}
d(a,b)&=\min\bigl(|a-b|,\ 360^\circ-|a-b|\bigr),\\
\mathrm{Up}_{s,r}(t)&:\Leftrightarrow d(\theta_t,\,b_{s,r})<45^\circ,\qquad \mathrm{Down}_{s,r}(t):\Leftrightarrow d(\theta_t,\,b_{s,r}+180^\circ)<45^\circ,
\end{aligned}\end{equation}
with $\theta_t$ the direction the hour's wind blows from and $b_{s,r}$ the bearing from receptor $s$ to counting station $r$.
\begin{table*}[t]\centering\scriptsize\caption{Counted traffic against receptor excess, before any kernel: geometry of each receptor--station cell and the timing coefficient $\beta_{s,r,\ell}$ (slope of $\varepsilon_{s,t}$ on the standardised heavy count $H_{r,t-\ell}$, $\mu$g\,m$^{-3}$ per standard deviation; day-block bootstrap 95\%, $B=300$; all smoke-free, non-calm hours). Receptor coordinates are trilaterated from the station distances of \repofile{met/drakewell_station_geometry_v1.csv} (16 stations, residual $\le3$~m); port overlap is the number of degrees of the $\pm45^\circ$ upwind cone of \eqnref{eq:cone} inside the port sector $[320^\circ,020^\circ]$ (61 degrees in all). Source: \repofile{diurnal_align_stdout_v3.txt}, \repofile{met/hh_diurnal_align_v1.csv}, \repofile{met/hh_diurnal_align_cond_v1.csv}. \takeaway{Traffic and og's PM$_{2.5}$ rise and fall together hour by hour, but every station lies on og's port bearing; the two cells free of that bearing, Louisville Road seen from wv and from hh, show the coincidence only in light wind.} \tabback{sec:exact}{7.5\ Local computations completed after the checks}}\label{tab:coincide}
\stripesmetx\begin{tabular}{@{}llrrrrcrrc@{}}\toprule
\headrow receptor & station & $b_{s,r}$ & km & port overlap & $\beta_0$ & 95\% & $\beta_3$ & $\beta_0\mid u<3$ & 95\%\\\midrule
og & 510649 Louisville & $14^\circ$ & 2.74 & 52 & $0.175$ & $[0.074,\ 0.289]$ & $0.123$ & $0.287$ & $[0.124,\ 0.469]$\\
og & 510107 Brampton & $352^\circ$ & 6.18 & 61 & $0.146$ & $[0.029,\ 0.293]$ & $0.107$ & $0.244$ & $[0.045,\ 0.526]$\\
og & 510129 I-516 & $353^\circ$ & 4.11 & 61 & $0.211$ & $[0.089,\ 0.375]$ & $0.152$ & $0.368$ & $[0.134,\ 0.597]$\\
wv & 510649 Louisville & $112^\circ$ & 2.04 & 0 & $0.121$ & $[-0.022,\ 0.279]$ & $0.045$ & $0.296$ & $[0.076,\ 0.497]$\\
wv & 510107 Brampton & $8^\circ$ & 2.73 & 58 & $0.147$ & $[-0.005,\ 0.344]$ & $0.089$ & $0.282$ & $[0.031,\ 0.605]$\\
wv & 510129 I-516 & $46^\circ$ & 0.96 & 20 & $0.133$ & $[-0.046,\ 0.329]$ & $0.064$ & $0.376$ & $[0.124,\ 0.750]$\\
hh & 510649 Louisville & $184^\circ$ & 1.01 & 0 & $0.037$ & $[-0.182,\ 0.259]$ & $0.037$ & $0.262$ & $[0.008,\ 0.560]$\\
hh & 510107 Brampton & $327^\circ$ & 2.94 & 53 & $0.021$ & $[-0.195,\ 0.261]$ & $0.027$ & $0.170$ & $[-0.085,\ 0.436]$\\
hh & 510129 I-516 & $288^\circ$ & 1.34 & 14 & $-0.070$ & $[-0.343,\ 0.169]$ & $-0.062$ & $0.084$ & $[-0.190,\ 0.427]$\\\bottomrule\end{tabular}\end{table*}
\begin{derivation}{Foundation: does counted traffic coincide with receptor PM$_{2.5}$ as dispersion requires?}
\dgoal{Before any kernel is fitted, decide whether the hours in which the counted roads see more heavy traffic are the hours in which the receptors downwind of them record more PM$_{2.5}$, and whether that coincidence has the geometry only dispersion produces.}
\dl{\textsc{Stage.} $s\in\{\text{og},\text{wv},\text{hh}\}$; $r\in\{510649,\,510107,\,510129\}$; $t$ the smoke-free, non-calm hours; receptor coordinates trilaterated, residual $\le3$~m.}{\tabref{tab:coincide}}
\dl{\textsc{Note} (state). $H_{r,t}$ is the daily FHWA 8--13 count times the hour's share of all-vehicle volume, less its month-by-hour mean; its hourly shape is all-vehicle timing and its day-to-day variation is heavy, not an hourly heavy count.}{\repofile{hh_diurnal_align.py}}
\dl{\textsc{Invite.} $\mathrm{Up}_{s,r}(t)$ and $\mathrm{Down}_{s,r}(t)$ as in \eqnref{eq:cone}.}{definition}
\dl{\textsc{Gauge.} $\beta_{s,r,c,\ell}$: slope of $\varepsilon_{s,t}$ on standardised $H_{r,t-\ell}$ inside cone $c$, $\ell\in\{-3,\dots,3\}$, paired day-block bootstrap, $B=300$.}{\cite{kunsch1989}; \repofile{hh_traffic_coincidence.py}}
\dl{\textsc{Oath} D1 (timing). $\beta_{s,r,\cdot,0}>0$, and $\beta$ falls as $\ell$ grows.}{dispersion: emission precedes arrival}
\dl{\textsc{Oath} D2 (direction). $\beta_{\mathrm{Up}}-\beta_{\mathrm{Down}}>0$, with $\beta_{\mathrm{Down}}\approx0$.}{a plume reaches only downwind receptors}
\dl{\textsc{Oath} D3 (order). $\beta_{\mathrm{Up},0}-\beta_{\mathrm{Up},-3}>0$: traffic three hours later does not predict the present hour.}{a cause precedes its effect}
\dl{\textsc{Oath} D4 (range). PM$_{2.5}$ mass shows little or no trend with distance from a road, and ultrafine number reaches background 300~m downwind by day.}{\cite{karner2010}; \cite{zhu2002}}
\dl{$\therefore$ At 1--6~km a road's PM$_{2.5}$ increment is admissible only where mixing is weakest: $\beta_{\mathrm{Up}\mid\text{stable}}>\beta_{\mathrm{Up}\mid\text{unstable}}$.}{8; \cite[p.~44]{turner1970}}
\dl{\textsc{Pigeonholes.} Nine receptor--station cells $\times$ three cones $\times$ seven lags.}{\tabref{tab:coincide}}
\dl{\textsc{Note} (geometry). At og every upwind cone holds 52--61 of the 61 port-sector degrees; the cells with no port overlap are wv--510649 and hh--510649.}{\tabref{tab:coincide}}
\dl{$\therefore$ At og a positive D2 cannot separate the road from the terminal; only the two port-free cells can establish the road.}{6, 11}
\dl{\textsc{Staircase} (D1). At og $\beta_0$ excludes zero at all three stations and falls by $\ell=3$; at wv and hh every $\beta_0$ interval includes zero.}{\tabref{tab:coincide}}
\dl{\textsc{Staircase} (wind). In $u<3$~m\,s$^{-1}$, $\beta_0$ excludes zero in seven of nine cells, both port-free cells among them; at og it is near zero in 3--5~m\,s$^{-1}$ and positive again above 5~m\,s$^{-1}$.}{\repofile{met/hh_diurnal_align_cond_v1.csv}}
\dl{$\therefore$ At og $\beta$ is not monotone in $u$, which a single road diluted as $U^{-1}$ does not produce; a shared clock or a second source at higher wind fits it.}{14}
\dl{\textsc{Tab} (cost). One pass over the hours per station; $9\times3\times7$ slopes per bootstrap draw; minutes on the analysis machine.}{\repofile{hh_traffic_coincidence.py}}
\dl{\textsc{Status.} Not established. D1 holds at og, where it coincides with the port bearing; D2, D3 and D4 are untested; the port-free light-wind cells, where D1 already appears, decide it, under the rule fixed in \repofile{literature/METHOD_NOTES_v1_add_CZ.md}. Every later line that uses $X_{s,t}$ (\eqnref{eq:xindex}) inherits this status.}{12, 13, 14, 15\dqed}
\end{derivation}'''
B4 = r'''\begin{derivation}{The neutral slice: dose, indicator or neither}
\dgoal{On the hours where every surface-layer input of the kernel is fixed by observation, decide whether each receptor's response to $X_{s,t}$ (\eqnref{eq:xindex}) is a dose, an indicator of road bearing, or neither.}
\dl{\textsc{Stage.} Turner class D, $u\ge5$~m\,s$^{-1}$, $z_0=0.3$~m: og 2,468~h, hh 984~h, wv 2,319~h.}{\repofile{met/hh_bridge_neutral_sector_v1.csv}}
\dl{\textsc{Note} (closure). $\sigma_w=1.25\,u_\ast\left(1-\frac{z}{2h}\right)$, with $u_\ast$ from the logarithmic profile, exact only in neutral hours $\Rightarrow$ $\sigma_w=0.77$--$1.16$~m\,s$^{-1}$ from KSAV alone.}{\cite[pp.~718, 750]{stull2015}}
\dl{\textsc{Note} (domain). Class D is ``overcast conditions with a wind speed of 7~m\,s$^{-1}$'' $\Rightarrow$ the slice is the domain of line~2.}{\cite[p.~49]{turner1970}}
\dl{\textsc{Note} (kernel). $\sigma_z=h_0+\frac{\sigma_w x}{U}$; the vehicle-height spread $h_0$ bounds the kernel near the road, and the parallel-wind regularisation errs by under 25\% as $\theta\to90^\circ$.}{\cite[pp.~87, 104]{schulte2018}}
\dl{\textsc{Gauge} (rule fixed before the run). With $r_D$ the tercile ratio of slopes inside class D and $r_{\mathrm{all}}$ the all-class ratio: $(r_D<3)\wedge(r_{\mathrm{all}}>10)\Rightarrow$ bridge; $r_D\ge10\Rightarrow\neg u_\ast$; otherwise undecided.}{\repofile{hh_bridge_neutral.py}}
\dl{\textsc{Staircase} (linear $X$). $r_D=1.5,\ 1.3,\ 2.1$ against $r_{\mathrm{all}}=1995,\ 96,\ 338$ at og, hh, wv $\Rightarrow$ bridge at all three; the slope excludes zero only at wv, $4.9\ [2.0,\,7.9]$ per unit $X$.}{\repofile{met/hh_bridge_neutral_summary_v1.csv}}
\dl{\textsc{Oath} (linearity) fails. $\frac{\partial^2 y}{\partial X^2}<0$ at all three receptors: lower-five-decile slopes 35--186 against upper-five 2--3 $\Rightarrow$ the slopes of line~6 depend on scale.}{decile check, \repofile{hh_bridge_neutral.py}}
\dl{\textsc{Staircase} ($\log_{10}X$). wv: decile slopes agree within a factor 1.4; slope $0.47\ (0.25,\,0.67)$ per decade; tercile ratio 2.0 $\Rightarrow$ linear. og: decile slopes 0.54 and 0.06, concave. hh: undecided on 984~h.}{\repofile{met/hh_bridge_neutral_log_summary_v1.csv}}
\dl{\textsc{Staircase} ($x=X\,(X+X_{\mathrm{half}})^{-1}$). wv: $X_{\mathrm{half}}=0.014$, slope $1.14\ (0.59,\,1.65)$, tercile ratio 1.6 $\Rightarrow$ linear. og: $X_{\mathrm{half}}$ at the grid floor $1.3\times10^{-4}$; nine deciles flat above $x=0.75$; the lowest decile $0.67$ below them.}{\repofile{met/hh_bridge_neutral_sat_summary_v1.csv}}
\dl{$\therefore$ At og near-zero $X$ marks the hours the wind is off the two roads: the shape of an indicator, not a dose.}{8, 9}
\dl{\textsc{Invite} (rule fixed before the run). $\Delta$: exposed minus lowest decile; $\beta$: slope within exposed hours per decade of $X$. Indicator $:\Leftrightarrow 0\notin\mathrm{CI}(\Delta)\wedge0\in\mathrm{CI}(\beta)$; dose $:\Leftrightarrow 0\notin\mathrm{CI}(\beta)$.}{\repofile{literature/METHOD_NOTES_v1.md} (CS)}
\dl{\textsc{Note.} og: $\Delta=0.59\ (0.16,\,1.09)$, $\beta=0.02\ (-0.30,\,0.32)$; wv: $\beta=0.51\ (0.20,\,0.81)$; hh: neither interval excludes zero.}{Fig.~\ref{fig:neutralslice}; \repofile{met/hh_bridge_neutral_sector_v1.csv}}
\dl{\textsc{Status.} og is an indicator, wv a dose, hh neither. The og indicator is the port-overlap of the foundation derivation (\tabref{tab:coincide}): from og the road bearing is the port bearing, so the og response is a direction and not a road volume, as \stmtref{S7} and \stmtref{S13} hold; \stmtref{S4} is unchanged.}{10, 12\dqed}
\end{derivation}'''
NEW872 = r'''\rowcolor{white}\multicolumn{8}{@{}p{.97\textwidth}@{}}{port hours per cell, og, wv and hh in that order: ctrl25 61--153, 67--201, 12--27; pre26 39--60, 41--64, ---; post26 40--89, 36--104, 36--43. Other-sector hours 108--732 per cell.}\\'''
FIGOLD = r'''weighting cells by $\sqrt{\text{scan count}}$ lengthens every identified $L$ ($57$, $57$, $111$~km)'''
FIGNEW = r'''weighting cells by $\sqrt{\text{scan count}}$ lengthens the ctrl25 and post26 $L$ to $57$~km and leaves the all-window $L$ at $111$~km'''
CL = r'''% v7.100bi (2026-10-16, chat v1.0.25): 7.5 from the scan-weighted TEMPO lead to the counted-road panel rewritten as four SIGNPOST derivation panels: TEMPO weighting (the `lengthens every identified L' claim corrected: the all-window L is unchanged); stability as source-type discriminant (the monotone signature holds against ctrl25 only, fails against pre26); the missing foundation -- traffic-receptor coincidence, eq:cone, tab:coincide, axioms D1-D4 (karner2010, zhu2002), status not established; the neutral slice moved after eq:xindex so X is defined before it is used, fig:neutralslice moved with it. fig:field caption and tab:pgclass footer slashes corrected.'''

A_TEMPO = r"\lead{Scan-weighted TEMPO decay.}"; A_STAB = r"\lead{Port-sector increment by stability class.}"
A_FIG = r"\begin{figure}[tp]\centering\figfile{fig_neutral_slice}"; A_NEXT = r"\lead{Can the two counted roads account for"
A_76 = r"\mappedsubsection{7.6"; A_FOOT = r"\rowcolor{white}\multicolumn{8}{@{}p{.97\textwidth}@{}}{port hours per cell (og / wv / hh)"
def one(L, a):
    h = [i for i, x in enumerate(L) if x.startswith(a)]
    if len(h) != 1: raise SystemExit("anchor %r: %d hits" % (a[:50], len(h)))
    return h[0]
def apply(T):
    if "Scan-count weighting of the TEMPO decay" in T: return T, ["already applied -- nothing done"]
    L = T.split("\n"); log = []
    i1, i2, i3, i4, i5 = one(L, A_TEMPO), one(L, A_STAB), one(L, A_FIG), one(L, A_NEXT), one(L, A_76)
    assert i1 < i2 < i3 < i4 < i5 and i3 == i2 + 1, (i1, i2, i3, i4, i5)
    fig = L[i3:i3 + 3]; assert fig[-1].startswith(r"\label{fig:neutralslice}"), fig[-1]
    mid = L[i3 + 3:i4]; k = [j for j, x in enumerate(mid) if x.startswith(A_FOOT)]
    if len(k) == 1: mid[k[0]] = NEW872; log.append("  tab:pgclass footer slashes recomposed")
    else: log.append("  SKIP tab:pgclass footer (%d hits)" % len(k))
    tail = L[i4:i5]
    out = L[:i1] + [B1, "", B2] + mid + [B3, ""] + tail + [B4] + fig + [""] + L[i5:]
    log.append("  L%d-%d replaced: TEMPO panel, stability panel; foundation panel before L%d; neutral-slice panel + figure moved before 7.6" % (i1 + 1, i4, i4 + 1))
    T2 = "\n".join(out)
    c = T2.count(FIGOLD)
    if c == 1: T2 = T2.replace(FIGOLD, FIGNEW); log.append("  fig:field caption corrected")
    else: log.append("  SKIP fig:field caption (%d hits)" % c)
    L2 = T2.split("\n"); h = [i for i, x in enumerate(L2) if x.startswith("% v7.100bh")]
    if h: L2.insert(h[-1] + 1, CL); log.append("  changelog after L%d" % (h[-1] + 1))
    else: log.append("  SKIP changelog (no % v7.100bh line)")
    return "\n".join(L2), log
def run():
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8")
    T2, log = apply(T); print("before %d lines %s" % (T.count("\n") + 1, hashlib.sha256(T.encode()).hexdigest()[:12])); print("\n".join(log))
    print("after %d lines %s" % (T2.count("\n") + 1, hashlib.sha256(T2.encode()).hexdigest()[:12]))
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
def selftest():
    fx = "\n".join(["% v7.100bh x", A_TEMPO + " old", "", A_STAB + " old", A_FIG, r"\caption{c}", r"\label{fig:neutralslice}\end{figure}", "",
                    A_FOOT + ": a / b}\\\\", "", A_NEXT + " $\delta_s$?} x", r"\begin{derivation}{x}", r"\end{derivation}", A_76 + "} y", "z"])
    T, log = apply(fx); T2, _ = apply(T)
    assert "Scan-count weighting" in T and "Foundation: does counted traffic" in T and "old" not in T and T2 == T
    assert T.index("The neutral slice: dose") > T.index(A_NEXT) and T.index(r"\label{fig:neutralslice}") < T.index(A_76) and "og / wv / hh" not in T
    print("selftest ok:", len(log), "edit groups; idempotent")
if __name__ == "__main__": selftest() if len(sys.argv) > 1 and sys.argv[1] == "selftest" else run()
