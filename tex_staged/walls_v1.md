# Prose walls, worst first (hh_wall_scaffold v0.1)

## L1129 [prose] 525 words -- \modref{M4
banned: closed

```tex
{\sloppy\lead{Traffic layer: fitted in \secref{sec:exact}{\S7.5 Local computations completed after the checks}.} \eqnref{eq:site} gains $\sum_{r\in\mathcal R}\omega_{s,r}(\met{m_t})\,H_{r,t}$, $\mathcal R=\{$SR~307, SR~21, SR~17 (Jimmy DeLoach), I-516, SR~25 (US~17), I-16, I-95, Brampton Road Connector$\}$ (Fig.~\ref{fig:map}), $H_{r,t}$ truck-hours below free flow on segment $r$ in hour $t$, $\omega_{s,r}$ the sector--speed--stability lookup evaluated at the bearing from $s$ to the segment centroid. Fitting it splits $\delta_s$ into a routing-explained part and a residual (\stmtref{S4}). The segment set is not of this report's making: in August 2014 the CORE MPO Freight Advisory Committee designated ``SR~307 to I-16,'' ``SR~307 to SR~21 to Jimmy DeLoach Pkwy to I-95'' and ``Brampton Road route to I-516'' as the main Port Authority routes and as bottleneck locations, and the same memorandum's count table puts truck shares at 7.9\% on I-16 at SR~307 (AADTT 4{,}509), 8.2\% on I-516 at SR~21 (2{,}650) and 4.2--6.6\% on I-516 at US~17 and SR~25 \cite[Table~4-15, p.~4-19; Table~2-3, p.~2-5]{corempo2015}. That memorandum is a system-level needs assessment built on GDOT counts and a Freight Analysis Framework disaggregation, and it records the lack of locally available freight-flow data \cite[\S\S1.2--1.3]{corempo2015}; it dates the routing problem, it does not measure the pre-opening Brampton Road flow. The source--receptor coefficient is no longer only the empirical lookup: \repofile{tools/hh_dispersion.py} (v0.1) implements the RLINE line-source form \cite{snyder2013,heist2013}, a numerical sum of ground-level Gaussian point sources with the near-surface $\sigma_z,\sigma_y$ curves and meander weighting of that model, driven by KSAV through a Golder class-to-$L$ bridge until an AERMET surface file exists; it reproduces Calder's infinite-line limit to within 1\% and holds back the Horst--Venkatram closed form \cite{venkatram2006}, whose error grows for the near-parallel winds common on the I-516 and SR~21 axes. The lineage's validation set is a 1:150 wind tunnel of a six-lane highway and the Idaho Falls SF$_6$ line source on a flat plain, with observations ``within a factor of two of the model estimates'' \cite[p.~89]{schulte2018}; nothing in it is a port arterial under a sea-breeze regime, so the factor of two is the floor of the kernel's uncertainty here and not its ceiling. Receptors are the nine SAGIS neighbourhood polygons rather than three points (\repofile{met/receptor_polygon_geometry_v1.csv}; all nine lie within a 32$^\circ$ arc of the terminal at 3.6--8.3~km), and surface roughness enters by 30$^\circ$ upwind sector from \repofile{met/aersurface_z0_nlcd_v2.csv}, the AERSURFACE Table~6-6 values \cite{aersurface2020}. That roughness enters through $u_\ast=\frac{kM(z_R)}{\ln(z_R)-\ln(z_o)}$, a neutral-profile identity ``expected only for neutral static stability (e.g., overcast and windy) over a uniform surface'' \cite[p.~718]{stull2015}, and $L=-\frac{u_\ast^3}{kF_H}(\frac{|g|}{T_v})^{-1}$ is a cube of it over a heat flux KSAV does not report \cite[p.~719]{stull2015}, so $u_\ast$ is exact on overcast, windy hours and biased in the two regimes the port signal lives in, the stable night (log-linear profile) and the convective midday (radix profile); the worked stable case puts the 50~m wind at $1.9\times$ its neutral extrapolation, which is the size of the class misfit \tabref{tab:refit} records. The counted-road half of $H_{r,t}$ has arrived: the Drakewell extract of 2026-10-09 supplies 22 stations from 2024-01-01 (\tabref{tab:tadawin}), and the layer has been driven once on it---\tabref{tab:bridge} is $\delta_s$ regressed on the kernel dose, \tabref{tab:refit} its coefficient sensitivity---with the result that the counted roads account for $\lesssim0.07\,\mu$g\,m$^{-3}$ of a $\delta_s$ of $0.17$--$0.81$ and the surface-layer inputs $(u_*,L)$, not the coefficients, hold the misfit. What \texttt{traffic\_layer()} in \repofile{hh_model.py} still waits on is the connector-side half, $H_{\mathrm{conn},t}$, which no counter observes (\secref{sec:next}{\S9 Pending Data}: GPA R002587 gate counts, NPMRDS truck speeds); until it arrives the layer is fitted on the counted roads and \stmtref{S4} is open on identification, not on data.\par}
```

scaffold:
```tex
(P1) {\sloppy\lead{Traffic layer: fitted in \secref{sec:exact}{\S7.5 Local computations completed after the checks}.} \eqnref{eq:site} gains $\sum_{r\in\mathcal R}\omega_{s,r}(\met{m_t})\,H_{r,t}$, $\mathcal R=\{$SR~307, SR~21, SR~17 (Jimmy DeLoach), I-516, SR~25 (US~17), I-16, I-95, Brampton Road Connector$\}$ (Fig.~\ref{fig:map}), $H_{r,t}$ truck-hours below free flow on segment $r$ in hour $t$, $\omega_{s,r}$ the sector--speed--stability lookup evaluated at the bearing from $s$ to the segment centroid.
(P2) Fitting it splits $\delta_s$ into a routing-explained part and a residual (\stmtref{S4}).
(P3) The segment set is not of this report's making: in August 2014 the CORE MPO Freight Advisory Committee designated ``SR~307 to I-16,'' ``SR~307 to SR~21 to Jimmy DeLoach Pkwy to I-95'' and ``Brampton Road route to I-516'' as the main Port Authority routes and as bottleneck locations, and the same memorandum's count table puts truck shares at 7.9\% on I-16 at SR~307 (AADTT 4{,}509), 8.2\% on I-516 at SR~21 (2{,}650) and 4.2--6.6\% on I-516 at US~17 and SR~25 \cite[Table~4-15, p.~4-19;
(P4) Table~2-3, p.~2-5]{corempo2015}.
(P5) That memorandum is a system-level needs assessment built on GDOT counts and a Freight Analysis Framework disaggregation, and it records the lack of locally available freight-flow data \cite[\S\S1.2--1.3]{corempo2015}; it dates the routing problem, it does not measure the pre-opening Brampton Road flow.
(P6) The source--receptor coefficient is no longer only the empirical lookup: \repofile{tools/hh_dispersion.py} (v0.1) implements the RLINE line-source form \cite{snyder2013,heist2013}, a numerical sum of ground-level Gaussian point sources with the near-surface $\sigma_z,\sigma_y$ curves and meander weighting of that model, driven by KSAV through a Golder class-to-$L$ bridge until an AERMET surface file exists; it reproduces Calder's infinite-line limit to within 1\% and holds back the Horst--Venkatram closed form \cite{venkatram2006}, whose error grows for the near-parallel winds common on the I-516 and SR~21 axes.
(P7) The lineage's validation set is a 1:150 wind tunnel of a six-lane highway and the Idaho Falls SF$_6$ line source on a flat plain, with observations ``within a factor of two of the model estimates'' \cite[p.~89]{schulte2018}; nothing in it is a port arterial under a sea-breeze regime, $\Rightarrow$ the factor of two is the floor of the kernel's uncertainty here and not its ceiling.
(P8) Receptors are the nine SAGIS neighbourhood polygons rather than three points (\repofile{met/receptor_polygon_geometry_v1.csv}; all nine lie within a 32$^\circ$ arc of the terminal at 3.6--8.3~km), and surface roughness enters by 30$^\circ$ upwind sector from \repofile{met/aersurface_z0_nlcd_v2.csv}, the AERSURFACE Table~6-6 values \cite{aersurface2020}.
(P9) That roughness enters through $u_\ast=\frac{kM(z_R)}{\ln(z_R)-\ln(z_o)}$, a neutral-profile identity ``expected only for neutral static stability (e.g., overcast and windy) over a uniform surface'' \cite[p.~718]{stull2015}, and $L=-\frac{u_\ast^3}{kF_H}(\frac{|g|}{T_v})^{-1}$ is a cube of it over a heat flux KSAV does not report \cite[p.~719]{stull2015}, $\Rightarrow$ $u_\ast$ is exact on overcast, windy hours and biased in the two regimes the port signal lives in, the stable night (log-linear profile) and the convective midday (radix profile); the worked stable case puts the 50~m wind at $1.9\times$ its neutral extrapolation, which is the size of the class misfit \tabref{tab:refit} records.
(P10) The counted-road half of $H_{r,t}$ has arrived: the Drakewell extract of 2026-10-09 supplies 22 stations from 2024-01-01 (\tabref{tab:tadawin}), and the layer has been driven once on it---\tabref{tab:bridge} is $\delta_s$ regressed on the kernel dose, \tabref{tab:refit} its coefficient sensitivity---with the result that the counted roads account for $\lesssim0.07\,\mu$g\,m$^{-3}$ of a $\delta_s$ of $0.17$--$0.81$ and the surface-layer inputs $(u_*,L)$, not the coefficients, hold the misfit.
(P11) What \texttt{traffic\_layer()} in \repofile{hh_model.py} still waits on is the connector-side half, $H_{\mathrm{conn},t}$, which no counter observes (\secref{sec:next}{\S9 Pending Data}: GPA R002587 gate counts, NPMRDS truck speeds); until it arrives the layer is fitted on the counted roads and \stmtref{S4} is open on identification, not on data.\par}
```

## L266 [prose] 431 words -- Proposition (sign coincidence)
banned: none

```tex
\lead{Route adoption, the Parkway, and the measured residual.} The joint-gain argument has a gap that the CEAR director identified from the field: residents' concern is not the connector's existence but the trucks that do not take the parkway and use the residential grid instead. The argument above supplies the mechanism but not the quantity. The mechanism is that a drayage tour is time-window constrained: congestion and unreliable transit between terminal and depot raise the carrier's cost and shrink the feasible set of tours faster than distance does \cite{figliozzi2010}, so a route is adopted when it is the reliable one, and empirical route-choice work on truck drivers finds that time saved, not distance saved, governs the choice \cite{knorring2005}. The Jimmy DeLoach Connector is the local precedent that a grade-separated terminal link draws the heavy traffic onto itself \cite{gpa_road}; the Brampton Road Connector is the eastern counterpart, Gate~3 to I-516, and its joint gain is realised only to the extent that the trucks it was built for leave Louisville Road, the legacy Brampton Road and the Garden City arterials. The first measured value of that residual is now in hand (\tabref{tab:tadasample}, \secref{sec:next}{\S9 Pending Data}): over 1--5 October 2026 the Jimmy DeLoach Parkway bore $4{,}846$ class 8--13 vehicles a day while Louisville Road bore 203 and the Brampton Road station east of Main Street 171, so roughly one heavy vehicle in thirteen counted on the terminal-side core stations is still on a residential-adjacent street, nearly all of it on weekdays between 06:00 and 18:00. Whether that residual is smaller than it was before 15~July is now measurable: the Drakewell extract of 2026-10-09 (\tabref{tab:tadawin}, \secref{sec:next}{\S9 Pending Data}) puts Louisville Road at 350, 274 and 308 class 8--13 per weekday in ctrl25, pre26 and post26, and the Brampton Road station east of Main Street at 216, 253 and 257, with no step in either weekly series at the opening; the residual is 12\% below the same weeks of 2025 and 12\% above the eleven weeks before opening, while the Parkway and Grange Road rose 5\%, so the two comparisons disagree in sign and the counts alone do not attribute the change to the connector. \stmtref{S4} therefore stays open on evidence rather than on absence of evidence, and the residual is the quantity the three parties can look at together. That is also the institutional form the alliance in \tabref{tab:measures} would take: the case evidence on community benefits agreements finds that the role of local government in negotiation and implementation is the factor that most decides whether they deliver \cite{wolfpowers2010}, and the legal review finds that agreements written in aspirational terms are the ones that cannot be enforced \cite{been2010}; a truck residual on Louisville Road and the legacy Brampton Road, counted hourly at 510649 and 510107 and published, is a term that can be.
```

scaffold:
```tex
(P1) \lead{Route adoption, the Parkway, and the measured residual.} The joint-gain argument has a gap that the CEAR director identified from the field: residents' concern is not the connector's existence $\wedge$ (contrast) the trucks that do not take the parkway and use the residential grid instead.
(P2) The argument above supplies the mechanism $\wedge$ (contrast) not the quantity.
(P3) The mechanism is that a drayage tour is time-window constrained: congestion and unreliable transit between terminal and depot raise the carrier's cost and shrink the feasible set of tours faster than distance does \cite{figliozzi2010}, $\Rightarrow$ a route is adopted when it is the reliable one, and empirical route-choice work on truck drivers finds that time saved, not distance saved, governs the choice \cite{knorring2005}.
(P4) The Jimmy DeLoach Connector is the local precedent that a grade-separated terminal link draws the heavy traffic onto itself \cite{gpa_road}; the Brampton Road Connector is the eastern counterpart, Gate~3 to I-516, and its joint gain is realised only to the extent that the trucks it was built for leave Louisville Road, the legacy Brampton Road and the Garden City arterials.
(P5) The first measured value of that residual is now in hand (\tabref{tab:tadasample}, \secref{sec:next}{\S9 Pending Data}): over 1--5 October 2026 the Jimmy DeLoach Parkway bore $4{,}846$ class 8--13 vehicles a day $\wedge$ (contrast) Louisville Road bore 203 and the Brampton Road station east of Main Street 171, $\Rightarrow$ roughly one heavy vehicle in thirteen counted on the terminal-side core stations is still on a residential-adjacent street, nearly all of it on weekdays between 06:00 and 18:00.
(P6) Whether that residual is smaller than it was before 15~July is now measurable: the Drakewell extract of 2026-10-09 (\tabref{tab:tadawin}, \secref{sec:next}{\S9 Pending Data}) puts Louisville Road at 350, 274 and 308 class 8--13 per weekday in ctrl25, pre26 and post26, and the Brampton Road station east of Main Street at 216, 253 and 257, with no step in either weekly series at the opening; the residual is 12\% below the same weeks of 2025 and 12\% above the eleven weeks before opening, $\wedge$ (contrast) the Parkway and Grange Road rose 5\%, $\Rightarrow$ the two comparisons disagree in sign and the counts alone do not attribute the change to the connector.
(P7) \stmtref{S4} $\Rightarrow$ stays open on evidence rather than on absence of evidence, and the residual is the quantity the three parties can look at together.
(P8) That is also the institutional form the alliance in \tabref{tab:measures} would take: the case evidence on community benefits agreements finds that the role of local government in negotiation $\wedge$ implementation is the factor that most decides whether they deliver \cite{wolfpowers2010}, and the legal review finds that agreements written in aspirational terms are the ones that cannot be enforced \cite{been2010}; a truck residual on Louisville Road and the legacy Brampton Road, counted hourly at 510649 and 510107 and published, is a term that can be.
```

## L1777 [dlw] 374 words -- Network MDM: identification by power, and the Queen--Albers test at $\tau$
banned: carrying;registered

```tex
\dlw{\textsc{Network shift}, eleven stations, three baselines. For each Drakewell station $s$ with $\ge4$ weekday-weeks in both windows and a heavy share of at least $0.02$ (the classification guard sets twelve stations aside, the camera site 510138 among them, and four more are too thin to model), $y_{sb}=\log\bar H_{s,\mathrm{post26}}-\log\bar H_{s,b}$ on weekly heavy (FHWA 8--13) volume. The sampling variance of each window mean comes from the stationary bootstrap \cite{politisromano1994}, geometric blocks of mean three weeks wrapped circularly, because 19 of 61 station-windows have lag-2 autocorrelation above $0.2$, a dependence that an AR(1) inflation would not see; the plug-in rule of Politis and White in its corrected form \cite{pattonpolitiswhite2009}, evaluated on the pooled weekly $\rho_1=0.14$ and on $\rho_2=0.2$ at $n=12$ weeks, puts the variance-optimal mean block at $1.0$--$1.7$ weeks, so three weeks errs toward the lag-2 dependence and the shorter block is the pre-registered sensitivity (\repofile{literature/METHOD_NOTES_v1_add_CY.md}). $\theta_s\sim N(\mu_b,\tau_b^2)$, flat $\mu_b$, half-Cauchy$(0.25)$ on $\tau_b$, with the $\tau$ step carrying the log-grid Jacobian whose omission simulation-based calibration exposed (\secref{sec:modelchecks}{\S7.6 Remedies as checks, and checks on the fitted laws}; \cite{talts2018}). Against pre26: $\mu=+0.022$ $[-0.015,\,0.057]$ and $\tau=0.040$ $[0.013,\,0.088]$; one station's interval excludes zero, 290189 on the far interstate at 33~km ($+0.047$ $[0.019,\,0.074]$), three more on or beside the connector side have $\Pr(\theta_s>0)>0.95$ with intervals that touch zero (510700, 510129 and Louisville 510649), and none moves down $\Rightarrow$ in its first twelve weeks the connector did not shift weekday heavy volume across the network relative to the eleven weeks before it, and the between-station spread it leaves is about four per cent, small and not zero. Against ctrl25: $\mu=+0.002$ $[-0.094,\,0.097]$, $\tau=0.145$ $[0.088,\,0.249]$; up: Brampton 510107 $+0.16$ $[0.10,\,0.22]$, Grange 511113 $+0.17$ $[0.10,\,0.24]$, I-516 at W~Bay 510129 $+0.09$ $[0.04,\,0.15]$ (7 post weeks); down: Louisville $-0.12$ $[-0.19,\,-0.05]$, SR~404 Spur 519216 $-0.29$ $[-0.41,\,-0.16]$. Against summer24: $\tau=0.154$ $[0.095,\,0.270]$; Louisville $+0.22$ $[0.11,\,0.33]$, Grange $+0.19$, 510129 $+0.22$; SR~404 Spur $-0.21$. Finding: the between-year dispersion at $\tau$ is three to four times the between-street dispersion; Louisville's sign reverses between the two prior summers, so its ctrl25 contrast belongs to the year, as \tabref{tab:tadawin} already shows; the one relation that holds against both prior summers is the approach pair up and the SR~404 Spur down, and pre26 places both before 15~July. Set aside: 510138 (I-516 at SR~204, camera site, heavy share $0.8\%$) until its classifier record is checked; direction channels are summed; 510129 stands on seven post weeks; Fig.~\ref{fig:networkprofile} draws the diurnal profiles and their JS distances.}{\repofile{hh_drakewell_compact.py} v0.1; \repofile{hh_network_shift.py} v0.1.6; \repofile{network_shift_stdout_v6.txt}; \repofile{met/hh_network_shift_v1.csv}; \repofile{met/hh_network_shift_pooled_v1.csv}; \repofile{met/hh_network_shift_pooled_jacobian_check_v1.csv}; \repofile{met/drakewell_station_geometry_v1.csv}}
```

