## old L232 -> now L245
```tex
242: L2 Traffic invariance at the connectors & $B_{10}$ of the multiregression dynamic model with against without a level shift at $\tau$ & Fig.~\ref{fig:mdmbf}, Fig.~\ref{fig:networkprofile}, \tabref{tab:openings} & On record; to be restated as $B_{10}$ with this rule. \\
243: L3 Route and appointment choice explaining L2 & Hierarchical multinomial logit of route choice on carrier gain $(\Delta t,\Delta\sigma)$, random effect by carrier & carrier-gain derivation panel; \tabref{tab:pending} & Formulated, not estimated: needs route-level truck speeds and gate times. \\
244: L4 HOLC grade $\to$ exposure $\to$ health in the four communities & BYM2 areal model with spatial+ deconfounding; posterior of the grade contrast & \tabref{tab:health}; perimeters by street & Descriptive only; awaiting street-level perimeters. \\
245: L5 Municipal measures with joint gain for carriers, drivers, residents & Measure $m$ admissible $:\Longleftrightarrow \Pr(\Delta U_g(m)>0\ \forall g\mid y)\ge0.95$ (Bayesian decision rule) & \tabref{tab:measures}, \tabref{tab:remedy} & No measure admissible while \stmtref{S4} is open; L1's NO$_2$ result points to timing measures (gate hours, appointments). \\ \hline
246: \end{tabular}
247: \end{table*}
248: \lead{Fact.} The Brampton Road Connector (\$126M, four lanes, Gate~3 to the interstate) opened 2026-07-15 to remove truck traffic and at-grade rail crossings from the neighbourhoods \cite{ajot2026,ustrucker2026}; the ``Brampton Road route to I-516'' had been listed as a main Port Authority route and a bottleneck by the regional freight committee since 2014 \cite[Table~4-15]{corempo2015}. Route adoption depends on the operational utility the route delivers to the driver, not on the route's existence; the modifier below makes the dependence exact.
```

## old L925 -> now L938
```tex
935: hh & 510649 Louisville & $184^\circ$ & 1.01 & 0 & $0.037$ & $[-0.182,\ 0.259]$ & $0.037$ & $0.262$ & $[0.008,\ 0.560]$\\
936: hh & 510107 Brampton & $327^\circ$ & 2.94 & 53 & $0.021$ & $[-0.195,\ 0.261]$ & $0.027$ & $0.170$ & $[-0.085,\ 0.436]$\\
937: hh & 510129 I-516 & $288^\circ$ & 1.34 & 14 & $-0.070$ & $[-0.343,\ 0.169]$ & $-0.062$ & $0.084$ & $[-0.190,\ 0.427]$\\\bottomrule\end{tabular}\end{table*}
938: \begin{table*}[tp]\centering\scriptsize\caption{The dispersion test of the foundation panel, fixed before the run (\textsc{Rule} line of the foundation panel, \S\ref{sec:exact}). \Dref{2} is $\beta_{\mathrm{Up}}-\beta_{\mathrm{Down}}$ in the cones of \eqnref{eq:cone}; \Dref{3} is $\beta_{\mathrm{Up},0}-\beta_{\mathrm{Up},-3}$, the present-hour slope less the slope on traffic three hours later; \Dref{4} is $\beta_{\mathrm{Up}\mid\text{stable}}-\beta_{\mathrm{Up}\mid\text{unstable}}$ (stable: 20--05~h local with $u<3$~m\,s$^{-1}$; unstable: 10--15~h). Paired day-block bootstrap 95\%, $B=300$; wind direction from the KSAV column \texttt{drct}. Verdict: dispersion $:\Leftrightarrow$ \Dref{1} $\wedge$ \Dref{2} $\wedge$ \Dref{3}; timing only $:\Leftrightarrow$ \Dref{1} $\wedge\neg$\Dref{2}; none $:\Leftrightarrow\neg$\Dref{1}, with \Dref{1} as in \tabref{tab:coincide} (\repofile{hh_traffic_coincidence.py}; \repofile{traffic_coincidence_stdout_v1.txt}; \repofile{met/hh_traffic_coincidence_verdict_v1.csv}). \takeaway{No cell passes the direction test. At wv every station gives more PM$_{2.5}$ when it lies downwind than when it lies upwind, and at og traffic three hours later predicts the present hour as well as traffic now: the coincidence is a shared clock, not a plume.} \tabback{sec:exact}{7.5\ Local computations completed after the checks}}\label{tab:coincidetest}
939: \stripesmetx\setlength\tabcolsep{4pt}\begin{tabular}{@{}llcccl@{}}\toprule
940: \headrow receptor & station & \Dref{2}: Up $-$ Down & \Dref{3}: lag 0 $-$ lead 3 & \Dref{4}: stable $-$ unstable & verdict\\\midrule
941: og & 510649 Louisville & $+0.007\ [-0.305,\ 0.283]$ & $-0.067\ [-0.133,\ 0.000]$ & $-0.001\ [-0.304,\ 0.257]$ & timing only\\
```