scaffold:
```tex
(P1) \dlw{\textsc{Network shift}, eleven stations, three baselines.
(P2) For each Drakewell station $s$ with $\ge4$ weekday-weeks in both windows and a heavy share of at least $0.02$ (the classification guard sets twelve stations aside, the camera site 510138 among them, and four more are too thin to model), $y_{sb}=\log\bar H_{s,\mathrm{post26}}-\log\bar H_{s,b}$ on weekly heavy (FHWA 8--13) volume.
(P3) The sampling variance of each window mean comes from the stationary bootstrap \cite{politisromano1994}, geometric blocks of mean three weeks wrapped circularly, $\Leftarrow$ 19 of 61 station-windows have lag-2 autocorrelation above $0.2$, a dependence that an AR(1) inflation would not see; the plug-in rule of Politis and White in its corrected form \cite{pattonpolitiswhite2009}, evaluated on the pooled weekly $\rho_1=0.14$ and on $\rho_2=0.2$ at $n=12$ weeks, puts the variance-optimal mean block at $1.0$--$1.7$ weeks, $\Rightarrow$ three weeks errs toward the lag-2 dependence and the shorter block is the pre-registered sensitivity (\repofile{literature/METHOD_NOTES_v1_add_CY.md}).
(P4) $\theta_s\sim N(\mu_b,\tau_b^2)$, flat $\mu_b$, half-Cauchy$(0.25)$ on $\tau_b$, with the $\tau$ step carrying the log-grid Jacobian whose omission simulation-based calibration exposed (\secref{sec:modelchecks}{\S7.6 Remedies as checks, and checks on the fitted laws};
(P5) \cite{talts2018}).
(P6) Against pre26: $\mu=+0.022$ $[-0.015,\,0.057]$ and $\tau=0.040$ $[0.013,\,0.088]$; one station's interval excludes zero, 290189 on the far interstate at 33~km ($+0.047$ $[0.019,\,0.074]$), three more on or beside the connector side have $\Pr(\theta_s>0)>0.95$ with intervals that touch zero (510700, 510129 and Louisville 510649) $\wedge$ none moves down $\Rightarrow$ in its first twelve weeks the connector did not shift weekday heavy volume across the network relative to the eleven weeks before it, and the between-station spread it leaves is about four per cent, small and not zero.
(P7) Against ctrl25: $\mu=+0.002$ $[-0.094,\,0.097]$, $\tau=0.145$ $[0.088,\,0.249]$; up: Brampton 510107 $+0.16$ $[0.10,\,0.22]$, Grange 511113 $+0.17$ $[0.10,\,0.24]$, I-516 at W~Bay 510129 $+0.09$ $[0.04,\,0.15]$ (7 post weeks); down: Louisville $-0.12$ $[-0.19,\,-0.05]$, SR~404 Spur 519216 $-0.29$ $[-0.41,\,-0.16]$.
(P8) Against summer24: $\tau=0.154$ $[0.095,\,0.270]$;
(P9) Louisville $+0.22$ $[0.11,\,0.33]$, Grange $+0.19$, 510129 $+0.22$;
(P10) SR~404 Spur $-0.21$.
(P11) Finding: the between-year dispersion at $\tau$ is three to four times the between-street dispersion;
(P12) Louisville's sign reverses between the two prior summers, $\Rightarrow$ its ctrl25 contrast belongs to the year, as \tabref{tab:tadawin} already shows; the one relation that holds against both prior summers is the approach pair up and the SR~404 Spur down, and pre26 places both before 15~July.
(P13) Set aside: 510138 (I-516 at SR~204, camera site, heavy share $0.8\%$) until its classifier record is checked; direction channels are summed; 510129 stands on seven post weeks;
(P14) Fig.~\ref{fig:networkprofile} draws the diurnal profiles and their JS distances.}{\repofile{hh_drakewell_compact.py} v0.1;
(P15) \repofile{hh_network_shift.py} v0.1.6;
(P16) \repofile{network_shift_stdout_v6.txt};
(P17) \repofile{met/hh_network_shift_v1.csv};
(P18) \repofile{met/hh_network_shift_pooled_v1.csv};
(P19) \repofile{met/hh_network_shift_pooled_jacobian_check_v1.csv};
(P20) \repofile{met/drakewell_station_geometry_v1.csv}}
```

## L998 [prose] 364 words -- Counted-road traffic cannot account for $\delta_s$
banned: none

```tex
\lead{Finding.} The kernel returned a positive slope on 7,500--8,600 hours at og and wv, which \tabref{tab:coincidetest} shows to be a shared clock and not a plume, found its own error there---the per-window collapse of $e$ that was v0.1, inflating convective hours sevenfold---and still leaves a receptor slope on the traffic index of one order of magnitude in every stability regime while its own $\phi$ runs a thousandfold across them; run through the same equations, the current regulatory coefficients halve the kernel's stability range and leave the data's forty times wider. The implied factor is therefore a scale-dependent summary and not a property of the trucks: the coefficients stand exonerated, the surface-layer inputs indicted, and Bound~II, which replaces the literature range with the data's own stability-specific response, arrives at the same place, $|\Delta_s|\le0.07~\mu$g\,m$^{-3}$ against fitted $\delta_s$ of $0.17$ to $0.81$. Three facts rule out volume as the mover. Louisville Road, the residents' own street, bears one twentieth of I-516's heavy count and so 2--9\% of the modelled dose at every receptor; the drop is as large in strong wind as in light and no larger in stable hours than in convective ones, which is not how a line source two hundred metres away disappears; and terminal and I-516 lie on one bearing from every receptor, so wind direction cannot do the separating. Whatever moved receptor PM$_{2.5}$ after 15~July was therefore not the change in heavy-vehicle \emph{volume} on the two roads beside the receptors; a change in \emph{which} trucks use them is invisible to a count beyond axle class, the connector-side dose that only the gate counts supply remains the one term that could account for $\delta_s$, and \stmtref{S4} keeps its status. The design has a published twin---log lead in moss on log distance from a haul road, a side-of-road term, a before-and-after year---and the twin declines to attribute a fall at $P=0.118$ to a change in the trucks \cite[p.~269]{zimmerman2024}; its intervention, hydraulic covers for tarps after the 2001 analysis, is itself a change in how the trucks run, tested as a year effect with the road-distance slope held \cite[pp.~25--26, 118]{zimmerman2024}, so the refusal here, while the route share is unidentified, is the same rule at the same place in the model, with the connector standing where the covers stood. The post26 index rests on 854 hours because 510129 was dark from 2~August to 3~September; hh has no pre26 hours.
```

scaffold:
```tex
(P1) \lead{Finding.} The kernel returned a positive slope on 7,500--8,600 hours at og and wv, which \tabref{tab:coincidetest} shows to be a shared clock and not a plume, found its own error there---the per-window collapse of $e$ that was v0.1, inflating convective hours sevenfold---and still leaves a receptor slope on the traffic index of one order of magnitude in every stability regime $\wedge$ (contrast) its own $\phi$ runs a thousandfold across them; run through the same equations, the current regulatory coefficients halve the kernel's stability range and leave the data's forty times wider.
(P2) The implied factor is $\Rightarrow$ a scale-dependent summary and not a property of the trucks: the coefficients stand exonerated, the surface-layer inputs indicted, and Bound~II, which replaces the literature range with the data's own stability-specific response, arrives at the same place, $|\Delta_s|\le0.07~\mu$g\,m$^{-3}$ against fitted $\delta_s$ of $0.17$ to $0.81$.
(P3) Three facts rule out volume as the mover.
(P4) Louisville Road, the residents' own street, bears one twentieth of I-516's heavy count and $\Rightarrow$ 2--9\% of the modelled dose at every receptor; the drop is as large in strong wind as in light and no larger in stable hours than in convective ones, which is not how a line source two hundred metres away disappears; and terminal and I-516 lie on one bearing from every receptor, $\Rightarrow$ wind direction cannot do the separating.
(P5) Whatever moved receptor PM$_{2.5}$ after 15~July was $\Rightarrow$ not the change in heavy-vehicle \emph{volume} on the two roads beside the receptors; a change in \emph{which} trucks use them is invisible to a count beyond axle class, the connector-side dose that only the gate counts supply remains the one term that could account for $\delta_s$, and \stmtref{S4} keeps its status.
(P6) The design has a published twin---log lead in moss on log distance from a haul road, a side-of-road term, a before-and-after year---and the twin declines to attribute a fall at $P=0.118$ to a change in the trucks \cite[p.~269]{zimmerman2024}; its intervention, hydraulic covers for tarps after the 2001 analysis, is itself a change in how the trucks run, tested as a year effect with the road-distance slope held \cite[pp.~25--26, 118]{zimmerman2024}, $\Rightarrow$ the refusal here, $\wedge$ (contrast) the route share is unidentified, is the same rule at the same place in the model, with the connector standing where the covers stood.
(P7) The post26 index rests on 854 hours $\Leftarrow$ 510129 was dark from 2~August to 3~September; hh has no pre26 hours.
```

## L1781 [prose] 342 words -- Network MDM: identification by power, and the Queen--Albers test at $\tau$
banned: none

```tex
\lead{Finding.} The counters form a graph whose identification turns on a single edge, Brampton$\to$I-516, and along it the counts are powerless: Brampton Road bears a day's heavy traffic that fits inside one day's forecast error at the merge, so no coefficient on that edge is learnable from counts alone, and the Queen--Albers test leaves the causal ordering of the edge as undecidable after 15~July as before it. The one coupling that moved, Brampton to Louisville, moved in the direction opposite to a drain and, with its two orderings scored against each other day by day, moved without declaring which street drives which. Fig.~\ref{fig:powermap} maps that absence of power: $\rho_s\ge2$ holds on $L\cup F$ and fails on $A$, so the counters able to detect a day of Brampton's trucks are the legacy streets and the far field, where a diverted truck does not run, while on the approach, where it would, the window mean shifts by two of its sds only if the diverted fraction exceeds $\phi^{\min}_A\in[0.29,0.62]$ and persists for the whole summer. The kernel's misfit, meanwhile, is invariant to the regulatory coefficient refit (\tabref{tab:refit}), which is the Kennedy--O'Hagan situation---a model-inadequacy term $\delta(u_*,L)$ to be estimated, not averaged over \cite{kennedyohagan2001}---and that estimation waits on the AERMET-grade inputs of \tabref{tab:pending}. The twin's residual dependence after the distance term is anisotropic along the road axis \cite[p.~118]{zimmerman2024}, and the kernel omits the sink: the dry-deposition velocity that would remove PM$_{2.5}$ at the receptor fence is smallest for $0.1$--$1\,\mu$m particles and under stable stratification \cite[pp.~926--929]{seinfeld2016}, so the stability-class increment would be a joint signature of trapping and of a switched-off sink were the sink of any size at this range; it is not: in the two-layer form of \cite[pp.~369--375]{slinn1983} the turbulent transfer velocity through the constant-flux layer is $C_D u_h$, about 0.65~cm\,s$^{-1}$ at 5~m\,s$^{-1}$, gravitational settling reaches 1~cm\,s$^{-1}$ only above $10\,\mu$m, and Brownian transfer through the deposition layer falls with the Schmidt number to well under 0.1~cm\,s$^{-1}$ for the 0.1--1~$\mu$m particles that hold PM$_{2.5}$ mass, so that over the 40--100~s a parcel needs to cross 200--500~m at 5~m\,s$^{-1}$ a plume 10~m deep loses under one per cent of its mass to the ground, and the E--G cells of \tabref{tab:pgclass} are trapping, not an absent sink.
```

scaffold:
```tex
(P1) \lead{Finding.} The counters form a graph whose identification turns on a single edge, Brampton$\to$I-516, and along it the counts are powerless: Brampton Road bears a day's heavy traffic that fits inside one day's forecast error at the merge, $\Rightarrow$ no coefficient on that edge is learnable from counts alone, and the Queen--Albers test leaves the causal ordering of the edge as undecidable after 15~July as before it.
(P2) The one coupling that moved, Brampton to Louisville, moved in the direction opposite to a drain and, with its two orderings scored against each other day by day, moved without declaring which street drives which.
(P3) Fig.~\ref{fig:powermap} maps that absence of power: $\rho_s\ge2$ holds on $L\cup F$ and fails on $A$, $\Rightarrow$ the counters able to detect a day of Brampton's trucks are the legacy streets and the far field, where a diverted truck does not run, $\wedge$ (contrast) on the approach, where it would, the window mean shifts by two of its sds only if the diverted fraction exceeds $\phi^{\min}_A\in[0.29,0.62]$ and persists for the whole summer.
(P4) The kernel's misfit, meanwhile, is invariant to the regulatory coefficient refit (\tabref{tab:refit}), which is the Kennedy--O'Hagan situation---a model-inadequacy term $\delta(u_*,L)$ to be estimated, not averaged over \cite{kennedyohagan2001}---and that estimation waits on the AERMET-grade inputs of \tabref{tab:pending}.
(P5) The twin's residual dependence after the distance term is anisotropic along the road axis \cite[p.~118]{zimmerman2024}, and the kernel omits the sink: the dry-deposition velocity that would remove PM$_{2.5}$ at the receptor fence is smallest for $0.1$--$1\,\mu$m particles and under stable stratification \cite[pp.~926--929]{seinfeld2016}, $\Rightarrow$ the stability-class increment would be a joint signature of trapping and of a switched-off sink were the sink of any size at this range; it is not: in the two-layer form of \cite[pp.~369--375]{slinn1983} the turbulent transfer velocity through the constant-flux layer is $C_D u_h$, about 0.65~cm\,s$^{-1}$ at 5~m\,s$^{-1}$, gravitational settling reaches 1~cm\,s$^{-1}$ only above $10\,\mu$m, and Brownian transfer through the deposition layer falls with the Schmidt number to well under 0.1~cm\,s$^{-1}$ for the 0.1--1~$\mu$m particles that hold PM$_{2.5}$ mass, $\Rightarrow$ over the 40--100~s a parcel needs to cross 200--500~m at 5~m\,s$^{-1}$ a plume 10~m deep loses under one per cent of its mass to the ground, and the E--G cells of \tabref{tab:pgclass} are trapping, not an absent sink.
```

## L1792 [caption] 277 words -- Network MDM: identification by power, and the Queen--Albers test at $\tau$
banned: none

```tex
\caption{Weekday diurnal profiles at sixteen Drakewell stations (all-vehicle hourly shares; \repofile{hh_network_profile_fig.py} v0.4 on \repofile{met/drakewell_profile_v1.csv}). (a) Jensen--Shannon distance between the post- and pre-opening profiles, $\mathrm{JS}_\tau$, against the distance between the 2025 control and summer 2024, $\mathrm{JS}(\mathrm{yr})$; hue by station class; the shaded side is $\mathrm{JS}_\tau<\mathrm{JS}(\mathrm{yr})$, where the opening moved a station's rhythm by less than one ordinary year does (sage wash at $0.35$, every marker hue $\ge3{:}1$ against it; \repofile{met/fig_network_profile_contrast_v1.csv}). (b) Post-opening profiles grouped by peak hour---06--07 (Brampton Road, Jimmy DeLoach Parkway, the I-16 ramp to SR~204), 12 (Grange Road), 15--18 (every interstate, far-field and arterial station, and Louisville Road)---group mean over faint station curves; the peak hour is identical before and after the opening at all sixteen. (c) Night share (20--05) post- against pre-opening on the identity line. \judgement{$H_0$: no station's profile moved at $\tau$ by more than it moves between years. Statistic: $\sqrt{\mathrm{JSD}}$ in bits. Observed: fifteen of sixteen stations lie on the shaded side ($\mathrm{JS}_\tau$ $0.010$--$0.030$); the exception is 519828, Savannah Harbor Parkway to US~17 ($0.055$ across $\tau$ against $0.068$ between years), whose 17:00 share rose from $0.091$ to $0.107$ and whose night share fell from $0.113$ to $0.090$---the one evening peak that sharpened after the opening, still inside its own year-to-year range. Night shares move by less than $0.012$ elsewhere; Brampton's $0.166\to0.150$ against the 2025 control is $0.151\to0.150$ against the spring. Conclusion: $H_0$ is retained at fifteen stations and not rejected at the sixteenth; the daily rhythm is a property of the road, not of the opening---Grange Road's midday peak is the terminal's gate day and Brampton's 06:00 spike ($11\%$ of the day in one hour) predates $\tau$ by two summers. All-vehicle shares; the heavy-class profile is not drawn (hourly class counts are allocated, not observed).} \repofile{met/hh_network_profile_decomp_v1.csv}. \tabback{sec:s82}{8.2\ Network flow and freight dose}}\label{fig:networkprofile}
```

scaffold:
```tex
(P1) \caption{Weekday diurnal profiles at sixteen Drakewell stations (all-vehicle hourly shares;
(P2) \repofile{hh_network_profile_fig.py} v0.4 on \repofile{met/drakewell_profile_v1.csv}).
(P3) (a) Jensen--Shannon distance between the post- and pre-opening profiles, $\mathrm{JS}_\tau$, against the distance between the 2025 control and summer 2024, $\mathrm{JS}(\mathrm{yr})$; hue by station class; the shaded side is $\mathrm{JS}_\tau<\mathrm{JS}(\mathrm{yr})$, where the opening moved a station's rhythm by less than one ordinary year does (sage wash at $0.35$, every marker hue $\ge3{:}1$ against it;
(P4) \repofile{met/fig_network_profile_contrast_v1.csv}).
(P5) (b) Post-opening profiles grouped by peak hour---06--07 (Brampton Road, Jimmy DeLoach Parkway, the I-16 ramp to SR~204), 12 (Grange Road), 15--18 (every interstate, far-field and arterial station, and Louisville Road)---group mean over faint station curves; the peak hour is identical before and after the opening at all sixteen.
(P6) (c) Night share (20--05) post- against pre-opening on the identity line.
(P7) \judgement{$H_0$: no station's profile moved at $\tau$ by more than it moves between years.
(P8) Statistic: $\sqrt{\mathrm{JSD}}$ in bits.
(P9) Observed: fifteen of sixteen stations lie on the shaded side ($\mathrm{JS}_\tau$ $0.010$--$0.030$); the exception is 519828, Savannah Harbor Parkway to US~17 ($0.055$ across $\tau$ against $0.068$ between years), whose 17:00 share rose from $0.091$ to $0.107$ and whose night share fell from $0.113$ to $0.090$---the one evening peak that sharpened after the opening, still inside its own year-to-year range.
(P10) Night shares move by less than $0.012$ elsewhere;
(P11) Brampton's $0.166\to0.150$ against the 2025 control is $0.151\to0.150$ against the spring.
(P12) Conclusion: $H_0$ is retained at fifteen stations and not rejected at the sixteenth; the daily rhythm is a property of the road, not of the opening---Grange Road's midday peak is the terminal's gate day and Brampton's 06:00 spike ($11\%$ of the day in one hour) predates $\tau$ by two summers.
(P13) All-vehicle shares; the heavy-class profile is not drawn (hourly class counts are allocated, not observed).} \repofile{met/hh_network_profile_decomp_v1.csv}.
(P14) \tabback{sec:s82}{8.2\ Network flow $\wedge$ freight dose}}\label{fig:networkprofile}
```

## L1033 [caption] 238 words -- The neutral slice: dose, indicator or neither
banned: none

```tex
\caption{Dose or indicator on the neutral slice. (a) Decile means of receptor excess against $\log_{10}X$ for og (navy), wv (rust) and hh (grey); the open marker is the lowest decile, $X\le q_{10}$, the hours in which the kernel places almost no counted-road dose because the wind is off the two roads; the dashed line is the fit within the exposed deciles. (b) The two statistics that decide, with 95\% day-block intervals: $\Delta$, exposed minus unexposed, and $\beta$, the slope within exposed hours per decade of $X$. Rule, fixed before the run: $\mathrm{indicator}\Leftrightarrow 0\notin\mathrm{CI}(\Delta)\wedge 0\in\mathrm{CI}(\beta)$; $\mathrm{dose}\Leftrightarrow 0\notin\mathrm{CI}(\beta)$. og: $\Delta=0.59\,(0.16,\,1.09)$, $\beta=0.02\,(-0.30,\,0.32)$, indicator; wv: $\beta=0.51\,(0.20,\,0.81)$, dose-shaped; hh: neither on 984 hours (\repofile{hh_bridge_neutral_sector.py}; \repofile{hh_fig_neutral_slice.py}). \judgement{Object---the receptor response to the counted-road dose where every surface-layer input is fixed by observation. Diagnostic---the between-group difference beside the within-group slope. Status---og's response is a bearing, not a volume (\stmtref{S7}, \stmtref{S13} in the kernel's variables); wv's has the shape of a dose, but neither the cone test of \tabref{tab:coincidetest} nor the route-line transport test finds an upwind or arrival excess at wv, so the shape is not a road dose; \stmtref{S4} unchanged.} \takeaway{SEASONAL AUDIT (v0.4): bold whiskers are the month-standardised contrasts with 3-day calendar-block intervals; the thin whiskers above them are the raw-contrast intervals of v0.3, and the faded curve in (a) is the raw decile curve of v0.2. Standardisation removes og's step ($0.59\to0.14$, interval now covering zero) and leaves wv's slope where it was ($0.51$); the labels are final under the rule fixed in advance: og neither, wv dose-shaped, hh neither.} \tabback{sec:exact}{7.5\ The neutral slice: dose, indicator or neither}}
```

scaffold:
```tex
(P1) \caption{Dose or indicator on the neutral slice.
(P2) (a) Decile means of receptor excess against $\log_{10}X$ for og (navy), wv (rust) and hh (grey); the open marker is the lowest decile, $X\le q_{10}$, the hours in which the kernel places almost no counted-road dose $\Leftarrow$ the wind is off the two roads; the dashed line is the fit within the exposed deciles.
(P3) (b) The two statistics that decide, with 95\% day-block intervals: $\Delta$, exposed minus unexposed, and $\beta$, the slope within exposed hours per decade of $X$.
(P4) Rule, fixed before the run: $\mathrm{indicator}\Leftrightarrow 0\notin\mathrm{CI}(\Delta)\wedge 0\in\mathrm{CI}(\beta)$;
(P5) $\mathrm{dose}\Leftrightarrow 0\notin\mathrm{CI}(\beta)$. og: $\Delta=0.59\,(0.16,\,1.09)$, $\beta=0.02\,(-0.30,\,0.32)$, indicator; wv: $\beta=0.51\,(0.20,\,0.81)$, dose-shaped; hh: neither on 984 hours (\repofile{hh_bridge_neutral_sector.py};
(P6) \repofile{hh_fig_neutral_slice.py}).
(P7) \judgement{Object---the receptor response to the counted-road dose where every surface-layer input is fixed by observation.
(P8) Diagnostic---the between-group difference beside the within-group slope.
(P9) Status---og's response is a bearing, not a volume (\stmtref{S7}, \stmtref{S13} in the kernel's variables); wv's has the shape of a dose, $\wedge$ (contrast) neither the cone test of \tabref{tab:coincidetest} nor the route-line transport test finds an upwind or arrival excess at wv, $\Rightarrow$ the shape is not a road dose;
(P10) \stmtref{S4} unchanged.} \takeaway{SEASONAL AUDIT (v0.4): bold whiskers are the month-standardised contrasts with 3-day calendar-block intervals; the thin whiskers above them are the raw-contrast intervals of v0.3, and the faded curve in (a) is the raw decile curve of v0.2.
(P11) Standardisation removes og's step ($0.59\to0.14$, interval now covering zero) and leaves wv's slope where it was ($0.51$); the labels are final under the rule fixed in advance: og neither, wv dose-shaped, hh neither.} \tabback{sec:exact}{7.5\ The neutral slice: dose, indicator or neither}}
```

## L792 [prose] 225 words -- \chkref{C12
banned: none

```tex
\lead{Exact-input Student-$t$ refit.} The \chkref{C2} refit of \tabref{tab:tdlm} ran on a daily series built outside \repofile{hh_sensitivity.py}. \repofile{hh_dlm_t_exact.py} imports that script, reconstructs $(\hat\delta_d,v_d)$ of \eqnref{eq:dlm} from its own Frisch--Waugh--Lovell routine, and fits the Gaussian and Student-$t_\nu$ local-level models on those inputs; the Gaussian rows reproduce \tabref{tab:dlm} to two decimals (og/none $0.59,-0.17,-1.42,-0.45$), which is the identity check. Under $t_\nu$, $\nu\in\{3,4,6\}$, $q^{\frac{1}{2}}$ sits at the grid floor in every og and wv cell and the smoothed path is flat on the grid (\tabref{tab:tdlmexact}): og $(-0.45,\,-0.51,\,-0.43)$ at $\nu=3$ and $(-0.55,\,-0.53,\,-0.43)$ at $\nu=6$; wv $(-0.27,\,-0.20,\,-0.05)$ to $(-0.30,\,-0.19,\,-0.02)$. The EM pseudo-log-likelihood gain over the Gaussian fit is $2.6$--$18.7$ in every cell; under the marginal likelihood (\modref{M4}) the Gaussian law is preferred at og and the $t$ law only at wv/none and hh/loo. Under loo the Gaussian path was already constant at $-0.42$, and the $t$-level is $-0.43$; the two likelihoods disagree only where the Gaussian fit moved, which is where $1.7$--$8.9\%$ of post days receive $t$-weights below $0.5$. At hh the $t$-fit is not constant ($q^{\frac{1}{2}}=0.10$--$0.25$) and every weekly value lies within one se of zero; hh has no week-1 state. In the adaptive-regression literature this model is the $m=0$ case of $z_k=\beta_{0,k}+\sum_{j}\beta_{j,k}x_{j,k}+n_k$ with $\beta_{k+1}=\beta_k+F_k$, ``also known as dynamic linear model'' \cite[pp.~263--264]{lihoimokyuen2023}, so a $q^{\frac{1}{2}}$ at the grid floor is the perturbation covariance $Q$ estimated at zero---the statement, in that literature's own terms, that the coefficient did not drift across $\tau$---and its prescription for a doubtful $Q$, Bayesian selection of $Q$ and $\sigma^2$, is \modref{M4} restated. Formally,
```

scaffold:
```tex
(P1) \lead{Exact-input Student-$t$ refit.} The \chkref{C2} refit of \tabref{tab:tdlm} ran on a daily series built outside \repofile{hh_sensitivity.py}.
(P2) \repofile{hh_dlm_t_exact.py} imports that script, reconstructs $(\hat\delta_d,v_d)$ of \eqnref{eq:dlm} from its own Frisch--Waugh--Lovell routine, and fits the Gaussian and Student-$t_\nu$ local-level models on those inputs; the Gaussian rows reproduce \tabref{tab:dlm} to two decimals (og/none $0.59,-0.17,-1.42,-0.45$), which is the identity check.
(P3) Under $t_\nu$, $\nu\in\{3,4,6\}$, $q^{\frac{1}{2}}$ sits at the grid floor in every og and wv cell and the smoothed path is flat on the grid (\tabref{tab:tdlmexact}): og $(-0.45,\,-0.51,\,-0.43)$ at $\nu=3$ and $(-0.55,\,-0.53,\,-0.43)$ at $\nu=6$; wv $(-0.27,\,-0.20,\,-0.05)$ to $(-0.30,\,-0.19,\,-0.02)$.
(P4) The EM pseudo-log-likelihood gain over the Gaussian fit is $2.6$--$18.7$ in every cell; under the marginal likelihood (\modref{M4}) the Gaussian law is preferred at og and the $t$ law only at wv/none and hh/loo.
(P5) Under loo the Gaussian path was already constant at $-0.42$, and the $t$-level is $-0.43$; the two likelihoods disagree only where the Gaussian fit moved, which is where $1.7$--$8.9\%$ of post days receive $t$-weights below $0.5$.
(P6) At hh the $t$-fit is not constant ($q^{\frac{1}{2}}=0.10$--$0.25$) and every weekly value lies within one se of zero; hh has no week-1 state.
(P7) In the adaptive-regression literature this model is the $m=0$ case of $z_k=\beta_{0,k}+\sum_{j}\beta_{j,k}x_{j,k}+n_k$ with $\beta_{k+1}=\beta_k+F_k$, ``also known as dynamic linear model'' \cite[pp.~263--264]{lihoimokyuen2023}, $\Rightarrow$ a $q^{\frac{1}{2}}$ at the grid floor is the perturbation covariance $Q$ estimated at zero---the statement, in that literature's own terms, that the coefficient did not drift across $\tau$---and its prescription for a doubtful $Q$, Bayesian selection of $Q$ and $\sigma^2$, is \modref{M4} restated.
(P8) Formally,
```

## L1789 [caption] 223 words -- Network MDM: identification by power, and the Queen--Albers test at $\tau$
banned: none

```tex
\caption{Weekday share of daily volume by clock bin on Brampton Road (510107) and Louisville Road (510649), both directions, in four 79-day windows: summer 2024, the 2025 control, pre-opening 2026 and post-opening 2026, on jointly complete days (51, 57, 56 and 57 of 57), with one-week calendar-block intervals, pointwise. \judgement{$H_0$: the night share (20--05) is unchanged after 15 July 2026 against each of the three pre-windows. Statistic: post-opening minus baseline share, percentage points. Night: against the 2025 control, Brampton E $-1.86$ $[-2.66,-1.05]$, Louisville W $-0.73$ $[-1.72,-0.00]$; against summer 2024, Louisville E $-0.58$ $[-1.18,-0.08]$; the nine remaining night contrasts cross zero, all four against pre-2026 among them. Dusk (17--20): Brampton E $+3.09$, $+1.75$ and $+1.27$ against the control, summer 2024 and pre-2026, each excluding zero; Brampton W $+2.38$ and $+1.31$ against the first two. Second-half minus first-half rows are within their intervals in every post-opening bin; the pre-2026 window drifts on Louisville E (night $-1.08$, dusk $-2.47$, day $+1.79$). Conclusion: $H_0$ is retained on every channel against two of the three baselines and rejected on Brampton E against the 2025 control alone, which is the one window whose night share sits above the other three; the shift the counts record after the opening is an evening one on Brampton, not a night one, and the channels' bootstrap draws are correlated at 0.43--0.84, so the four intervals are nearer two tests than four. Not a night increment, not a connector effect; the heavy-class hourly allocation remains a proxy and is not drawn.} \repofile{met/hh_night_grid_v2.csv}; \repofile{met/hh_night_jointcorr_v2.csv}; \repofile{met/hh_night_coverage_v2.csv}. \tabback{sec:s82}{8.2\ Network flow and freight dose}}\label{fig:nightgrid}
```

scaffold:
```tex
(P1) \caption{Weekday share of daily volume by clock bin on Brampton Road (510107) and Louisville Road (510649), both directions, in four 79-day windows: summer 2024, the 2025 control, pre-opening 2026 and post-opening 2026, on jointly complete days (51, 57, 56 and 57 of 57), with one-week calendar-block intervals, pointwise.
(P2) \judgement{$H_0$: the night share (20--05) is unchanged after 15 July 2026 against each of the three pre-windows.
(P3) Statistic: post-opening minus baseline share, percentage points.
(P4) Night: against the 2025 control, Brampton E $-1.86$ $[-2.66,-1.05]$, Louisville W $-0.73$ $[-1.72,-0.00]$; against summer 2024, Louisville E $-0.58$ $[-1.18,-0.08]$; the nine remaining night contrasts cross zero, all four against pre-2026 among them.
(P5) Dusk (17--20): Brampton E $+3.09$, $+1.75$ and $+1.27$ against the control, summer 2024 and pre-2026, each excluding zero;
(P6) Brampton W $+2.38$ and $+1.31$ against the first two.
(P7) Second-half minus first-half rows are within their intervals in every post-opening bin; the pre-2026 window drifts on Louisville E (night $-1.08$, dusk $-2.47$, day $+1.79$).
(P8) Conclusion: $H_0$ is retained on every channel against two of the three baselines and rejected on Brampton E against the 2025 control alone, which is the one window whose night share sits above the other three; the shift the counts record after the opening is an evening one on Brampton, not a night one, and the channels' bootstrap draws are correlated at 0.43--0.84, $\Rightarrow$ the four intervals are nearer two tests than four.
(P9) Not a night increment, not a connector effect; the heavy-class hourly allocation remains a proxy and is not drawn.} \repofile{met/hh_night_grid_v2.csv};
(P10) \repofile{met/hh_night_jointcorr_v2.csv};
(P11) \repofile{met/hh_night_coverage_v2.csv}.
(P12) \tabback{sec:s82}{8.2\ Network flow $\wedge$ freight dose}}\label{fig:nightgrid}
```

## L532 [caption] 210 words -- Carrier gain: route choice, assignment, cycle; determined up to $(\Delta t,\Delta\sigma)$
banned: none