## old L1296 -> now L1309
```tex
1306: \dl{\textsc{Pigeonholes.} Every figure that pools over time, with its statistic, span and unit.}{\tabref{tab:aggaudit}}
1307: \dl{\textsc{Staircase.} Repaired audit (calendar-day blocks, fit on the supplied $\log_{10}X$). Composition: $\chi^2(\text{decile}\times\text{month})=409$ (og), $310$ (hh), $569$ (wv), all $p<10^{-6}$; month standardisation moves a decile mean by up to $0.42$ (og), $0.54$ (hh), $0.36$ (wv)~$\mu$g\,m$^{-3}$, beyond the $0.15$ tolerance at every receptor. On the standardised hourly contrast with 3-day blocks, $\Delta_{\mathrm{og}}$ falls from $0.59$ to $0.14\,[-0.43,0.59]$ while $\beta_{\mathrm{wv}}$ stays at $0.51\,[0.20,0.82]$ (the $0.23$ quoted from a fit through nine standardised decile means in v7.100bq was the wrong estimand and is superseded). Blocks: at 3-day blocks $\Delta_{\mathrm{og}}=0.59\,[0.04,1.11]$, $\Delta_{\mathrm{wv}}=0.53\,[0.12,0.90]$, $\Delta_{\mathrm{hh}}=0.81\,[-0.09,1.55]$; $\beta_{\mathrm{wv}}=0.51\,[0.20,0.84]$, $\beta_{\mathrm{og}}=0.02\,[-0.25,0.33]$, $\beta_{\mathrm{hh}}=0.15\,[-0.64,0.87]$. Westside: see the caption of Fig.~\ref{fig:westside} and \repofile{met/hh_westside_year_flags_v1.csv}.}{\repofile{aggaudit_A_stdout_v2.txt}; \repofile{aggaudit_B_stdout_v3.txt}; \repofile{met/hh_westside_year_flags_v1.csv}}
1308: \dl{\textsc{Status.} No figure tests a year-scale PM$_{2.5}$ claim from within-year hours; the annual means of Fig.~\ref{fig:westside} are drawn without intervals and the offset it reports is computed on 469 paired days. Each of the three shortfalls is listed with its remedy; until they run, the neutral-slice intervals, the night-grid intervals and the network-profile `ordinary year' stand as provisional.}{4, 5, 6, 9\dqed}
1309: \end{derivation}
1310: \begin{derivation}{Receptor measurement and calibration}
1311: \dgoal{State the observation model $p_j$ of each instrument and which contrasts it admits.}
1312: \dl{\textsc{Stage.} $j\in\{$PurpleAir og, wv, hh, ty; T640 at 1002; SO$_2$ analyser at 1002; anemometers KSAV and 1002$\}$; the fused Google field is not a receptor, because it resolves the gases and not PM$_{2.5}$ across the cluster (Fig.~\ref{fig:gaqres}), and enters only as a regional term under \arefmark{A3}.}{\repofile{met/aqs_monitors_chatham_v1.csv}}
```