```tex
\begin{table}[H]\centering\footnotesize\caption{\textbf{Result.} $\est{\delta_s}$ ($\mu$g\,m$^{-3}$), 95\% CR1 interval, regional loading $\phi_s$, $R^2$, on the two-year join (PurpleAir 2024-06 to 2026-10; \repofile{hh_hourly_join.py} v4; \repofile{hh_model_v2.csv}, TL run f0aa2a4). The wind is aligned to the PM hour (the KSAV record labels the end of each hour and is shifted back one hour; \repofile{met/wind_audit_lag_v1.csv}); the local correction $\xi=$ loo is now fitted on og rather than hh (see the remark `Receptor health'). Against the thirteen-month table of the thirteen-month design, the og row without a regional term moves from $-1.30$ to $-0.85$ and its interval now covers zero, while the ty and loo rows keep their sign ($-0.66\pm0.27$ reproduces \repofile{met/hh_model_ym_v1.csv} exactly); wv and hh remain uninformative. Rows marked $\dagger$ include a selection term: the share of missing hours differs between the port and other sectors in the window (\repofile{met/hh_missing_by_sector_v1.csv}; hh 0.79 vs 0.66 in ctrl25 and 0.31 vs 0.17 in post26), and they are reported, not interpreted. The FEM rows are those of the thirteen-month design and are restated once \repofile{met/aqs_fem_vs_receptors_v1.csv} enters the design. \takeaway{On two years of pre-period, og lies below zero under the ty and loo terms and not under none; wv and hh are uninformative; hh's rows are selected by missingness.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}}\label{tab:model}
```

scaffold:
```tex
(P1) \begin{table}[H]\centering\footnotesize\caption{\textbf{Result.} $\est{\delta_s}$ ($\mu$g\,m$^{-3}$), 95\% CR1 interval, regional loading $\phi_s$, $R^2$, on the two-year join (PurpleAir 2024-06 to 2026-10;
(P2) \repofile{hh_hourly_join.py} v4;
(P3) \repofile{hh_model_v2.csv}, TL run f0aa2a4).
(P4) The wind is aligned to the PM hour (the KSAV record labels the end of each hour and is shifted back one hour;
(P5) \repofile{met/wind_audit_lag_v1.csv}); the local correction $\xi=$ loo is now fitted on og rather than hh (see the remark `Receptor health').
(P6) Against the thirteen-month table of the thirteen-month design, the og row without a regional term moves from $-1.30$ to $-0.85$ and its interval now covers zero, $\wedge$ (contrast) the ty and loo rows keep their sign ($-0.66\pm0.27$ reproduces \repofile{met/hh_model_ym_v1.csv} exactly); wv and hh remain uninformative.
(P7) Rows marked $\dagger$ include a selection term: the share of missing hours differs between the port and other sectors in the window (\repofile{met/hh_missing_by_sector_v1.csv}; hh 0.79 vs 0.66 in ctrl25 and 0.31 vs 0.17 in post26) $\wedge$ they are reported, not interpreted.
(P8) The FEM rows are those of the thirteen-month design and are restated once \repofile{met/aqs_fem_vs_receptors_v1.csv} enters the design.
(P9) \takeaway{On two years of pre-period, og lies below zero under the ty and loo terms and not under none; wv $\wedge$ hh are uninformative; hh's rows are selected by missingness.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}}\label{tab:model}
```

## L392 [prose] 203 words -- Carrier gain: route choice, assignment, cycle; determined up to $(\Delta t,\Delta\sigma)$
banned: none

```tex
\lead{Events.} Two masks and one inventory bound the universe. The NOAA Hazard Mapping System (HMS below) marks smoke on eleven days (2025-06-01/02/03, 2025-11-20, 2026-03-22, 2026-04-23/24/26, 2026-07-31, 2026-08-26/29), which removes 72 of 1{,}892 post26 hours and leaves four outlier days unexplained (2025-12-28, 2026-01-02, 2026-02-03, 2026-03-25); the NCEI Storm Events database (683 events in Chatham, Effingham, Bryan and Liberty counties, 2017--2026; \repofile{hh_storm_mask.py}; \repofile{met/storm_mask_hourly_v1.csv}) flags 28 hours in ctrl25, 17 in pre26 and none in post26, so it enters \secref{sec:model}{\S7 Model Results} as a sensitivity that cannot by itself make post26 differ from its control, while the same storm and fog hours, set against matched dry hours in \secref{sec:s845}{\S8.4.5 Bearing by kernel regression}, are where the SO$_2$ record and the PM$_{2.5}$ record part company. The regulatory inventory of the region (\repofile{hh_aqs_crawl.py}; \repofile{met/aqs_monitor_inventory_v2.csv}) holds no NO$_2$ and no CO monitor within a $1^\circ\times1.3^\circ$ box around the terminal, Chatham's two sites being the only regulatory ones, so the regional NO$_2$ background of \arefmark{A3} is satellite-borne by necessity; and the same consolidation (\repofile{hh_dump_consolidate.py}; \repofile{met/aqs_region_coverage_v1.csv}) fixes the regulatory PM$_{2.5}$ lineage of the west side---0017 (1.3~km from 1002) 1999--2012, 0091 (3.7~km) 1999 to 2019-06, 1002 from 2017-11, with twenty months of 0091--1002 overlap as the bridge---which is why one regulatory receptor, not three, stands beside the sensors.
```

scaffold:
```tex
(P1) \lead{Events.} Two masks and one inventory bound the universe.
(P2) The NOAA Hazard Mapping System (HMS below) marks smoke on eleven days (2025-06-01/02/03, 2025-11-20, 2026-03-22, 2026-04-23/24/26, 2026-07-31, 2026-08-26/29), which removes 72 of 1{,}892 post26 hours and leaves four outlier days unexplained (2025-12-28, 2026-01-02, 2026-02-03, 2026-03-25); the NCEI Storm Events database (683 events in Chatham, Effingham, Bryan and Liberty counties, 2017--2026;
(P3) \repofile{hh_storm_mask.py};
(P4) \repofile{met/storm_mask_hourly_v1.csv}) flags 28 hours in ctrl25, 17 in pre26 and none in post26, $\Rightarrow$ it enters \secref{sec:model}{\S7 Model Results} as a sensitivity that cannot by itself make post26 differ from its control, $\wedge$ (contrast) the same storm and fog hours, set against matched dry hours in \secref{sec:s845}{\S8.4.5 Bearing by kernel regression}, are where the $\Rightarrow$$_2$ record and the PM$_{2.5}$ record part company.
(P5) The regulatory inventory of the region (\repofile{hh_aqs_crawl.py};
(P6) \repofile{met/aqs_monitor_inventory_v2.csv}) holds no NO$_2$ and no CO monitor within a $1^\circ\times1.3^\circ$ box around the terminal, Chatham's two sites being the only regulatory ones, $\Rightarrow$ the regional NO$_2$ background of \arefmark{A3} is satellite-borne by necessity; and the same consolidation (\repofile{hh_dump_consolidate.py};
(P7) \repofile{met/aqs_region_coverage_v1.csv}) fixes the regulatory PM$_{2.5}$ lineage of the west side---0017 (1.3~km from 1002) 1999--2012, 0091 (3.7~km) 1999 to 2019-06, 1002 from 2017-11, with twenty months of 0091--1002 overlap as the bridge---which is why one regulatory receptor, not three, stands beside the sensors.
```

## L1347 [prose] 199 words -- Receptor measurement and calibration
banned: none

```tex
Two statistics of the same record are set against each other in \tabref{tab:so2place}: the share of hours above the detection limit, which a zero offset can move, and the count of hours above five times that limit, which it cannot. The share rises in every wind class while the second monitor stays flat, and the analyser floor reaches the limit in the month the share peaks; a statistic that rises with the instrument's zero and not with any bearing is a calibration record, and the share is one. The exceedance count has a bearing, the same in quiet and episode months, and no occurrence after 2025-09. Its diurnal shape in the Garden City class, a midday maximum with no weekday cycle (\repofile{met/so2_episode_diurnal_v1.csv}), is the signature of an elevated continuous source: ground-level maxima from a stack arrive under unstable daytime mixing, not with gate traffic or scheduled ships \cite[ch.~5]{turner1970}. $\therefore$ a north-north-east point source underlies the record through 2025-09 and is an order of magnitude weaker after; the lay berth (\secref{sec:s822}{\S8.2.2 Vessel calls against the SO$_2$ record}) and the connector date neither its presence nor its weakening; its bearing is made precise and its identity is taken from the emissions inventory in \secref{sec:s845}{\S8.4.5 Bearing by kernel regression}.
```

scaffold:
```tex
(P1) Two statistics of the same record are set against each other in \tabref{tab:so2place}: the share of hours above the detection limit, which a zero offset can move, and the count of hours above five times that limit, which it cannot.
(P2) The share rises in every wind class $\wedge$ (contrast) the second monitor stays flat, and the analyser floor reaches the limit in the month the share peaks; a statistic that rises with the instrument's zero and not with any bearing is a calibration record, and the share is one.
(P3) The exceedance count has a bearing, the same in quiet and episode months, and no occurrence after 2025-09.
(P4) Its diurnal shape in the Garden City class, a midday maximum with no weekday cycle (\repofile{met/so2_episode_diurnal_v1.csv}), is the signature of an elevated continuous source: ground-level maxima from a stack arrive under unstable daytime mixing, not with gate traffic or scheduled ships \cite[ch.~5]{turner1970}.
(P5) $\therefore$ a north-north-east point source underlies the record through 2025-09 and is an order of magnitude weaker after; the lay berth (\secref{sec:s822}{\S8.2.2 Vessel calls against the $\Rightarrow$$_2$ record}) and the connector date neither its presence nor its weakening; its bearing is made precise and its identity is taken from the emissions inventory in \secref{sec:s845}{\S8.4.5 Bearing by kernel regression}.
```

## L1582 [prose] 189 words -- Environmental-justice decision
banned: none

```tex
\paragraph{Who is at risk, before how much.} Corburn separates ``who are the persons at risk'' from ``what level of risk is ultimately acceptable'' \cite[p.~87]{corburn2005}. Regulatory practice answers the second with an exceedance count; \tabref{tab:pool} answers the first, as sign and size by sector and wind regime under every check in \tabref{tab:hac}. This is the design of the quantitative EJ literature: host neighbourhoods within a fixed radius against non-host areas, robust across 1, 3 and 5\,km, reported as population-weighted aggregates rather than neighbourhood means \cite[pp.~11, 67]{ucc2007}, with the control set restricted to the same metropolitan area as the conservative comparison \cite[p.~76]{ucc2007}. Here the wind rose supplies the radius, the sector the host area, and \tabref{tab:terrainpop} the weights. The temporal-order half of identification is Bullard's: in Houston ``the residential character of the neighborhoods had been established long before the industrial facilities invaded the areas'' \cite[p.~15]{bullard1990}; the equivalent record here is the decennial and ACS lineage of the four polygons and the 2017--19 regulatory PM$_{2.5}$ record at site 0091, both of which predate the opening. Regionally, EPA Region~4 host neighbourhoods are 54\,\% people of colour against 30\,\% elsewhere, and Georgia is among the states whose host neighbourhoods are majority people of colour \cite[pp.~12, 74]{ucc2007}.
```

scaffold:
```tex
(P1) \paragraph{Who is at risk, before how much.} Corburn separates ``who are the persons at risk'' from ``what level of risk is ultimately acceptable'' \cite[p.~87]{corburn2005}.
(P2) Regulatory practice answers the second with an exceedance count;
(P3) \tabref{tab:pool} answers the first, as sign and size by sector and wind regime under every check in \tabref{tab:hac}.
(P4) This is the design of the quantitative EJ literature: host neighbourhoods within a fixed radius against non-host areas, robust across 1, 3 and 5\,km, reported as population-weighted aggregates rather than neighbourhood means \cite[pp.~11, 67]{ucc2007}, with the control set restricted to the same metropolitan area as the conservative comparison \cite[p.~76]{ucc2007}.
(P5) Here the wind rose supplies the radius, the sector the host area, and \tabref{tab:terrainpop} the weights.
(P6) The temporal-order half of identification is Bullard's: in Houston ``the residential character of the neighborhoods had been established long before the industrial facilities invaded the areas'' \cite[p.~15]{bullard1990}; the equivalent record here is the decennial and ACS lineage of the four polygons and the 2017--19 regulatory PM$_{2.5}$ record at site 0091, both of which predate the opening.
(P7) Regionally, EPA Region~4 host neighbourhoods are 54\,\% people of colour against 30\,\% elsewhere $\wedge$ Georgia is among the states whose host neighbourhoods are majority people of colour \cite[pp.~12, 74]{ucc2007}.
```

## L1864 [prose] 185 words -- Dated changes before $\tau$: pre-history, trend, autumn 2025, and the lay-berth hypothesis
banned: none

```tex
\lead{Finding.} The design measures the comparison year, not the opening. The weather of the post-opening window is ordinary and its sector mix can move no receptor by more than a tenth of a microgram per cubic metre; the window mean did not change on the sensors or on the regulatory instrument while the port-sector hours of 2026 ran lower than those of 2025 on every one of them; and placebo opening dates in 2025 recover interactions of either sign---the finding the met-equivalence panel had already reached about ctrl25 from the other side---so the pre-opening window and the summer of 2024, the two baselines the count side now sets beside ctrl25, are the instruments that decide which year is the odd one, and a further test at $\tau$ is not. Figures~\ref{fig:placebogrid}, \ref{fig:porttrend} and \ref{fig:sourcesplit} draw the two-year placebo grid, the L\&A envelope with the SO$_2$ series, and the two-source test; the one-minute wind panel measures the lateral-turbulence variance the kernel lacks. And the regulatory eye on the west side has narrowed since 2012 from three sites to one, which is why the FEM check is a single site and why the \S58.10 request stands where the first panel left it.
```

scaffold:
```tex
(P1) \lead{Finding.} The design measures the comparison year, not the opening.
(P2) The weather of the post-opening window is ordinary and its sector mix can move no receptor by more than a tenth of a microgram per cubic metre; the window mean did not change on the sensors or on the regulatory instrument $\wedge$ (contrast) the port-sector hours of 2026 ran lower than those of 2025 on every one of them; and placebo opening dates in 2025 recover interactions of either sign---the finding the met-equivalence panel had already reached about ctrl25 from the other side---$\Rightarrow$ the pre-opening window and the summer of 2024, the two baselines the count side now sets beside ctrl25, are the instruments that decide which year is the odd one, and a further test at $\tau$ is not.
(P3) Figures~\ref{fig:placebogrid}, \ref{fig:porttrend} and \ref{fig:sourcesplit} draw the two-year placebo grid, the L\&A envelope with the $\Rightarrow$$_2$ series, and the two-source test; the one-minute wind panel measures the lateral-turbulence variance the kernel lacks.
(P4) And the regulatory eye on the west side has narrowed $\Leftarrow$ 2012 from three sites to one, which is why the FEM check is a single site and why the \S58.10 request stands where the first panel left it.
```

## L1245 [caption] 184 words -- Emission and dispersion field
banned: none

```tex
\begin{table*}[tp]\centering\footnotesize\caption{The screening battery of \S5 (\tabref{tab:sep}) and \secref{sec:model}{\S7 Model Results}, applied to the two metrics Section 8 uses without having screened them (\repofile{hh_metric_screen.py} v0.1.1; \repofile{met/hh_metric_screen_so2_v1.csv}, \repofile{met/hh_metric_screen_counts_v1.csv}). Variance shares are sequential one-way decompositions (hour, weekday, month); $\mathrm{acf}_k$ is the residual autocorrelation after those means; the independence lag is the first $k$ with $|\mathrm{acf}_k|<0.1$; between-level share is the fraction of total variance held by the period means at each level. Counts are weekday window rows (Mon--Fri), heavy = FHWA 8--13, each direction on its own row, east before west and north before south. Spatial separability: SO$_2$ untestable at one site; counts in \repofile{met/hh_count_covdiagnostics_v2.csv} (Brampton--Louisville, ctrl25, done; three windows and two pairs pending). \takeaway{PM$_{2.5}$ aggregates to the day (\tabref{tab:sep}); SO$_2$ is a censored episode series with no clock and aggregates to the hour, organised into episodes; the heavy counts hold a third of their variance at the month on the legacy streets and almost none at the year, with an independence lag of 8--16 business days that one-week blocks under-cover (\tabref{tab:tadawin}'s posterior form integrates it).} \tabback{sec:s82}{8.2\ Network flow and freight dose}}\label{tab:screen}
```

scaffold:
```tex
(P1) \begin{table*}[tp]\centering\footnotesize\caption{The screening battery of \S5 (\tabref{tab:sep}) and \secref{sec:model}{\S7 Model Results}, applied to the two metrics Section 8 uses without having screened them (\repofile{hh_metric_screen.py} v0.1.1;
(P2) \repofile{met/hh_metric_screen_so2_v1.csv}, \repofile{met/hh_metric_screen_counts_v1.csv}).
(P3) Variance shares are sequential one-way decompositions (hour, weekday, month);
(P4) $\mathrm{acf}_k$ is the residual autocorrelation after those means; the independence lag is the first $k$ with $|\mathrm{acf}_k|<0.1$; between-level share is the fraction of total variance held by the period means at each level.
(P5) Counts are weekday window rows (Mon--Fri), heavy = FHWA 8--13, each direction on its own row, east before west and north before south.
(P6) Spatial separability: $\Rightarrow$$_2$ untestable at one site; counts in \repofile{met/hh_count_covdiagnostics_v2.csv} (Brampton--Louisville, ctrl25, done; three windows and two pairs pending).
(P7) \takeaway{PM$_{2.5}$ aggregates to the day (\tabref{tab:sep});
(P8) $\Rightarrow$$_2$ is a censored episode series with no clock and aggregates to the hour, organised into episodes; the heavy counts hold a third of their variance at the month on the legacy streets and almost none at the year, with an independence lag of 8--16 business days that one-week blocks under-cover (\tabref{tab:tadawin}'s posterior form integrates it).} \tabback{sec:s82}{8.2\ Network flow $\wedge$ freight dose}}\label{tab:screen}
```

## L460 [caption] 184 words -- Carrier gain: route choice, assignment, cycle; determined up to $(\Delta t,\Delta\sigma)$
banned: none

```tex
\caption{\sat{TEMPO} source--receptor field around $P$ on the veiled imagery (left), $\Delta^P_c$ against distance with the fitted e-folding lengths (centre), and the near--far test (right). The test: a true point source lifts the near mean ($d\le6$~km) above the far mean ($15$--$25$~km); on a synthetic 6-km plume the estimator returns near$-$far $=0.96$. At the terminal near equals far ($0.70$ vs $0.69$); at the eight placebo points near lies within $0.2$ of zero and far is $0.4$--$0.9$. The excess therefore belongs to the whole corridor and the gate is not singled out (\stmtref{S10}). Fit diagnostics (centre): unweighted nonlinear least squares on 396 cells; the exponential explains $R^2=0.02$--$0.06$ of between-cell variance, residual sd falls from $0.48$ (1--6 km) to $0.24$ (20--25 km) with Spearman$(|e|,d)=-0.22$ to $-0.30$, residual skew $-0.3$ to $-0.6$. The lines are descriptive e-folding scales with Jacobian standard errors; weighting cells by $\sqrt{\text{scan count}}$ lengthens the ctrl25 and post26 $L$ to $57$~km and leaves the all-window $L$ at $111$~km and leaves near$-$far within $0.12$ of zero (\secref{sec:exact}{\S7.5 Local computations completed after the checks}). \takeaway{TEMPO does not resolve a gate-local point source. The NNW corridor conveys the excess. Measures that shorten truck time along that corridor address the observed geometry.} \tabback{sec:st}{5\ Anomaly Field, Separability, Advection, TEMPO Field}}\label{fig:field}\end{figure*}
```

scaffold:
```tex
(P1) \caption{\sat{TEMPO} source--receptor field around $P$ on the veiled imagery (left), $\Delta^P_c$ against distance with the fitted e-folding lengths (centre), and the near--far test (right).
(P2) The test: a true point source lifts the near mean ($d\le6$~km) above the far mean ($15$--$25$~km); on a synthetic 6-km plume the estimator returns near$-$far $=0.96$.
(P3) At the terminal near equals far ($0.70$ vs $0.69$); at the eight placebo points near lies within $0.2$ of zero $\wedge$ far is $0.4$--$0.9$.
(P4) The excess $\Rightarrow$ belongs to the whole corridor and the gate is not singled out (\stmtref{S10}).
(P5) Fit diagnostics (centre): unweighted nonlinear least squares on 396 cells; the exponential explains $R^2=0.02$--$0.06$ of between-cell variance, residual sd falls from $0.48$ (1--6 km) to $0.24$ (20--25 km) with Spearman$(|e|,d)=-0.22$ to $-0.30$, residual skew $-0.3$ to $-0.6$.
(P6) The lines are descriptive e-folding scales with Jacobian standard errors; weighting cells by $\sqrt{\text{scan count}}$ lengthens the ctrl25 and post26 $L$ to $57$~km and leaves the all-window $L$ at $111$~km and leaves near$-$far within $0.12$ of zero (\secref{sec:exact}{\S7.5 Local computations completed after the checks}).
(P7) \takeaway{TEMPO does not resolve a gate-local point source.
(P8) The NNW corridor conveys the excess.
(P9) Measures that shorten truck time along that corridor address the observed geometry.} \tabback{sec:st}{5\ Anomaly Field, Separability, Advection, TEMPO Field}}\label{fig:field}\end{figure*}
```

## L541 [prose] 183 words -- Carrier gain: route choice, assignment, cycle; determined up to $(\Delta t,\Delta\sigma)$
banned: none

```tex
\begin{rem}[Two-year design]The PurpleAir record now begins in June 2024, so the pre-opening period holds two summers and two winters rather than one of each (\repofile{hh_model_ym.py}). Under $\gamma^{\mathrm{cm}}$ with $\xi=a_{\mathsf{ty}}$ the og interaction is $-0.66\pm0.27$ on 844 days; under $\gamma^{\mathrm{ym}}$ it is $-0.36\pm0.27$ and its interval covers zero. The T640 gives $-1.92\pm0.58$ and $-1.52\pm0.54$ on the same two specifications, on 69 port$\times$post hours. wv is $-0.07\pm0.27$ under $\gamma^{\mathrm{ym}}$, and hh, with 122 such hours, is $-0.60\pm0.43$ (\repofile{met/hh_model_ym_v1.csv}). The placebo grid refits the model on pre-opening data with the opening moved to every first of the month from August 2024 to April 2026. Under $\gamma^{\mathrm{ym}}$ the true date ranks sixth of twenty-two at og ($p=0.24$) and first at the T640 ($p<0.05$); the T640 grid is negative at every placebo date (mean $-0.41$; 14\% of placebo dates exclude zero on the negative side; the most negative is 1~November 2024), so its first rank marks the end of a trend rather than a step. At wv the true date ranks nineteenth and the grid is positive (\repofile{met/hh_placebo_grid_summary_v1.csv}). $\therefore$ the sensor interaction of \tabref{tab:model} is a thirteen-month artefact that halves under the two-year design, and no instrument dates the port-sector difference to $\tau$.\end{rem}
```

scaffold:
```tex
(P1) \begin{rem}[Two-year design]The PurpleAir record now begins in June 2024, $\Rightarrow$ the pre-opening period holds two summers and two winters rather than one of each (\repofile{hh_model_ym.py}).
(P2) Under $\gamma^{\mathrm{cm}}$ with $\xi=a_{\mathsf{ty}}$ the og interaction is $-0.66\pm0.27$ on 844 days; under $\gamma^{\mathrm{ym}}$ it is $-0.36\pm0.27$ and its interval covers zero.
(P3) The T640 gives $-1.92\pm0.58$ and $-1.52\pm0.54$ on the same two specifications, on 69 port$\times$post hours. wv is $-0.07\pm0.27$ under $\gamma^{\mathrm{ym}}$, and hh, with 122 such hours, is $-0.60\pm0.43$ (\repofile{met/hh_model_ym_v1.csv}).
(P4) The placebo grid refits the model on pre-opening data with the opening moved to every first of the month from August 2024 to April 2026.
(P5) Under $\gamma^{\mathrm{ym}}$ the true date ranks sixth of twenty-two at og ($p=0.24$) and first at the T640 ($p<0.05$); the T640 grid is negative at every placebo date (mean $-0.41$; 14\% of placebo dates exclude zero on the negative side; the most negative is 1~November 2024), $\Rightarrow$ its first rank marks the end of a trend rather than a step.
(P6) At wv the true date ranks nineteenth and the grid is positive (\repofile{met/hh_placebo_grid_summary_v1.csv}).
(P7) $\therefore$ the sensor interaction of \tabref{tab:model} is a thirteen-month artefact that halves under the two-year design, and no instrument dates the port-sector difference to $\tau$.\end{rem}
```

## L1597 [prose] 182 words -- Environmental-justice decision
banned: none

```tex
\paragraph{Decision rule.} Corburn recommends ``taking short-term precautionary actions that build toward broad policy changes'' and insists that street science ``should be scrutinized and viewed as partial'' \cite[p.~223]{corburn2005}. The rule adopted here follows from that and from \tabref{tab:adm}. Measures whose premise is established---the sign and size of the port-sector shift, the dated non-port origin of the SO$_2$ record---are short-horizon and can be asked for now: gate windows and routing on the perimeter streets, an idling limit of the SunQuest form, a reporting cadence of the NoHo form. Measures whose premise is open---the cause of the PM$_{2.5}$ shift, the path-level adopter share of \stmtref{S4}---wait for the files of \secref{sec:next}{\S9 Pending Data} and are not asked for on the present evidence. The carriers' side of the first set is not a cost imposed from outside: Viscelli's experienced drivers ``don't want more miles, they want better wages and consistent schedules'' \cite[p.~112]{viscelli2016}, and a 1999 survey put dry-van drivers at 33.5 unpaid hours a week waiting or loading \cite[p.~104]{viscelli2016}; a consistent gate window is the same term seen from the cab. That is the joint-gain argument of \secref{sec:purpose}{\S0 Purpose} restated with its pages.
```

scaffold:
```tex
(P1) \paragraph{Decision rule.} Corburn recommends ``taking short-term precautionary actions that build toward broad policy changes'' and insists that street science ``should be scrutinized and viewed as partial'' \cite[p.~223]{corburn2005}.
(P2) The rule adopted here follows from that and from \tabref{tab:adm}.
(P3) Measures whose premise is established---the sign and size of the port-sector shift, the dated non-port origin of the $\Rightarrow$$_2$ record---are short-horizon and can be asked for now: gate windows and routing on the perimeter streets, an idling limit of the SunQuest form, a reporting cadence of the NoHo form.
(P4) Measures whose premise is open---the cause of the PM$_{2.5}$ shift, the path-level adopter share of \stmtref{S4}---wait for the files of \secref{sec:next}{\S9 Pending Data} and are not asked for on the present evidence.
(P5) The carriers' side of the first set is not a cost imposed from outside: Viscelli's experienced drivers ``don't want more miles, they want better wages and consistent schedules'' \cite[p.~112]{viscelli2016}, and a 1999 survey put dry-van drivers at 33.5 unpaid hours a week waiting or loading \cite[p.~104]{viscelli2016}; a consistent gate window is the same term seen from the cab.
(P6) That is the joint-gain argument of \secref{sec:purpose}{\S0 Purpose} restated with its pages.
```

## L1223 [caption] 182 words -- Network flow and freight dose
banned: none

```tex
\begin{table*}[t]\centering\footnotesize\caption{The SO$_2$ record at 1002 by regime beside the Georgia Ports Authority's activity tables (\repofile{hh_vessel_dose.py}; \repofile{met/vessel_dose_regimes_v1.csv}; \repofile{open_data/gpa/gpa_vessel_calls_fy2022_2026.csv}; \repofile{open_data/gpa/gpa_savannah_monthly_teu_2003_2026.csv}). Left: raw share of hours at or above the 2~ppb limit and the 99th percentile by regime; the same shares, recomputed after the offset correction, are in \tabref{tab:so2place}. Right: vessel calls by terminal and fiscal year, monthly TEU, and the correlation of the above-limit share with calls over 30 months. \takeaway{The episode falls in the fiscal year with the fewest Ocean Terminal calls and the floor in the year they rose; both correlations are negative; throughput is flat across both event dates. $\therefore$ the vessel count is not the dose of this series; and the null is on the regional term, not on the berth: a hotelling plume is shaped by the dock-side buildings that the Gaussian and puff models omit and the Naples CFD retains \cite[p.~310]{mensink2021}, and 1002 at $2.4$~km lies outside the building-scale domain in which that shaping is decided.} \tabback{sec:s82}{8.2\ Network flow and freight dose}}\label{tab:vesselso2}
```

scaffold:
```tex
(P1) \begin{table*}[t]\centering\footnotesize\caption{The $\Rightarrow$$_2$ record at 1002 by regime beside the Georgia Ports Authority's activity tables (\repofile{hh_vessel_dose.py};
(P2) \repofile{met/vessel_dose_regimes_v1.csv};
(P3) \repofile{open_data/gpa/gpa_vessel_calls_fy2022_2026.csv};
(P4) \repofile{open_data/gpa/gpa_savannah_monthly_teu_2003_2026.csv}).
(P5) Left: raw share of hours at or above the 2~ppb limit and the 99th percentile by regime; the same shares, recomputed after the offset correction, are in \tabref{tab:so2place}.
(P6) Right: vessel calls by terminal and fiscal year, monthly TEU, and the correlation of the above-limit share with calls over 30 months.
(P7) \takeaway{The episode falls in the fiscal year with the fewest Ocean Terminal calls and the floor in the year they rose; both correlations are negative; throughput is flat across both event dates.
(P8) $\therefore$ the vessel count is not the dose of this series; and the null is on the regional term, not on the berth: a hotelling plume is shaped by the dock-side buildings that the Gaussian and puff models omit and the Naples CFD retains \cite[p.~310]{mensink2021}, and 1002 at $2.4$~km lies outside the building-scale domain in which that shaping is decided.} \tabback{sec:s82}{8.2\ Network flow $\wedge$ freight dose}}\label{tab:vesselso2}
```

## L1867 [caption] 178 words -- Dated changes before $\tau$: pre-history, trend, autumn 2025, and the lay-berth hypothesis
banned: none

```tex
\caption{Drakewell extract against the windows: weekday (Mon--Fri) FHWA class 8--13 vehicles per day, all directions, by window; change post26 $-$ pre26 and post26 $-$ ctrl25 with 95\% intervals from a 2,000-draw weekly-block bootstrap of weekdays, in the form of \tabref{tab:did} (\repofile{met/tada_extract_window_summary_v1.csv}). Weekdays per window in the footer; 510129 post26 rests on 33 weekdays (46 days). Class 8--13 is the dose variable because the EMFAC NO$_x$ factor for trucks, $6.18$~g\,km$^{-1}$, is thirteen times the passenger-car factor \cite[p.~123]{schulte2018}. Posterior form of the same contrasts, AR(1) error integrated, $g$-prior on the step, summer 2024 as a third baseline (\repofile{hh_window_bayes.py}; \repofile{met/hh_window_bayes_v1.csv}): Grange $+375$ $[218,529]$, $\log_{10}\mathrm{BF}_{10}=4.7$ vs ctrl25, $+456$ $[284,627]$, $5.7$ vs summer24, $+115$ $[-78,305]$, $-0.7$ vs pre26; Louisville $-42$ $[-75,-10]$, $0.6$; $+34$ $[2,65]$, $0.0$; $+66$ $[32,99]$, $3.2$; Brampton $+40$ $[21,60]$, $3.5$; $+4$ $[-18,26]$, $-1.0$; $-11$ $[-50,29]$, $-0.9$. \takeaway{The terminal approach is above both prior years and not above the eleven weeks before opening (Grange $\mathrm{BF}_{10}>10^4$ against 2024 and 2025, $<1$ against pre26) $\Rightarrow$ the approach-road rise predates $\tau$; the residential-adjacent streets did not fall: Louisville $+34$ against pre26, $-42$ against 2025, $+66$ against 2024 ($\mathrm{BF}_{10}>1$ on the 2024 contrast only), Brampton $+4$, $+40$, $-11$ ($\mathrm{BF}_{10}>1$ on the 2025 contrast only, the low-dose summer on that street). The controls are flat. The counts do not attribute the Louisville change to the connector.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}}\label{tab:tadawin}
```

scaffold:
```tex
(P1) \caption{Drakewell extract against the windows: weekday (Mon--Fri) FHWA class 8--13 vehicles per day, all directions, by window; change post26 $-$ pre26 and post26 $-$ ctrl25 with 95\% intervals from a 2,000-draw weekly-block bootstrap of weekdays, in the form of \tabref{tab:did} (\repofile{met/tada_extract_window_summary_v1.csv}).
(P2) Weekdays per window in the footer; 510129 post26 rests on 33 weekdays (46 days).
(P3) Class 8--13 is the dose variable $\Leftarrow$ the EMFAC NO$_x$ factor for trucks, $6.18$~g\,km$^{-1}$, is thirteen times the passenger-car factor \cite[p.~123]{schulte2018}.
(P4) Posterior form of the same contrasts, AR(1) error integrated, $g$-prior on the step, summer 2024 as a third baseline (\repofile{hh_window_bayes.py};
(P5) \repofile{met/hh_window_bayes_v1.csv}): Grange $+375$ $[218,529]$, $\log_{10}\mathrm{BF}_{10}=4.7$ vs ctrl25, $+456$ $[284,627]$, $5.7$ vs summer24, $+115$ $[-78,305]$, $-0.7$ vs pre26;
(P6) Louisville $-42$ $[-75,-10]$, $0.6$;
(P7) $+34$ $[2,65]$, $0.0$;
(P8) $+66$ $[32,99]$, $3.2$;
(P9) Brampton $+40$ $[21,60]$, $3.5$;
(P10) $+4$ $[-18,26]$, $-1.0$;
(P11) $-11$ $[-50,29]$, $-0.9$.
(P12) \takeaway{The terminal approach is above both prior years and not above the eleven weeks before opening (Grange $\mathrm{BF}_{10}>10^4$ against 2024 and 2025, $<1$ against pre26) $\Rightarrow$ the approach-road rise predates $\tau$; the residential-adjacent streets did not fall: Louisville $+34$ against pre26, $-42$ against 2025, $+66$ against 2024 ($\mathrm{BF}_{10}>1$ on the 2024 contrast only), Brampton $+4$, $+40$, $-11$ ($\mathrm{BF}_{10}>1$ on the 2025 contrast only, the low-dose summer on that street).
(P13) The controls are flat.
(P14) The counts do not attribute the Louisville change to the connector.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}}\label{tab:tadawin}
```

## L1855 [caption] 175 words -- Dated changes before $\tau$: pre-history, trend, autumn 2025, and the lay-berth hypothesis
banned: none

```tex
\caption{Two hypotheses on one record, each with the bar that decides it (\repofile{hh_fig_femrecon.py}; \repofile{met/aqs_fem_vs_receptors_v1.csv}; \repofile{met/hh_model_basis_sensitivity_v1.csv}; verdicts in \repofile{met/hh_femrecon_verdicts_v1.csv}). (a) Window-mean excess over Tybee, post26 $-$ ctrl25, daily means on non-smoke common FEM hours, 95\,\% day-bootstrap; the band is the T640's own interval. (b) $\delta_s$ of \eqnref{eq:site} under $\xi=0$ (circle) and $\xi=a_{\mathrm{ty}}$ (square), 95\,\% CR1, corrected basis for the sensors; one connected pair per receptor. \judgement{$\mathrm H_{\mathrm{cal}}$: a sensor's window excess agrees with the FEM's; bar, its interval meets the band. Observed: every receptor meets it, wv at the edge ($-1.33\,[-1.82,-0.87]$ against $[-0.97,0.68]$). $\mathrm H_{\mathrm{sign}}$: $\operatorname{sign}\delta_s$ is the same under both $\xi$ and both intervals exclude zero; bar, solid pair. Observed: T640 and og solid ($-1.85\to-1.19$; $-1.13\to-0.65$); wv and hh hollow, one interval covering zero. Object: the corrected basis and the regional term. Diagnostic: interval overlap in (a), paired exclusion of zero in (b). Status: the corrected basis is admissible at all four; $\delta_s$ is robust to $\xi$ at og and the T640 only; the placebo-date grid (\tabref{tab:placebo}) withholds the dating of either from $\tau$, so \stmtref{S4} stays withdrawn.} \tabback{sec:s841}{8.4.1\ Correction basis and the regulatory receptor}}\label{fig:femrecon}\end{figure*}
```

scaffold:
```tex
(P1) \caption{Two hypotheses on one record, each with the bar that decides it (\repofile{hh_fig_femrecon.py};
(P2) \repofile{met/aqs_fem_vs_receptors_v1.csv};
(P3) \repofile{met/hh_model_basis_sensitivity_v1.csv}; verdicts in \repofile{met/hh_femrecon_verdicts_v1.csv}).
(P4) (a) Window-mean excess over Tybee, post26 $-$ ctrl25, daily means on non-smoke common FEM hours, 95\,\% day-bootstrap; the band is the T640's own interval.
(P5) (b) $\delta_s$ of \eqnref{eq:site} under $\xi=0$ (circle) and $\xi=a_{\mathrm{ty}}$ (square), 95\,\% CR1, corrected basis for the sensors; one connected pair per receptor.
(P6) \judgement{$\mathrm H_{\mathrm{cal}}$: a sensor's window excess agrees with the FEM's; bar, its interval meets the band.
(P7) Observed: every receptor meets it, wv at the edge ($-1.33\,[-1.82,-0.87]$ against $[-0.97,0.68]$).
(P8) $\mathrm H_{\mathrm{sign}}$: $\operatorname{sign}\delta_s$ is the same under both $\xi$ and both intervals exclude zero; bar, solid pair.
(P9) Observed: T640 and og solid ($-1.85\to-1.19$;
(P10) $-1.13\to-0.65$); wv and hh hollow, one interval covering zero.
(P11) Object: the corrected basis and the regional term.
(P12) Diagnostic: interval overlap in (a), paired exclusion of zero in (b).
(P13) Status: the corrected basis is admissible at all four;
(P14) $\delta_s$ is robust to $\xi$ at og and the T640 only; the placebo-date grid (\tabref{tab:placebo}) withholds the dating of either from $\tau$, $\Rightarrow$ \stmtref{S4} stays withdrawn.} \tabback{sec:s841}{8.4.1\ Correction basis and the regulatory receptor}}\label{fig:femrecon}\end{figure*}
```

## L1218 [prose] 174 words -- Network flow and freight dose
banned: none

```tex
The dose is tabulated by calendar month because the air record changed by month. \tabref{tab:heavydose} supports three relations. The control summer is not neutral: it sits above 2024 on Louisville Road and below it on Brampton Road, so any contrast against ctrl25 inherits a sign from the arterial chosen. Across the thirteen non-camera stations the winter of 2025--26 holds two ratios below $0.85$, US~17 in Liberty County and Brampton Road, and the rest sit within a tenth of unity or above it. Three counted roads lie inside the Garden City wedge of all four receptors, Brampton Road, Grange Road and Jimmy DeLoach Parkway, and only the first shows a deficit, so the deficit belongs to one arterial and not to the wedge (\repofile{met/tada_station_coords_v1.csv}). That deficit is gone by the summer of 2026, when Brampton Road runs at 0.88--1.08 of its 2024 heavy count. $\therefore$ there is no network-wide heavy-vehicle step in autumn 2025; the co-timing of the Brampton deficit with the Garden City-wedge decline of Fig.~\ref{fig:sourcesplit} is recorded as co-timing, and the counts, which observe $H_{rt}$ on $R_{\text{obs}}$ only, attribute nothing (\secref{sec:s85}{\S8.5 Bayesian attribution}).
```

scaffold:
```tex
(P1) The dose is tabulated by calendar month $\Leftarrow$ the air record changed by month.
(P2) \tabref{tab:heavydose} supports three relations.
(P3) The control summer is not neutral: it sits above 2024 on Louisville Road and below it on Brampton Road, $\Rightarrow$ any contrast against ctrl25 inherits a sign from the arterial chosen.
(P4) Across the thirteen non-camera stations the winter of 2025--26 holds two ratios below $0.85$, US~17 in Liberty County and Brampton Road, and the rest sit within a tenth of unity or above it.
(P5) Three counted roads lie inside the Garden City wedge of all four receptors, Brampton Road, Grange Road and Jimmy DeLoach Parkway, and only the first shows a deficit, $\Rightarrow$ the deficit belongs to one arterial and not to the wedge (\repofile{met/tada_station_coords_v1.csv}).
(P6) That deficit is gone by the summer of 2026, when Brampton Road runs at 0.88--1.08 of its 2024 heavy count.
(P7) $\therefore$ there is no network-wide heavy-vehicle step in autumn 2025; the co-timing of the Brampton deficit with the Garden City-wedge decline of Fig.~\ref{fig:sourcesplit} is recorded as co-timing, and the counts, which observe $H_{rt}$ on $R_{\text{obs}}$ only, attribute nothing (\secref{sec:s85}{\S8.5 Bayesian attribution}).
```

## L1075 [prose] 172 words -- The neutral slice: dose, indicator or neither
banned: none

```tex
{\tabref{tab:nusel}. At every og cell the profile maximiser is the Gaussian law; $\nu=3$ loses $3.1$, $6.3$ and $6.7$ log-likelihood units. $\Prob(\nu\le6\mid\text{data})(\mathcal X)$ is $(0.12,\,0.04,\,0.03)$ under Ju\'arez--Steel and $(0.45,\,0.20,\,0.18)$ under the Jeffreys prior, whose density rises as $\nu^{-\frac{1}{2}}$ at the origin. Heavy tails are selected only where \modref{M1} rejected normality: wv/none $\hat\nu=4$ (gain $5.1$ over Gaussian; $\Prob(\nu\le6)=0.71$ and $0.93$ under the two priors) and hh/loo $\hat\nu=6$ (gain $3.6$; $0.44$ and $0.82$). Within the Gaussian law the ramp is not identified either: at og/none the profile likelihood at $\hat q^{\frac{1}{2}}=0.56$ exceeds the floor by $0.63$, at og/ty by $0.07$, at og/loo by $0.00$. Recovery at $n=59$: $\nu_{\text{true}}=\infty$ is returned 16 times in 20 and $\nu_{\text{true}}=3$ as $3$ or $6$ in 20 of 20, but $\nu_{\text{true}}=6$ and $30$ are spread across the grid. On a 49-point $q$ grid (\repofile{hh_nu_grid_refine.py}; \repofile{met/hh_nu_select_v2_grid49.csv}) the og maximiser is the Gaussian law in all three $\xi$ cells, $\hat q^{\frac12}$ is unchanged, and $\Prob(\nu\le6\mid\text{data})$ moves by at most $0.02$ under the flat prior on $\log q$; a flat prior on $q$ itself lowers the wv/none and hh/none masses from $0.74$ and $0.38$ to $0.58$ and $0.23$, so the one cell in which $\nu$ is informative is also the one cell sensitive to the prior on $q$.}
```

scaffold:
```tex
(P1) {\tabref{tab:nusel}.
(P2) At every og cell the profile maximiser is the Gaussian law;
(P3) $\nu=3$ loses $3.1$, $6.3$ and $6.7$ log-likelihood units.
(P4) $\Prob(\nu\le6\mid\text{data})(\mathcal X)$ is $(0.12,\,0.04,\,0.03)$ under Ju\'arez--Steel and $(0.45,\,0.20,\,0.18)$ under the Jeffreys prior, whose density rises as $\nu^{-\frac{1}{2}}$ at the origin.
(P5) Heavy tails are selected only where \modref{M1} rejected normality: wv/none $\hat\nu=4$ (gain $5.1$ over Gaussian;
(P6) $\Prob(\nu\le6)=0.71$ and $0.93$ under the two priors) and hh/loo $\hat\nu=6$ (gain $3.6$;
(P7) $0.44$ and $0.82$).
(P8) Within the Gaussian law the ramp is not identified either: at og/none the profile likelihood at $\hat q^{\frac{1}{2}}=0.56$ exceeds the floor by $0.63$, at og/ty by $0.07$, at og/loo by $0.00$.
(P9) Recovery at $n=59$: $\nu_{\text{true}}=\infty$ is returned 16 times in 20 and $\nu_{\text{true}}=3$ as $3$ or $6$ in 20 of 20, $\wedge$ (contrast) $\nu_{\text{true}}=6$ and $30$ are spread across the grid.
(P10) On a 49-point $q$ grid (\repofile{hh_nu_grid_refine.py};
(P11) \repofile{met/hh_nu_select_v2_grid49.csv}) the og maximiser is the Gaussian law in all three $\xi$ cells, $\hat q^{\frac12}$ is unchanged, and $\Prob(\nu\le6\mid\text{data})$ moves by at most $0.02$ under the flat prior on $\log q$; a flat prior on $q$ itself lowers the wv/none and hh/none masses from $0.74$ and $0.38$ to $0.58$ and $0.23$, $\Rightarrow$ the one cell in which $\nu$ is informative is also the one cell sensitive to the prior on $q$.}
```

## L1071 [prose] 166 words -- The neutral slice: dose, indicator or neither
banned: none

```tex
{\textsc{Hold}, with the identification caveat made quantitative: the predictive sd is three to eight times the site standard errors, so the hierarchy is calibrated because it is diffuse. The same hierarchy's sampler, run for the count network in \secref{sec:s82}{\S8.2 Network flow and freight dose}, was tested by simulation-based calibration: 300 draws of $(\mu,\tau)$ from the prior, data on the eleven stations' standard errors, and the rank of each true value among 99 thinned posterior draws~\cite[Alg.~1, \S5.1]{talts2018}. $\mu$ and the station effects were uniform on every baseline ($p=0.52$--$0.99$), $\tau$ was not ($p<0.001$, rank mean 0.58--0.59, the signature the authors give for a posterior biased low, p.~7), the cause a log-spaced grid sampled without its Jacobian; with the Jacobian every rank is uniform ($p=0.20$--$0.41$; \repofile{hh_sbc_pool.py}; \repofile{met/hh_sbc_pool_summary_v1.csv}). The exact-grid posterior of this section does not share the defect---its grid is integrated, not sampled---so the pooled $\mu$ above stands as computed. Two sites do not pin $\tau$, which is the stated reason the og result is reported on its own evidence and the pooled $\mu$ as prior-dependent (\chkref{C10}).}
```

scaffold:
```tex
(P1) {\textsc{Hold}, with the identification caveat made quantitative: the predictive sd is three to eight times the site standard errors, $\Rightarrow$ the hierarchy is calibrated $\Leftarrow$ it is diffuse.
(P2) The same hierarchy's sampler, run for the count network in \secref{sec:s82}{\S8.2 Network flow $\wedge$ freight dose}, was tested by simulation-based calibration: 300 draws of $(\mu,\tau)$ from the prior, data on the eleven stations' standard errors, and the rank of each true value among 99 thinned posterior draws~\cite[Alg.~1, \S5.1]{talts2018}.
(P3) $\mu$ and the station effects were uniform on every baseline ($p=0.52$--$0.99$), $\tau$ was not ($p<0.001$, rank mean 0.58--0.59, the signature the authors give for a posterior biased low, p.~7), the cause a log-spaced grid sampled without its Jacobian; with the Jacobian every rank is uniform ($p=0.20$--$0.41$;
(P4) \repofile{hh_sbc_pool.py};
(P5) \repofile{met/hh_sbc_pool_summary_v1.csv}).
(P6) The exact-grid posterior of this section does not share the defect---its grid is integrated, not sampled---$\Rightarrow$ the pooled $\mu$ above stands as computed.
(P7) Two sites do not pin $\tau$, which is the stated reason the og result is reported on its own evidence and the pooled $\mu$ as prior-dependent (\chkref{C10}).}
```

## L221 [prose] 162 words -- \bfseries Guide for readers: a route by intent
banned: none

```tex
\textbf{Wanting one number} & \tabref{tab:pool}, \tabref{tab:hac}: Ogeecheeton's port-sector PM$_{2.5}$ fell $0.5$--$1.0$~$\mu$g\,m$^{-3}$ after opening. Take the number this way: $0.5$--$1.0$ is the span of posterior means across three regional terms; $\Prob(\delta<0)\ge0.98$ is a one-sided posterior probability under a flat prior (numerically the one-sided $z$-test with Driscoll--Kraay errors), not a $p$-value; under the one-year design every 95\% interval excludes zero (\tabref{tab:model}, \tabref{tab:hac}); under the two-year design the og interval covers zero, and with parallel trends bounded rather than assumed the og decrement holds a post-period departure no larger than $0.24$ times the largest pre-period one (\tabref{tab:honestdid}). Established: the sign and size, under every check run, and reproduced in sign by the regulatory receptor (\secref{sec:s841}{\S8.4.1 Correction basis and the regulatory receptor}). Open: the cause of the drop, because the route share that would attribute it is unidentified (\stmtref{S4}, \secref{sec:s851}{\S8.5.1 A unified assignment--dispersion model}); the regulatory receptor does not date it. A second number, for the record the SO$_2$ analyser keeps: the $\ge10$~ppb hours at 1002 end in 2025-10 (posterior 0.95 for that month, none before 2025), with the International Paper mill's closure and not with the connector (\tabref{tab:so2cp}, \tabref{tab:so2sources}).\\\bottomrule
```

scaffold:
```tex
(P1) \textbf{Wanting one number} & \tabref{tab:pool}, \tabref{tab:hac}: Ogeecheeton's port-sector PM$_{2.5}$ fell $0.5$--$1.0$~$\mu$g\,m$^{-3}$ after opening.
(P2) Take the number this way: $0.5$--$1.0$ is the span of posterior means across three regional terms;
(P3) $\Prob(\delta<0)\ge0.98$ is a one-sided posterior probability under a flat prior (numerically the one-sided $z$-test with Driscoll--Kraay errors), not a $p$-value; under the one-year design every 95\% interval excludes zero (\tabref{tab:model}, \tabref{tab:hac}); under the two-year design the og interval covers zero, and with parallel trends bounded rather than assumed the og decrement holds a post-period departure no larger than $0.24$ times the largest pre-period one (\tabref{tab:honestdid}).
(P4) Established: the sign and size, under every check run, and reproduced in sign by the regulatory receptor (\secref{sec:s841}{\S8.4.1 Correction basis and the regulatory receptor}).
(P5) Open: the cause of the drop, $\Leftarrow$ the route share that would attribute it is unidentified (\stmtref{S4}, \secref{sec:s851}{\S8.5.1 A unified assignment--dispersion model}); the regulatory receptor does not date it.
(P6) A second number, for the record the $\Rightarrow$$_2$ analyser keeps: the $\ge10$~ppb hours at 1002 end in 2025-10 (posterior 0.95 for that month, none before 2025), with the International Paper mill's closure and not with the connector (\tabref{tab:so2cp}, \tabref{tab:so2sources}).\\\bottomrule
```

## L1074 [prose] 161 words -- The neutral slice: dose, indicator or neither
banned: none

```tex
{The marginal likelihood $p(\hat\delta_{1:n}\mid\nu,q)$ by a Rao--Blackwellised bootstrap particle filter \cite[\S\S10.8.3, 12.4.2, 12.7]{durbin2012}\cite{gordon1993} (\repofile{hh_nu_select.py}: $\lambda_d$ sampled per particle as the gamma mixing variable of the $t$ law, the Gaussian state Kalman-updated per particle, $N=800$, common random numbers across the grid) on $\nu\in\{2,3,4,5,6,8,10,15,20,30,50,\infty\}$ and $q^{\frac{1}{2}}$ on the thirteen-point grid of \eqnref{eq:dlm}. Three summaries: the profile maximiser $(\hat\nu,\hat q)$; the posterior over $\nu$ under two priors, the Ju\'arez--Steel $\nu\sim\mathrm{Ga}(2,\tfrac{1}{10})$ (shape, rate; mean 20, mode 10) \cite[\S2.1, eq.~(10)]{juarez2010} and the independence Jeffreys prior of Fonseca, Ferreira and Migon, $\pi_I(\nu)\propto\bigl(\tfrac{\nu}{\nu+3}\bigr)^{\frac{1}{2}}\bigl[\psi'(\tfrac{\nu}{2})-\psi'(\tfrac{\nu+1}{2})-\tfrac{2(\nu+3)}{\nu(\nu+1)^2}\bigr]^{\frac{1}{2}}$ \cite[eq.~(5)]{fonseca2008}, each discretised on the log-spaced grid, with a flat prior on $\log q$; and a recovery study that simulates from the fitted model at $n=59$ with $\nu_{\text{true}}\in\{3,6,30,\infty\}$ and re-estimates $\nu$ (\repofile{hh_nu_recovery_v1.csv}). $\mathrm{Acc}$ for ``$\nu$ identified'': the posterior 90\% set excludes either the heavy-tailed or the Gaussian end. This is a model-selection check on a fixed design; no $D$-optimal choice exists, because the daily inputs are set by the calendar and not by the analyst, and the only design freedom is the log spacing of the $\nu$ grid, which matches the $\frac{1}{\nu^2}$ scaling of the Fisher information in $\nu$.}
```

scaffold:
```tex
(P1) {The marginal likelihood $p(\hat\delta_{1:n}\mid\nu,q)$ by a Rao--Blackwellised bootstrap particle filter \cite[\S\S10.8.3, 12.4.2, 12.7]{durbin2012}\cite{gordon1993} (\repofile{hh_nu_select.py}: $\lambda_d$ sampled per particle as the gamma mixing variable of the $t$ law, the Gaussian state Kalman-updated per particle, $N=800$, common random numbers across the grid) on $\nu\in\{2,3,4,5,6,8,10,15,20,30,50,\infty\}$ and $q^{\frac{1}{2}}$ on the thirteen-point grid of \eqnref{eq:dlm}.
(P2) Three summaries: the profile maximiser $(\hat\nu,\hat q)$; the posterior over $\nu$ under two priors, the Ju\'arez--Steel $\nu\sim\mathrm{Ga}(2,\tfrac{1}{10})$ (shape, rate; mean 20, mode 10) \cite[\S2.1, eq.~(10)]{juarez2010} and the independence Jeffreys prior of Fonseca, Ferreira and Migon, $\pi_I(\nu)\propto\bigl(\tfrac{\nu}{\nu+3}\bigr)^{\frac{1}{2}}\bigl[\psi'(\tfrac{\nu}{2})-\psi'(\tfrac{\nu+1}{2})-\tfrac{2(\nu+3)}{\nu(\nu+1)^2}\bigr]^{\frac{1}{2}}$ \cite[eq.~(5)]{fonseca2008}, each discretised on the log-spaced grid, with a flat prior on $\log q$; and a recovery study that simulates from the fitted model at $n=59$ with $\nu_{\text{true}}\in\{3,6,30,\infty\}$ and re-estimates $\nu$ (\repofile{hh_nu_recovery_v1.csv}).
(P3) $\mathrm{Acc}$ for ``$\nu$ identified'': the posterior 90\% set excludes either the heavy-tailed or the Gaussian end.
(P4) This is a model-selection check on a fixed design; no $D$-optimal choice exists, $\Leftarrow$ the daily inputs are set by the calendar and not by the analyst, and the only design freedom is the log spacing of the $\nu$ grid, which matches the $\frac{1}{\nu^2}$ scaling of the Fisher information in $\nu$.}
```

## L1734 [prose] 161 words -- OTD replies $\Rightarrow$ sources of $H_{r,t
banned: none

```tex
\lead{How the station list was assessed before the extract.} \repofile{stations.csv} lists 29 GDOT continuous-count stations within reach of the receptors \cite{gdot_tada}; \tabref{tab:tada} sets the 20 live on opening day against $\mathcal W$ (\repofile{met/tada_station_window_coverage_v1.csv}). Two facts from that inspection are confirmed by the extract: two of the five WIM sites sit on the terminal approach (Jimmy DeLoach Pkwy, Grange Rd), so loaded and empty drayage are separable there; and six stations run from 2008 and hold the eight summers that \tabref{tab:lavar} used at the reference monitor, three of them core, which makes the eight-summer dispersion of the port-approach truck count computable by \eqnref{eq:larule}. The collector of 2026-10-07/08 (\repofile{tada_raw_audit_v2.md}) is retired as evidence: 133 capture pages, 19 stations, 1--5 October, parsed by \repofile{hh_tada_capture_ingest.py} with four exact identities (\repofile{met/tada_ingest_qa.txt}); those five days post-date the data cut, enter no window, and gave \tabref{tab:tadasample}. The one inference from them that the extract later overturned is the alignment question for 510107, settled below.
```

scaffold:
```tex
(P1) \lead{How the station list was assessed before the extract.} \repofile{stations.csv} lists 29 GDOT continuous-count stations within reach of the receptors \cite{gdot_tada};
(P2) \tabref{tab:tada} sets the 20 live on opening day against $\mathcal W$ (\repofile{met/tada_station_window_coverage_v1.csv}).
(P3) Two facts from that inspection are confirmed by the extract: two of the five WIM sites sit on the terminal approach (Jimmy DeLoach Pkwy, Grange Rd), $\Rightarrow$ loaded and empty drayage are separable there; and six stations run from 2008 and hold the eight summers that \tabref{tab:lavar} used at the reference monitor, three of them core, which makes the eight-summer dispersion of the port-approach truck count computable by \eqnref{eq:larule}.
(P4) The collector of 2026-10-07/08 (\repofile{tada_raw_audit_v2.md}) is retired as evidence: 133 capture pages, 19 stations, 1--5 October, parsed by \repofile{hh_tada_capture_ingest.py} with four exact identities (\repofile{met/tada_ingest_qa.txt}); those five days post-date the data cut, enter no window, and gave \tabref{tab:tadasample}.
(P5) The one inference from them that the extract later overturned is the alignment question for 510107, settled below.
```

## L641 [prose] 159 words -- Carrier gain: route choice, assignment, cycle; determined up to $(\Delta t,\Delta\sigma)$
banned: none

```tex
where $S\succ H$ means ``statement $S$ rests on $H$'', $\mathrm{st}$ is the status column of \tabref{tab:adm} and rungs are its rows. The third line is the content of \textsc{Fail}: the data do not separate $H$ from its alternative. Every failure is paired with a remedy in \tabref{tab:remedies}, split into what can be done with the present data and what the \secref{sec:next}{\S9 Pending Data} requests would add. Every $(s,\xi)$ cell of \tabref{tab:model} was reproduced to $10^{-3}$ before any check was run (\chkref{C1}--\chkref{C10}: \repofile{hh_clt_diagnostics.py}; \chkref{C2} refit, \chkref{C11}, \chkref{C12} and the weighted decay: \repofile{hh_owed.py}, which asserts the match to $10^{-9}$; \chkref{C2} on exact inputs: \repofile{hh_dlm_t_exact.py}; \chkref{C5} public-data step: \repofile{hh_la_variance.py}). Write $\hat\delta_s(\xi)$ for the site estimate and $\mathcal X=\{\text{none},\text{ty},\text{loo}\}$. \textbf{Notation.} A quantity reported over the regional terms is an ordered triple indexed by $\mathcal X$ in that order, $a(\mathcal X)=(a_{\text{none}},a_{\text{ty}},a_{\text{loo}})$; standard errors follow as a second triple, $\mathrm{se}(\mathcal X)$. Any other index set is declared where it is used (\chkref{C9} indexes by the month left out). A model cell is written $\frac s\xi$, as in og/none; the slash is a cell label, never a quotient.\end{defn}
```

scaffold:
```tex
(P1) where $S\succ H$ means ``statement $S$ rests on $H$'', $\mathrm{st}$ is the status column of \tabref{tab:adm} $\wedge$ rungs are its rows.
(P2) The third line is the content of \textsc{Fail}: the data do not separate $H$ from its alternative.
(P3) Every failure is paired with a remedy in \tabref{tab:remedies}, split into what can be done with the present data and what the \secref{sec:next}{\S9 Pending Data} requests would add.
(P4) Every $(s,\xi)$ cell of \tabref{tab:model} was reproduced to $10^{-3}$ before any check was run (\chkref{C1}--\chkref{C10}: \repofile{hh_clt_diagnostics.py};
(P5) \chkref{C2} refit, \chkref{C11}, \chkref{C12} and the weighted decay: \repofile{hh_owed.py}, which asserts the match to $10^{-9}$;
(P6) \chkref{C2} on exact inputs: \repofile{hh_dlm_t_exact.py};
(P7) \chkref{C5} public-data step: \repofile{hh_la_variance.py}).
(P8) Write $\hat\delta_s(\xi)$ for the site estimate and $\mathcal X=\{\text{none},\text{ty},\text{loo}\}$.
(P9) \textbf{Notation.} A quantity reported over the regional terms is an ordered triple indexed by $\mathcal X$ in that order, $a(\mathcal X)=(a_{\text{none}},a_{\text{ty}},a_{\text{loo}})$; standard errors follow as a second triple, $\mathrm{se}(\mathcal X)$.
(P10) Any other index set is declared where it is used (\chkref{C9} indexes by the month left out).
(P11) A model cell is written $\frac s\xi$, as in og/none; the slash is a cell label, never a quotient.\end{defn}
```

## L260 [prose] 157 words -- Proposition (sign coincidence)
banned: none

```tex
\lead{Who the residents are.} Hudson Hill and Woodville---about 1{,}600 people in 4.4~mi$^2$, 97\% people of colour, 75.5\% below the federal poverty line, ringed by seventeen industrial facilities when Harambee House led EPA's CARE collaborative there (2004 EJ~CPS grant, 2007 CARE Level~I) \cite{epa_care2007}---are the people who bear $\ell_{\mathrm R}$, and Harambee House (Kiswahili \emph{harambee}, ``all pull together''), the Black-led Savannah organisation whose pillars are environmental justice, civic engagement and leadership development, is the institution whose monitoring network is the community half of this study's data \cite{hh_site,rca2025}. Because the redlining and zoning lineage of the corridor is treated in a companion review, it enters here through two quantities only, who bears $\ell_{\mathrm R}$ and where the receptors stand (Fig.~\ref{fig:map}); and because the pattern is the documented one for U.S. port and freight neighbourhoods---diesel truck traffic concentrated in low-income communities of colour beside terminals \cite{houston2008,hricko2008}, siting that follows historical redlining grades \cite{lane2022,mohai2015,bullard1990,ucc1987,ucc2007}, residents' knowledge treated as anecdote until it is instrumented \cite{corburn2005,ottinger2010}---the instrumentation is the point of the study and not its apparatus.
```

scaffold:
```tex
(P1) \lead{Who the residents are.} Hudson Hill and Woodville---about 1{,}600 people in 4.4~mi$^2$, 97\% people of colour, 75.5\% below the federal poverty line, ringed by seventeen industrial facilities when Harambee House led EPA's CARE collaborative there (2004 EJ~CPS grant, 2007 CARE Level~I) \cite{epa_care2007}---are the people who bear $\ell_{\mathrm R}$, and Harambee House (Kiswahili \emph{harambee}, ``all pull together''), the Black-led Savannah organisation whose pillars are environmental justice, civic engagement and leadership development, is the institution whose monitoring network is the community half of this study's data \cite{hh_site,rca2025}.
(P2) $\Leftarrow$ the redlining and zoning lineage of the corridor is treated in a companion review, it enters here through two quantities only, who bears $\ell_{\mathrm R}$ and where the receptors stand (Fig.~\ref{fig:map}); and $\Leftarrow$ the pattern is the documented one for U.S. port and freight neighbourhoods---diesel truck traffic concentrated in low-income communities of colour beside terminals \cite{houston2008,hricko2008}, siting that follows historical redlining grades \cite{lane2022,mohai2015,bullard1990,ucc1987,ucc2007}, residents' knowledge treated as anecdote until it is instrumented \cite{corburn2005,ottinger2010}---the instrumentation is the point of the study and not its apparatus.
```

## L1200 [caption] 156 words -- Network flow and freight dose
banned: none

```tex
\begin{table*}[t]\centering\footnotesize\caption{Heavy-vehicle (FHWA 8--13) dose by season from the Drakewell daily files (\repofile{hh_tada_dose.py}; \repofile{met/tada_heavy_window_v1.csv}, \repofile{met/tada_heavy_yoy_v1.csv}, \repofile{met/tada_class_share_v1.csv}). Weekday heavy count per day in the three comparison summers (15~Jul--31~Aug) at every station with post26 coverage, weekly-block bootstrap intervals for the two design windows, the ratio of each later summer to 2024, and the ratio of winter 2025--26 (Dec--Feb) to winter 2024--25; the rank of each contrast among pre-opening blocks is \tabref{tab:blockdesign} (\repofile{hh_tada_season.py}; \repofile{met/tada_heavy_season_v1.csv}). \takeaway{ctrl25 is a high-dose summer on Louisville and a low one on Brampton, so the two arterials bracket the control window; among thirteen non-camera stations only US~17 and Brampton Road fall below $0.85$ of the prior winter; of the three counted roads inside every Garden City wedge, Brampton Road alone shows the deficit, and it vanishes by July--October 2026, which is the no-step outcome of \tabref{tab:tadawin}.} \tabback{sec:s82}{8.2\ Network flow and freight dose}}\label{tab:heavydose}
```

scaffold:
```tex
(P1) \begin{table*}[t]\centering\footnotesize\caption{Heavy-vehicle (FHWA 8--13) dose by season from the Drakewell daily files (\repofile{hh_tada_dose.py};
(P2) \repofile{met/tada_heavy_window_v1.csv}, \repofile{met/tada_heavy_yoy_v1.csv}, \repofile{met/tada_class_share_v1.csv}).
(P3) Weekday heavy count per day in the three comparison summers (15~Jul--31~Aug) at every station with post26 coverage, weekly-block bootstrap intervals for the two design windows, the ratio of each later summer to 2024, and the ratio of winter 2025--26 (Dec--Feb) to winter 2024--25; the rank of each contrast among pre-opening blocks is \tabref{tab:blockdesign} (\repofile{hh_tada_season.py};
(P4) \repofile{met/tada_heavy_season_v1.csv}).
(P5) \takeaway{ctrl25 is a high-dose summer on Louisville and a low one on Brampton, $\Rightarrow$ the two arterials bracket the control window; among thirteen non-camera stations only US~17 and Brampton Road fall below $0.85$ of the prior winter; of the three counted roads inside every Garden City wedge, Brampton Road alone shows the deficit, and it vanishes by July--October 2026, which is the no-step outcome of \tabref{tab:tadawin}.} \tabback{sec:s82}{8.2\ Network flow $\wedge$ freight dose}}\label{tab:heavydose}
```

## L1308 [prose] 151 words -- Receptor measurement and calibration
banned: none

```tex
Two identification hazards are tested here. The first is that the decrement is an artefact of the correction basis; \tabref{tab:basis} shows the og interval on the corrected basis still excludes zero, so the sign is invariant to the basis while the magnitude is not, and the uneven corrected-to-raw ratio is stated rather than averaged over. The second is that the decrement is a sensor property; the T640, a regulatory instrument one kilometre from hh that needs no correction, reproduces the sign. The qualification is identification, not measurement: the bearing from 1002 to the terminal admits few port$\times$post hours, and the placebo-date test (\secref{sec:s85}{\S8.5 Bayesian attribution}) returns interactions of both signs. $\therefore$ the FEM corroborates that the port-sector hours of 2026 differ from those of 2025; it does not date the difference to $\tau$. The corrected-series rows were computed on the unaligned wind of the earlier join and are retained as computed, because the alignment moved og by at most $0.10$.
```

scaffold:
```tex
(P1) Two identification hazards are tested here.
(P2) The first is that the decrement is an artefact of the correction basis;
(P3) \tabref{tab:basis} shows the og interval on the corrected basis still excludes zero, $\Rightarrow$ the sign is invariant to the basis $\wedge$ (contrast) the magnitude is not, and the uneven corrected-to-raw ratio is stated rather than averaged over.
(P4) The second is that the decrement is a sensor property; the T640, a regulatory instrument one kilometre from hh that needs no correction, reproduces the sign.
(P5) The qualification is identification, not measurement: the bearing from 1002 to the terminal admits few port$\times$post hours, and the placebo-date test (\secref{sec:s85}{\S8.5 Bayesian attribution}) returns interactions of both signs.
(P6) $\therefore$ the FEM corroborates that the port-sector hours of 2026 differ from those of 2025; it does not date the difference to $\tau$.
(P7) The corrected-series rows were computed on the unaligned wind of the earlier join and are retained as computed, $\Leftarrow$ the alignment moved og by at most $0.10$.
```

## L1339 [caption] 149 words -- Receptor measurement and calibration
banned: none

```tex
\begin{table*}[tp]\centering\footnotesize\caption{Placing the SO$_2$ episode at AQS 1002 (\repofile{hh_so2_episode_sector.py}, \repofile{hh_so2_offset.py}; \repofile{met/so2_episode_class_v1.csv}, \repofile{met/so2_offset_monthly_v1.csv}, \repofile{met/so2_bearing10_v1.csv}). Upper block: share of hours at or above the 2~ppb limit by wind class, quiet months before against the episode, with the day-block bootstrap interval of the difference; the second monitor and the analyser floor $p_{05}$ follow. Lower block: hours at or above $10$~ppb by $10^\circ$ bearing bin, which no zero drift can produce. \takeaway{Every class rises and the second monitor does not, so the rise is in-situ; the floor sits at the limit when the share peaks, so the share statistic is a calibration record; the exceedances sit at $5$--$45^\circ$ in quiet and episode months alike and vanish from 2025-10, so one north-north-east source was present through 2025-09 and is reduced by an order of magnitude after (\tabref{tab:so2nwr}).} \tabback{sec:next}{9\ Outstanding Requests and Clocks}}\label{tab:so2place}
```

scaffold:
```tex
(P1) \begin{table*}[tp]\centering\footnotesize\caption{Placing the $\Rightarrow$$_2$ episode at AQS 1002 (\repofile{hh_so2_episode_sector.py}, \repofile{hh_so2_offset.py};
(P2) \repofile{met/so2_episode_class_v1.csv}, \repofile{met/so2_offset_monthly_v1.csv}, \repofile{met/so2_bearing10_v1.csv}).
(P3) Upper block: share of hours at or above the 2~ppb limit by wind class, quiet months before against the episode, with the day-block bootstrap interval of the difference; the second monitor and the analyser floor $p_{05}$ follow.
(P4) Lower block: hours at or above $10$~ppb by $10^\circ$ bearing bin, which no zero drift can produce.
(P5) \takeaway{Every class rises and the second monitor does not, $\Rightarrow$ the rise is in-situ; the floor sits at the limit when the share peaks, $\Rightarrow$ the share statistic is a calibration record; the exceedances sit at $5$--$45^\circ$ in quiet and episode months alike and vanish from 2025-10, $\Rightarrow$ one north-north-east source was present through 2025-09 and is reduced by an order of magnitude after (\tabref{tab:so2nwr}).} \tabback{sec:next}{9\ Outstanding Requests and Clocks}}\label{tab:so2place}
```

## L1349 [caption] 147 words -- Receptor measurement and calibration
banned: none

```tex
\begin{table*}[t]\centering\footnotesize\caption{Kernel-regression apportionment of SO$_2$ at AQS 1002 by period (\repofile{hh_so2_nwr.py}; \repofile{met/so2_nwr_sector_v1.csv}), after \cite{henry2009}: the monthly floor $p_{05}$ is subtracted, the $30^\circ$ sector centred on each degree receives $S(\Theta)$ in ppb and as a share of the period mean $\bar C$, the eq.~11 standard deviation stands beside the day-block bootstrap, and $z$ is the peak minus the background sector over their joint standard deviation (eq.~12). Lower block: the raw record of monitor 0021 by the same regimes (\repofile{met/so2_episode_0021_v1.csv}). \takeaway{One peak, at $17$--$21^\circ$ in every period, within one kernel width of itself; it holds half of $\bar C$ while the source is on and a sixth after, and $S$ at the peak falls twelve-fold where the rest of the rose falls two-fold; the two uncertainty formulas agree within a factor of $1.3$; the fall of monitor 0021 is a re-zero dated 2025-06 (\tabref{tab:so2method}), so the stop is dated and attributed to the emission side.} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}}\label{tab:so2nwr}
```

scaffold:
```tex
(P1) \begin{table*}[t]\centering\footnotesize\caption{Kernel-regression apportionment of $\Rightarrow$$_2$ at AQS 1002 by period (\repofile{hh_so2_nwr.py};
(P2) \repofile{met/so2_nwr_sector_v1.csv}), after \cite{henry2009}: the monthly floor $p_{05}$ is subtracted, the $30^\circ$ sector centred on each degree receives $S(\Theta)$ in ppb and as a share of the period mean $\bar C$, the eq.~11 standard deviation stands beside the day-block bootstrap, and $z$ is the peak minus the background sector over their joint standard deviation (eq.~12).
(P3) Lower block: the raw record of monitor 0021 by the same regimes (\repofile{met/so2_episode_0021_v1.csv}).
(P4) \takeaway{One peak, at $17$--$21^\circ$ in every period, within one kernel width of itself; it holds half of $\bar C$ $\wedge$ (contrast) the source is on and a sixth after, and $S$ at the peak falls twelve-fold where the rest of the rose falls two-fold; the two uncertainty formulas agree within a factor of $1.3$; the fall of monitor 0021 is a re-zero dated 2025-06 (\tabref{tab:so2method}), $\Rightarrow$ the stop is dated and attributed to the emission side.} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}}\label{tab:so2nwr}
```

## L1483 [prose] 147 words -- Unified assignment--dispersion model
banned: none

```tex
Writing the layers as one density changes what the data can do, not what they have done. Each posterior reported in \secref{sec:model}{\S7 Model Results} is a marginal of this model under the restriction that the route layer is fixed at the counted roads, and the Pigeonholes line is the formal statement of \tabref{tab:attrib}: a counted-volume fall, an emission-factor fall and an external source are three terms of one equation, and the data in hand bound the first, leave the second unidentified and date the third. A fleet-composition account of the deficit is therefore a hypothesis the model can hold, not a finding it has produced; it becomes a finding only when a classifier that is stable across $\tau$ or a route sample enters the second layer. $\therefore$ the sequence of \secref{sec:estimand}{\S2 Estimand}--\secref{sec:model}{\S7 Model Results} is the estimation of this model's identified marginals, and \secref{sec:next}{\S9 Pending Data} is the list of its unidentified ones.
```

scaffold:
```tex
(P1) Writing the layers as one density changes what the data can do, not what they have done.
(P2) Each posterior reported in \secref{sec:model}{\S7 Model Results} is a marginal of this model under the restriction that the route layer is fixed at the counted roads, and the Pigeonholes line is the formal statement of \tabref{tab:attrib}: a counted-volume fall, an emission-factor fall and an external source are three terms of one equation, and the data in hand bound the first, leave the second unidentified and date the third.
(P3) A fleet-composition account of the deficit is $\Rightarrow$ a hypothesis the model can hold, not a finding it has produced; it becomes a finding only when a classifier that is stable across $\tau$ or a route sample enters the second layer.
(P4) $\therefore$ the sequence of \secref{sec:estimand}{\S2 Estimand}--\secref{sec:model}{\S7 Model Results} is the estimation of this model's identified marginals, and \secref{sec:next}{\S9 Pending Data} is the list of its unidentified ones.
```

## L714 [prose] 147 words -- Carrier gain: route choice, assignment, cycle; determined up to $(\Delta t,\Delta\sigma)$
banned: none

```tex
{\textsc{Fail} as stated, since the comparison set is not seasonally neutral. Two hypotheses are consistent with $O$ and the data cannot separate them: (a) the season-matched contrast is the right one and \tabref{tab:model} understates the drop by $0.3$--$0.8$; (b) the summer port increment varies by about that much between years for reasons outside the lookup, and 2025 versus 2026 is one draw from that variation. With one prior summer, (a) and (b) are observationally equivalent. The reported range for og is therefore $[-1.3,-0.6]$ under $\xi\ne0$. The public-data step of \tabref{tab:remedies} has been run (\secref{sec:exact}{\S7.5 Local computations completed after the checks}, \tabref{tab:lavar}): across 2018--2025 the L\&A summer port-sector increment has sd $1.01$~$\mu$g\,m$^{-3}$, which contains the $0.3$--$1.5$ gap, so the reference record does not choose between (a) and (b). The width is the quantity a second summer or a gate-count series would shrink. This is the first of the three conditions stipulated in \secref{sec:purpose}{\S0}: the observation grid is large, and it still cannot tell which summer was typical.}
```

scaffold:
```tex
(P1) {\textsc{Fail} as stated, $\Leftarrow$ the comparison set is not seasonally neutral.
(P2) Two hypotheses are consistent with $O$ and the data cannot separate them: (a) the season-matched contrast is the right one and \tabref{tab:model} understates the drop by $0.3$--$0.8$;
(P3) (b) the summer port increment varies by about that much between years for reasons outside the lookup, and 2025 versus 2026 is one draw from that variation.
(P4) With one prior summer, (a) and (b) are observationally equivalent.
(P5) The reported range for og is $\Rightarrow$ $[-1.3,-0.6]$ under $\xi\ne0$.
(P6) The public-data step of \tabref{tab:remedies} has been run (\secref{sec:exact}{\S7.5 Local computations completed after the checks}, \tabref{tab:lavar}): across 2018--2025 the L\&A summer port-sector increment has sd $1.01$~$\mu$g\,m$^{-3}$, which contains the $0.3$--$1.5$ gap, $\Rightarrow$ the reference record does not choose between (a) and (b).
(P7) The width is the quantity a second summer or a gate-count series would shrink.
(P8) This is the first of the three conditions stipulated in \secref{sec:purpose}{\S0}: the observation grid is large, and it still cannot tell which summer was typical.}
```

## L342 [caption] 146 words -- Carrier gain: route choice, assignment, cycle; determined up to $(\Delta t,\Delta\sigma)$
banned: none

```tex
\caption{Study geography on Esri World Imagery with the Esri transportation reference layer (\repofile{hh_map.py}). The imagery is veiled 38\% white because its mean luminance is 0.09 and every palette hue contrasts below 2:1 against it; after the veil, indigo and rust marks reach 2.6--4.4:1 and wear white casings, corridor lines use a lighter orchid with an ink casing, and every label is ink on an opaque white box (17:1). Shown: Garden City Terminal and Gate~3; the Brampton Road Connector (OSM way when available, otherwise the dashed approximate alignment); the three Harambee House receptors with their port-sector wedges (indigo); ty background (sage); the \sat{TEMPO} NO$_2$ excess field; rust arrows for the dominant PM$_{2.5}$ anomaly direction (\tabref{tab:rose}). Hatched grey marks what the pending requests supply: truck-hours $H_{r,t}$ on the corridors and the gate series at $P$. \takeaway{Colour marks observed variables. Hatched layers require GDOT classification counts or GPA gate records.} \tabback{sec:setup}{1\ Universe, Predicates, State}}\label{fig:map}\end{figure*}
```

scaffold:
```tex
(P1) \caption{Study geography on Esri World Imagery with the Esri transportation reference layer (\repofile{hh_map.py}).
(P2) The imagery is veiled 38\% white $\Leftarrow$ its mean luminance is 0.09 and every palette hue contrasts below 2:1 against it; after the veil, indigo and rust marks reach 2.6--4.4:1 and wear white casings, corridor lines use a lighter orchid with an ink casing, and every label is ink on an opaque white box (17:1).
(P3) Shown: Garden City Terminal and Gate~3; the Brampton Road Connector (OSM way when available, otherwise the dashed approximate alignment); the three Harambee House receptors with their port-sector wedges (indigo); ty background (sage); the \sat{TEMPO} NO$_2$ excess field; rust arrows for the dominant PM$_{2.5}$ anomaly direction (\tabref{tab:rose}).
(P4) Hatched grey marks what the pending requests supply: truck-hours $H_{r,t}$ on the corridors and the gate series at $P$.
(P5) \takeaway{Colour marks observed variables.
(P6) Hatched layers require GDOT classification counts or GPA gate records.} \tabback{sec:setup}{1\ Universe, Predicates, State}}\label{fig:map}\end{figure*}
```

## L1920 [caption] 146 words -- Dated changes before $\tau$: pre-history, trend, autumn 2025, and the lay-berth hypothesis
banned: none

```tex
\begin{table}[tp]\centering\footnotesize\caption{TADA station list against the three windows: the 20 stations live on opening day, by tier. cosit with leading zeros dropped; C = vehicle class reported, V = volume only, W = WIM; days covered in ctrl25, pre26 and post26 (79 each); years of record before 2026-07-15; count of June--September blocks 2018--2025 with $\ge100$ days (sum.). Nine further stations (I-16 at SR~307, I-516 Gwinnett--Augusta and three more on I-16 and I-516, I-95 MP~102, Islands Expy, I-95 Welcome Center, I-16 ramp to SR~404 Spur) ended between 2017 and 2025 and serve as historical baseline only. \takeaway{Every core station reports class and all three windows; the Brampton Road station itself has 18.5 years of baseline, so the truck-count dose and its summer-to-summer variance are both measurable from this list once the counts are released. The days column is from the listed end-dates; the extract-measured days (\tabref{tab:tadawin}, \repofile{met/tada_extract_coverage_v1.csv}) differ at six stations.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}}\label{tab:tada}
```

scaffold:
```tex
(P1) \begin{table}[tp]\centering\footnotesize\caption{TADA station list against the three windows: the 20 stations live on opening day, by tier. cosit with leading zeros dropped;
(P2) C = vehicle class reported, V = volume only, W = WIM; days covered in ctrl25, pre26 and post26 (79 each); years of record before 2026-07-15; count of June--September blocks 2018--2025 with $\ge100$ days (sum.).
(P3) Nine further stations (I-16 at SR~307, I-516 Gwinnett--Augusta and three more on I-16 and I-516, I-95 MP~102, Islands Expy, I-95 Welcome Center, I-16 ramp to SR~404 Spur) ended between 2017 and 2025 and serve as historical baseline only.
(P4) \takeaway{Every core station reports class and all three windows; the Brampton Road station itself has 18.5 years of baseline, $\Rightarrow$ the truck-count dose and its summer-to-summer variance are both measurable from this list once the counts are released.
(P5) The days column is from the listed end-dates; the extract-measured days (\tabref{tab:tadawin}, \repofile{met/tada_extract_coverage_v1.csv}) differ at six stations.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}}\label{tab:tada}
```

## L1861 [caption] 142 words -- Dated changes before $\tau$: pre-history, trend, autumn 2025, and the lay-berth hypothesis
banned: none

```tex
\caption{(a) Monthly port-sector excess at L\&A on the daily T640 basis, November 2017 to August 2026, with December--February months in teal and the twelve-month centred mean in rust; the dashed vertical is the Ocean Terminal lay berth of 11~September 2025 and the dotted one is $\tau$ (\repofile{met/port_sector_trend_monthly_v1.csv}). (b) The same series folded on calendar month, 2017--2025 in grey and 2026 in rust. (c) SO$_2$ at AQS 1002 by month: the 99th percentile of hourly values (rust, left axis) and the share of hours at or above the 2~ppb detection limit (dashed indigo, right axis) (\repofile{met/so2_monthly_v1.csv}). \judgement{$\mathrm H_0$: the 2026 T640 months lie inside their own 2017--2026 envelope. Not rejected: every 2026 point in (b) sits within the grey band. The SO$_2$ plume tail in (c) falls from its September 2025 peak to the detection limit and stays there, which is the one series that changes in autumn 2025.} \tabback{sec:s822}{8.2.2\ Vessel calls against the SO$_2$ record}}\label{fig:porttrend}\end{figure*}
```

scaffold:
```tex
(P1) \caption{(a) Monthly port-sector excess at L\&A on the daily T640 basis, November 2017 to August 2026, with December--February months in teal and the twelve-month centred mean in rust; the dashed vertical is the Ocean Terminal lay berth of 11~September 2025 $\wedge$ the dotted one is $\tau$ (\repofile{met/port_sector_trend_monthly_v1.csv}).
(P2) (b) The same series folded on calendar month, 2017--2025 in grey and 2026 in rust.
(P3) (c) $\Rightarrow$$_2$ at AQS 1002 by month: the 99th percentile of hourly values (rust, left axis) and the share of hours at or above the 2~ppb detection limit (dashed indigo, right axis) (\repofile{met/so2_monthly_v1.csv}).
(P4) \judgement{$\mathrm H_0$: the 2026 T640 months lie inside their own 2017--2026 envelope.
(P5) Not rejected: every 2026 point in (b) sits within the grey band.
(P6) The $\Rightarrow$$_2$ plume tail in (c) falls from its September 2025 peak to the detection limit and stays there, which is the one series that changes in autumn 2025.} \tabback{sec:s822}{8.2.2\ Vessel calls against the $\Rightarrow$$_2$ record}}\label{fig:porttrend}\end{figure*}
```

## L1859 [caption] 141 words -- Dated changes before $\tau$: pre-history, trend, autumn 2025, and the lay-berth hypothesis
banned: none

```tex
\caption{The port$\times$post interaction at every first-of-month placebo opening date from August 2024 to April 2026, fitted on pre-opening data under calendar-month ($\gamma^{\mathrm{cm}}$, solid) and year-month ($\gamma^{\mathrm{ym}}$, dashed) time effects, with the true date 2026-07-15 as the filled and open markers at the right (\repofile{met/hh_placebo_grid_v1.csv}, \repofile{met/hh_model_ym_v1.csv}). hh's grid stops at August 2025 because the sensor has no observations between September 2025 and June 2026. \judgement{$\mathrm H_0$: the true date stands out from the placebo ones. At the T640 the whole curve lies below zero from September 2024 to February 2026 and the true date is its low end, not a spike; at og the curve sits on zero until autumn 2025 and dips to about $-0.5$ from October 2025 to February 2026; at wv it is positive throughout. Not rejected in the form that would date the difference to $\tau$; the T640 rank of 1 is the end of a trend.} \tabback{sec:s85}{8.5\ Bayesian attribution}}\label{fig:placebogrid}\end{figure*}
```

scaffold:
```tex
(P1) \caption{The port$\times$post interaction at every first-of-month placebo opening date from August 2024 to April 2026, fitted on pre-opening data under calendar-month ($\gamma^{\mathrm{cm}}$, solid) and year-month ($\gamma^{\mathrm{ym}}$, dashed) time effects, with the true date 2026-07-15 as the filled and open markers at the right (\repofile{met/hh_placebo_grid_v1.csv}, \repofile{met/hh_model_ym_v1.csv}). hh's grid stops at August 2025 $\Leftarrow$ the sensor has no observations between September 2025 and June 2026.
(P2) \judgement{$\mathrm H_0$: the true date stands out from the placebo ones.
(P3) At the T640 the whole curve lies below zero from September 2024 to February 2026 and the true date is its low end, not a spike; at og the curve sits on zero until autumn 2025 and dips to about $-0.5$ from October 2025 to February 2026; at wv it is positive throughout.
(P4) Not rejected in the form that would date the difference to $\tau$; the T640 rank of 1 is the end of a trend.} \tabback{sec:s85}{8.5\ Bayesian attribution}}\label{fig:placebogrid}\end{figure*}
```

## L970 [dl] 141 words -- Finite-line dilution weight $w$ of the counted roads
banned: none

```tex
\dl{\textsc{Status} (two runs of 2026-10-16, 17{,}218~h, 3-day blocks, $B=300$; weight v0.2 with meander, Fig.~\ref{fig:dosecone}). Let $T_1',T_2'$ be the dose slope and the high-$w$ minus low-$w$ contrast after excess, $\tilde X$ and $H$ are residualised on $\log U$ and class, the contrast formed within wind-speed terciles (METHOD\_NOTES DO~\S4). Port-free cells: wv--Louisville $T_1'=-0.051\,[-0.092,-0.004]$, $T_2'=0.07\,[-0.18,0.32]$ (unadjusted $T_2=0.34\,[0.13,0.57]$); hh--Louisville $T_1'=0.031\,[-0.061,0.123]$, $T_2'=0.39\,[-0.14,0.82]$. Both \textsc{none}: the refutation stands, and the one contrast that had excluded zero collapses once wind speed is held fixed, which is the confound signature predicted before the run. Routed cells: wv--Brampton falls from \textsc{timing-only} to \textsc{none} ($T_1'=0.058\,[-0.022,0.134]$); wv--I-516 keeps \textsc{timing-only} at the edge ($T_1'=0.110\,[0.001,0.224]$); og keeps \textsc{timing-only} at both routes; hh--I-516 shows a negative contrast ($T_2'=-0.38\,[-0.63,-0.12]$), the sign a plume cannot produce. Judgement: $\neg(T_1'>0\wedge T_2'>0)$ at every port-free cell $\Rightarrow$ the counted-road dose does not reach the receptors as dispersion; a shared daily rhythm remains at og and, at the edge of the interval, at wv--I-516.}{\repofile{traffic_dose_stdout_v2.txt}; \repofile{met/hh_traffic_dose_verdict_v2.csv}\dqed}
```

scaffold:
```tex
(P1) \dl{\textsc{Status} (two runs of 2026-10-16, 17{,}218~h, 3-day blocks, $B=300$; weight v0.2 with meander, Fig.~\ref{fig:dosecone}).
(P2) Let $T_1',T_2'$ be the dose slope and the high-$w$ minus low-$w$ contrast after excess, $\tilde X$ and $H$ are residualised on $\log U$ and class, the contrast formed within wind-speed terciles (METHOD\_NOTES DO~\S4).
(P3) Port-free cells: wv--Louisville $T_1'=-0.051\,[-0.092,-0.004]$, $T_2'=0.07\,[-0.18,0.32]$ (unadjusted $T_2=0.34\,[0.13,0.57]$); hh--Louisville $T_1'=0.031\,[-0.061,0.123]$, $T_2'=0.39\,[-0.14,0.82]$.
(P4) Both \textsc{none}: the refutation stands, and the one contrast that had excluded zero collapses once wind speed is held fixed, which is the confound signature predicted before the run.
(P5) Routed cells: wv--Brampton falls from \textsc{timing-only} to \textsc{none} ($T_1'=0.058\,[-0.022,0.134]$); wv--I-516 keeps \textsc{timing-only} at the edge ($T_1'=0.110\,[0.001,0.224]$); og keeps \textsc{timing-only} at both routes; hh--I-516 shows a negative contrast ($T_2'=-0.38\,[-0.63,-0.12]$), the sign a plume cannot produce.
(P6) Judgement: $\neg(T_1'>0\wedge T_2'>0)$ at every port-free cell $\Rightarrow$ the counted-road dose does not reach the receptors as dispersion; a shared daily rhythm remains at og and, at the edge of the interval, at wv--I-516.}{\repofile{traffic_dose_stdout_v2.txt};
(P7) \repofile{met/hh_traffic_dose_verdict_v2.csv}\dqed}
```

