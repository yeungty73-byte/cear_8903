## L642 fig:ladder [figure] file= words=71 score=-1
missing: object,rule,status | banned: say | private: CR1

```tex
Left: $\est{\delta_s}$ with CR1 (thick) and Driscoll--Kraay (thin) 95\% intervals. Centre: the NO$_2$ analogue. Right: the admissible statements; indigo supported now, orchid suggested, hatched grey open until GDOT counts and GPA gate series arrive (\tabref{tab:pending}). \takeaway{Four statements are supported now, two are suggested, and the two that connect residents to carriers (\stmtref{S4}, \stmtref{S6}) wait on traffic data; the figure is the advocacy boundary drawn explicitly.} \tabback{sec:admissible}{8\ What the Evidence Lets Us Say}
```

## L546 tab:model [table] file= words=211 score=-1
missing: object,rule,status | banned: none | private: CR1

```tex
\textbf{Result.} $\est{\delta_s}$ ($\mu$g\,m$^{-3}$), 95\% CR1 interval, regional loading $\phi_s$, $R^2$, on the two-year join (PurpleAir 2024-06 to 2026-10; \repofile{hh_hourly_join.py} v4; \repofile{hh_model_v2.csv}). The wind is aligned to the PM hour (the KSAV record labels the end of each hour and is shifted back one hour; \repofile{met/wind_audit_lag_v1.csv}); the local correction $\xi=$ loo is now fitted on og rather than hh (see the remark `Receptor health'). Against the thirteen-month table of the thirteen-month design, the og row without a regional term moves from $-1.30$ to $-0.85$ and its interval now covers zero, while the ty and loo rows keep their sign ($-0.66\pm0.27$ reproduces \repofile{met/hh_model_ym_v1.csv} exactly); wv and hh remain uninformative. Rows marked $\dagger$ include a selection term: the share of missing hours differs between the port and other sectors in the window (\repofile{met/hh_missing_by_sector_v1.csv}; hh 0.79 vs 0.66 in ctrl25 and 0.31 vs 0.17 in post26), and they are reported, not interpreted. The FEM rows are those of the thirteen-month design and are restated once \repofile{met/aqs_fem_vs_receptors_v1.csv} enters the design. \takeaway{On two years of pre-period, og lies below zero under the ty and loo terms and not under none; wv and hh are uninformative; hh's rows are selected by missingness.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L355 fig:map [figure] file= words=149 score=0
missing: object,rule,status | banned: none | private: none

```tex
Study geography on Esri World Imagery with the Esri transportation reference layer (\repofile{hh_map.py}). The imagery is veiled 38\% white because its mean luminance is 0.09 and every palette hue contrasts below 2:1 against it; after the veil, indigo and rust marks reach 2.6--4.4:1 and wear white casings, corridor lines use a lighter orchid with an ink casing, and every label is ink on an opaque white box (17:1). Shown: Garden City Terminal and Gate~3; the Brampton Road Connector (OSM way when available, otherwise the dashed approximate alignment); the three Harambee House receptors with their port-sector wedges (indigo); ty background (sage); the \sat{TEMPO} NO$_2$ excess field; rust arrows for the dominant PM$_{2.5}$ anomaly direction (\tabref{tab:rose}). Hatched grey marks what the pending requests supply: truck-hours $H_{r,t}$ on the corridors and the gate series at $P$. \takeaway{Colour marks observed variables. Hatched layers require GDOT classification counts or GPA gate records.} \tabback{sec:setup}{1\ Universe, Predicates, State}
```

## L473 fig:field [figure] file= words=188 score=0
missing: object,rule,status | banned: none | private: none

```tex
\sat{TEMPO} source--receptor field around $P$ on the veiled imagery (left), $\Delta^P_c$ against distance with the fitted e-folding lengths (centre), and the near--far test (right). The test: a true point source lifts the near mean ($d\le6$~km) above the far mean ($15$--$25$~km); on a synthetic 6-km plume the estimator returns near$-$far $=0.96$. At the terminal near equals far ($0.70$ vs $0.69$); at the eight placebo points near lies within $0.2$ of zero and far is $0.4$--$0.9$. The excess therefore belongs to the whole corridor and the gate is not singled out (\stmtref{S10}). Fit diagnostics (centre): unweighted nonlinear least squares on 396 cells; the exponential explains $R^2=0.02$--$0.06$ of between-cell variance, residual sd falls from $0.48$ (1--6 km) to $0.24$ (20--25 km) with Spearman$(|e|,d)=-0.22$ to $-0.30$, residual skew $-0.3$ to $-0.6$. The lines are descriptive e-folding scales with Jacobian standard errors; weighting cells by $\sqrt{\text{scan count}}$ lengthens the ctrl25 and post26 $L$ to $57$~km and leaves the all-window $L$ at $111$~km and leaves near$-$far within $0.12$ of zero (\secref{sec:exact}{\S7.5 Local computations completed after the checks}). \takeaway{TEMPO does not resolve a gate-local point source. The NNW corridor conveys the excess. Measures that shorten truck time along that corridor address the observed geometry.} \tabback{sec:st}{5\ Anomaly Field, Separability, Advection, TEMPO Field}
```

## L601 fig:dlm [figure] file= words=124 score=0
missing: object,rule,status | banned: none | private: none

```tex
Smoothed $\delta_d$ by week after opening, three regional terms $\xi\in\{0,a_{\mathsf{ty}},a_{\mathsf{loo}}\}$; band $\pm1$~se for $\xi=a_{\mathsf{ty}}$; the grey bar marks where a gate-count or connector-use series would replace calendar time by adoption share (\repofile{hh_dlm_t_exact.py}; \repofile{hh_dlm_t_exact_v1.csv}). \judgement{$\mathrm H_0$: $\delta_d$ ramps over $\ge2$ weeks, i.e.\ $q^{\frac12}>0$ in \eqnref{eq:dlm}. Observed: under the Gaussian law og falls over four weeks and wv is flat once $\xi\neq0$; under $t_\nu$, $\nu\in\{3,4,6\}$, both are flat (\tabref{tab:tdlmexact}); the marginal likelihood is flat in $q$ at og and selects $\nu=\infty$ (\tabref{tab:nusel}). $\neg\mathrm H_0$ on the selected law: the figure records the Gaussian fit on which \stmtref{S11} rested, and \modref{M4} is the ground on which it is withdrawn. Object: the time path of $\delta_d$. Diagnostic: $q^{\frac12}$, $\hat\nu$. Status: \stmtref{S11} withdrawn; \stmtref{S9} unchanged, the flat level lying within one se of the step.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L627 tab:hac [table] file= words=52 score=0
missing: object,rule,status | banned: none | private: CR1

```tex
\textbf{Result.} $\est{\delta_s}$ with CR1 and Driscoll--Kraay ($L=3$) standard errors and $\Prob(\delta_s<0)$ under the latter. Inflation $\le21\%$ ($\xi=0$), $\le15\%$ (ty), $\le9\%$ (loo); og stays $\ge0.98$ under every $\xi$ (Fig.~\ref{fig:ladder}). \takeaway{Allowing for day-to-day dependence inflates standard errors by at most 21\%; the og posterior probability moves from $\ge0.996$ to $\ge0.98$ and the result stands.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L704 tab:placebo [table] file= words=91 score=0
missing: object,rule,status | banned: none | private: CR1

```tex
\textbf{\chkref{C4}.} Placebo opening dates on pre-opening data only; $\est{\delta}$ (CR1 se) and port$\times$post hours. The last block is the season-matched placebo, the same eleven-week window one year earlier against all other pre-opening hours. \takeaway{Placebo estimates of $\pm0.5$--$1.2$ appear under weak regional control, and only the loo specification keeps them near zero at og. The 2025 same-season block exhibits a positive port-sector increment of $+0.3$ to $+1.5$, so the summer port signal is itself seasonal, and one prior summer cannot measure how variable it is.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L693 tab:logfit [table] file= words=55 score=0
missing: object,rule,status | banned: none | private: CR1

```tex
\textbf{\chkref{C3}.} Site model on $\log(y+3)$: $\est{\delta^{\log}_s}$, CR1 se, the percentage change $100(e^{\delta}-1)$, and the back-converted change at the post26 port-hour mean ($\mu$g\,m$^{-3}$). \takeaway{On the log scale og and wv both lose about a tenth of their port-sector PM$_{2.5}$ after opening under every regional term, and hh is null on both scales.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L735 tab:speedhet [table] file= words=45 score=0
missing: object,rule,status | banned: none | private: CR1

```tex
\textbf{\chkref{C6}.} $\est{\delta_s}$ by wind-speed class at post26 port hours, CR1 se, with hours in the last row. \takeaway{The post-opening decrement is a light-wind effect at og and wv. hh's $3$--$5$ cell is positive on 31 hours and is not interpreted.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L1357 tab:so2place [table] file= words=154 score=0
missing: object,rule,status | banned: none | private: none

```tex
Placing the SO$_2$ episode at AQS 1002 (\repofile{hh_so2_episode_sector.py}, \repofile{hh_so2_offset.py}; \repofile{met/so2_episode_class_v1.csv}, \repofile{met/so2_offset_monthly_v1.csv}, \repofile{met/so2_bearing10_v1.csv}). Upper block: share of hours at or above the 2~ppb limit by wind class, quiet months before against the episode, with the day-block bootstrap interval of the difference; the second monitor and the analyser floor $p_{05}$ follow. Lower block: hours at or above $10$~ppb by $10^\circ$ bearing bin, which no zero drift can produce. \takeaway{Every class rises and the second monitor does not, so the rise is in-situ; the floor sits at the limit when the share peaks, so the share statistic is a calibration record; the exceedances sit at $5$--$45^\circ$ in quiet and episode months alike and vanish from 2025-10, so one north-north-east source was present through 2025-09 and is reduced by an order of magnitude after (\tabref{tab:so2nwr}).} \tabback{sec:next}{9\ Outstanding Requests and Clocks}
```

## L1347 tab:health [table] file= words=134 score=0
missing: object,rule,status | banned: none | private: none

```tex
Receptor health by month (\repofile{hh_west_health.py}, \repofile{hh_east_health.py}, \repofile{hh_east_channel.py}; \repofile{met/west_sensor_health_monthly_v1.csv}, \repofile{met/east_sensor_health_summary_v1.csv}, \repofile{met/east_channel_health_monthly_v1.csv}). Raw monthly mean over the T640 at L\&A, and the ratio of the B laser channel to the A channel; the EPA screen passes a pair within $5~\mu$g\,m$^{-3}$ regardless of ratio. \takeaway{Every design receptor lies in the raw-PurpleAir-over-FEM band in every month; hh passes the screen by averaging a high channel with a low one; wv's channel ratio moves across $\tau$; Bahati fails as a flow fault in 2024-05 and Victory pins its B channel twice. $\therefore$ og is the calibration site, wv's post26 rows are re-run per channel before any change is admitted, and every east-side interaction is unidentified rather than null.} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}
```

## L1336 tab:anemo [table] file= words=130 score=0
missing: object,rule,status | banned: none | private: none

```tex
The airport anemometer (KSAV, ASOS sonic at 10~m, two-minute average at HH:53, whole knots, nothing reported between 0 and 3~kt) against the on-site RM Young 81000 at AQS 1002 (hourly vector means), aligned on the hour (\repofile{hh_wind_audit.py}; \repofile{met/wind_audit_sector_v1.csv}, \repofile{met/wind_audit_portlabel_aligned_v1.csv}, \repofile{met/wind_audit_qualifiers_v1.csv}). \takeaway{Directions agree within one sector width on 94.5\% of non-calm hours; speeds disagree by a factor that depends on the direction the wind comes from, which an obstruction produces and a gain or transfer fault cannot; the port-sector label agrees with $\kappa\ge0.71$ at every receptor; two wind inputs per hour, with the spread retained, is the practice the urban-dispersion exercises adopt when a single observed wind may not represent the incoming flow \cite[p.~289]{mensink2021}.} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}
```

## L1367 tab:so2nwr [table] file= words=155 score=0
missing: object,rule,status | banned: none | private: none

```tex
Kernel-regression apportionment of SO$_2$ at AQS 1002 by period (\repofile{hh_so2_nwr.py}; \repofile{met/so2_nwr_sector_v1.csv}), after \cite{henry2009}: the monthly floor $p_{05}$ is subtracted, the $30^\circ$ sector centred on each degree receives $S(\Theta)$ in ppb and as a share of the period mean $\bar C$, the eq.~11 standard deviation stands beside the day-block bootstrap, and $z$ is the peak minus the background sector over their joint standard deviation (eq.~12). Lower block: the raw record of monitor 0021 by the same regimes (\repofile{met/so2_episode_0021_v1.csv}). \takeaway{One peak, at $17$--$21^\circ$ in every period, within one kernel width of itself; it holds half of $\bar C$ while the source is on and a sixth after, and $S$ at the peak falls twelve-fold where the rest of the rose falls two-fold; the two uncertainty formulas agree within a factor of $1.3$; the fall of monitor 0021 is a re-zero dated 2025-06 (\tabref{tab:so2method}), so the stop is dated and attributed to the emission side.} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}
```

## L1241 tab:vesselso2 [table] file= words=187 score=0
missing: object,rule,status | banned: none | private: none

```tex
The SO$_2$ record at 1002 by regime beside the Georgia Ports Authority's activity tables (\repofile{hh_vessel_dose.py}; \repofile{met/vessel_dose_regimes_v1.csv}; \repofile{open_data/gpa/gpa_vessel_calls_fy2022_2026.csv}; \repofile{open_data/gpa/gpa_savannah_monthly_teu_2003_2026.csv}). Left: raw share of hours at or above the 2~ppb limit and the 99th percentile by regime; the same shares, recomputed after the offset correction, are in \tabref{tab:so2place}. Right: vessel calls by terminal and fiscal year, monthly TEU, and the correlation of the above-limit share with calls over 30 months. \takeaway{The episode falls in the fiscal year with the fewest Ocean Terminal calls and the floor in the year they rose; both correlations are negative; throughput is flat across both event dates. $\therefore$ the vessel count is not the dose of this series; and the null is on the regional term, not on the berth: a hotelling plume is shaped by the dock-side buildings that the Gaussian and puff models omit and the Naples CFD retains \cite[p.~310]{mensink2021}, and 1002 at $2.4$~km lies outside the building-scale domain in which that shaping is decided.} \tabback{sec:s82}{8.2\ Network flow and freight dose}
```

## L1218 tab:heavydose [table] file= words=167 score=0
missing: object,rule,status | banned: none | private: none

```tex
Heavy-vehicle (FHWA 8--13) dose by season from the Drakewell daily files (\repofile{hh_tada_dose.py}; \repofile{met/tada_heavy_window_v1.csv}, \repofile{met/tada_heavy_yoy_v1.csv}, \repofile{met/tada_class_share_v1.csv}). Weekday heavy count per day in the three comparison summers (15~Jul--31~Aug) at every station with post26 coverage, weekly-block bootstrap intervals for the two design windows, the ratio of each later summer to 2024, and the ratio of winter 2025--26 (Dec--Feb) to winter 2024--25; the rank of each contrast among pre-opening blocks is \tabref{tab:blockdesign} (\repofile{hh_tada_season.py}; \repofile{met/tada_heavy_season_v1.csv}). \takeaway{ctrl25 is a high-dose summer on Louisville and a low one on Brampton, so the two arterials bracket the control window; among thirteen non-camera stations only US~17 and Brampton Road fall below $0.85$ of the prior winter; of the three counted roads inside every Garden City wedge, Brampton Road alone shows the deficit, and it vanishes by July--October 2026, which is the no-step outcome of \tabref{tab:tadawin}.} \tabback{sec:s82}{8.2\ Network flow and freight dose}
```

## L922 tab:coincide [table] file= words=139 score=0
missing: object,rule,status | banned: none | private: none

```tex
Counted traffic against receptor excess, before any kernel: geometry of each receptor--station cell and the timing coefficient $\beta_{s,r,\ell}$ (slope of $\varepsilon_{s,t}$ on the standardised heavy count $H_{r,t-\ell}$, $\mu$g\,m$^{-3}$ per standard deviation; day-block bootstrap 95\%, $B=300$; all smoke-free, non-calm hours). Receptor coordinates are trilaterated from the station distances of \repofile{met/drakewell_station_geometry_v1.csv} (16 stations, residual $\le3$~m); port overlap is the number of degrees of the $\pm45^\circ$ upwind cone of \eqnref{eq:cone} inside the port sector $[320^\circ,020^\circ]$ (61 degrees in all). Source: \repofile{diurnal_align_stdout_v3.txt}, \repofile{met/hh_diurnal_align_v1.csv}, \repofile{met/hh_diurnal_align_cond_v1.csv}. \takeaway{Traffic and og's PM$_{2.5}$ rise and fall together hour by hour, but every station lies on og's port bearing; the two cells free of that bearing, Louisville Road seen from wv and from hh, show the coincidence only in light wind.} \tabback{sec:exact}{7.5\ Local computations completed after the checks}
```

## L1263 tab:screen [table] file= words=194 score=0
missing: object,rule,status | banned: none | private: none

```tex
The screening battery of \S5 (\tabref{tab:sep}) and \secref{sec:model}{\S7 Model Results}, applied to the two metrics Section 8 uses without having screened them (\repofile{hh_metric_screen.py}; \repofile{met/hh_metric_screen_so2_v1.csv}, \repofile{met/hh_metric_screen_counts_v1.csv}). Variance shares are sequential one-way decompositions (hour, weekday, month); $\mathrm{acf}_k$ is the residual autocorrelation after those means; the independence lag is the first $k$ with $|\mathrm{acf}_k|<0.1$; between-level share is the fraction of total variance held by the period means at each level. Counts are weekday window rows (Mon--Fri), heavy = FHWA 8--13, each direction on its own row, east before west and north before south. Spatial separability: SO$_2$ untestable at one site; counts in \repofile{met/hh_count_covdiagnostics_v2.csv} (Brampton--Louisville, ctrl25, done; three windows and two pairs pending). \takeaway{PM$_{2.5}$ aggregates to the day (\tabref{tab:sep}); SO$_2$ is a censored episode series with no clock and aggregates to the hour, organised into episodes; the heavy counts hold a third of their variance at the month on the legacy streets and almost none at the year, with an independence lag of 8--16 business days that one-week blocks under-cover (\tabref{tab:tadawin}'s posterior form integrates it).} \tabback{sec:s82}{8.2\ Network flow and freight dose}
```

## L1481 tab:attrib [table] file= words=95 score=0
missing: object,rule,status | banned: say | private: none

```tex
Five explanations of the port-sector deficit of 2026, the observation each predicts, and the observation made (\tabref{tab:model}, \tabref{tab:placebo}, Fig.~\ref{fig:placebogrid}, \tabref{tab:tadawin}, \tabref{tab:so2place}, Fig.~\ref{fig:metequiv}). \takeaway{Instrument failure and the sector mix are excluded on their own instruments; terminal operations, route relocation and the closure of the International Paper Savannah mill all predict what was seen and are not separated by any instrument in hand; the third has an identity and a date, and is the only one of the three that does.} \tabback{sec:admissible}{8\ What the Evidence Lets Us Say}
```

## L1606 tab:remedy [table] file= words=62 score=0
missing: object,rule,status | banned: say | private: none

```tex
Remedy classes documented in the environmental-justice literature, the measure of \tabref{tab:measures} each would contain, the data stream that would show compliance, and the present evidential standing. \takeaway{Four of the five classes have a compliance stream this report already measures; litigation needs a datum (the temporal-order record) the report holds but does not plead.} \tabback{sec:admissible}{8\ What the Evidence Lets Us Say}
```

## L1439 fig:so2cp [figure] file= words=121 score=0
missing: object,rule,status | banned: none | private: none

```tex
(a) Monthly $p_{99}$ of hourly SO$_2$ at 1002 (indigo, the receptor of record) and 0021 (grey, the comparator), log scale, with the 8-K shutdown window 2025-08-20 to 09-30 as the rust wash and each analyser's modal break as a dashed line in its colour. (b) Posterior over the first month of the new regime on the $p_{99}$ statistic, both analysers; the open rust marker is the share$\ge$MDL mode at 1002 (\repofile{hh_figures_v3.py}; \repofile{met/so2_cp_two_sites_v1.csv}). \judgement{Object: the date of the SO$_2$ stop. Diagnostic: the autumn peak recurs every year to 2024 and is absent after 2025-10 at 1002 and after 2025-08 at 0021; the share statistic lands on the re-zero. Status: stop $\vdash$ emission side, dated at two receptors; the hedge of \tabref{tab:so2method} is withdrawn.} \tabback{sec:s845}{\S8.4.5 Bearing by kernel regression}
```

## L1908 tab:blockdesign [table] file= words=121 score=0
missing: object,rule,status | banned: none | private: none

```tex
The \eqnref{eq:larule} block design on the truck series (\repofile{met/tada_block_design_v1.csv}): for every pre-opening start date, the ratio of a 79-day weekday class 8--13 mean to the preceding 79 days (seq.) and to the same 79 days a year earlier (year on year, y-o-y); the observed post26 ratios are placed in those distributions. $p$ = share of pre-opening blocks at or beyond the observed ratio in the direction of the claim. \takeaway{The terminal approach's year-on-year rise is outside the pre-opening experience (Grange above every one of 234 blocks, Parkway above 89\% of 482); the residential-adjacent stations sit inside it (Louisville at the 35th and 38th percentiles). The connector's signature is on the Parkway, not on Louisville Road.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}
```

## L1917 tab:tadasample [table] file= words=133 score=0
missing: object,rule,status | banned: none | private: none

```tex
TADA capture sample, 1--5 October 2026 (Thursday to Monday; after the data cut, enters no window): vehicles and FHWA class 8--13 (``heavy'') per day, heavy share, heavy per weekday and per weekend day, and the share of heavy traffic between 06:00 and 18:00 local, all-directions block (\repofile{met/tada_sample_station_summary_v1.csv}). 510129 stopped 2026-10-01 for paving and has one day; 519816 is a volume-lane station whose class columns are zero and is omitted; 510264, 510334 and 510387 returned volume pages only. \takeaway{The terminal approach bears the heavy traffic: Jimmy DeLoach 4{,}846 class 8--13 a day (37\%), Grange Road 1{,}527 (45\%), with 90\% of it between 06:00 and 18:00 and a seven-to-one weekday-to-weekend ratio. The Brampton Road station east of Main Street records 171 a day on 810 vehicles; whether it sits on the connector alignment or the legacy street is a question for the station coordinates.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}
```

## L1938 tab:tada [table] file= words=146 score=0
missing: object,rule,status | banned: none | private: none

```tex
TADA station list against the three windows: the 20 stations live on opening day, by tier. cosit with leading zeros dropped; C = vehicle class reported, V = volume only, W = WIM; days covered in ctrl25, pre26 and post26 (79 each); years of record before 2026-07-15; count of June--September blocks 2018--2025 with $\ge100$ days (sum.). Nine further stations (I-16 at SR~307, I-516 Gwinnett--Augusta and three more on I-16 and I-516, I-95 MP~102, Islands Expy, I-95 Welcome Center, I-16 ramp to SR~404 Spur) ended between 2017 and 2025 and serve as historical baseline only. \takeaway{Every core station reports class and all three windows; the Brampton Road station itself has 18.5 years of baseline, so the truck-count dose and its summer-to-summer variance are both measurable from this list once the counts are released. The days column is from the listed end-dates; the extract-measured days (\tabref{tab:tadawin}, \repofile{met/tada_extract_coverage_v1.csv}) differ at six stations.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}
```

## L1878 fig:porttrend [figure] file= words=144 score=0
missing: object,rule,status | banned: none | private: none

```tex
(a) Monthly port-sector excess at L\&A on the daily T640 basis, November 2017 to August 2026, with December--February months in teal and the twelve-month centred mean in rust; the dashed vertical is the Ocean Terminal lay berth of 11~September 2025 and the dotted one is $\tau$ (\repofile{met/port_sector_trend_monthly_v1.csv}). (b) The same series folded on calendar month, 2017--2025 in grey and 2026 in rust. (c) SO$_2$ at AQS 1002 by month: the 99th percentile of hourly values (rust, left axis) and the share of hours at or above the 2~ppb detection limit (dashed indigo, right axis) (\repofile{met/so2_monthly_v1.csv}). \judgement{$\mathrm H_0$: the 2026 T640 months lie inside their own 2017--2026 envelope. Not rejected: every 2026 point in (b) sits within the grey band. The SO$_2$ plume tail in (c) falls from its September 2025 peak to the detection limit and stays there, which is the one series that changes in autumn 2025.} \tabback{sec:s822}{8.2.2\ Vessel calls against the SO$_2$ record}
```

## L1876 fig:placebogrid [figure] file= words=145 score=0
missing: object,rule,status | banned: none | private: none

```tex
The port$\times$post interaction at every first-of-month placebo opening date from August 2024 to April 2026, fitted on pre-opening data under calendar-month ($\gamma^{\mathrm{cm}}$, solid) and year-month ($\gamma^{\mathrm{ym}}$, dashed) time effects, with the true date 2026-07-15 as the filled and open markers at the right (\repofile{met/hh_placebo_grid_v1.csv}, \repofile{met/hh_model_ym_v1.csv}). hh's grid stops at August 2025 because the sensor has no observations between September 2025 and June 2026. \judgement{$\mathrm H_0$: the true date stands out from the placebo ones. At the T640 the whole curve lies below zero from September 2024 to February 2026 and the true date is its low end, not a spike; at og the curve sits on zero until autumn 2025 and dips to about $-0.5$ from October 2025 to February 2026; at wv it is positive throughout. Not rejected in the form that would date the difference to $\tau$; the T640 rank of 1 is the end of a trend.} \tabback{sec:s85}{8.5\ Bayesian attribution}
```

## L1884 tab:tadawin [table] file= words=186 score=0
missing: object,rule,status | banned: none | private: none

```tex
Drakewell extract against the windows: weekday (Mon--Fri) FHWA class 8--13 vehicles per day, all directions, by window; change post26 $-$ pre26 and post26 $-$ ctrl25 with 95\% intervals from a 2,000-draw weekly-block bootstrap of weekdays, in the form of \tabref{tab:did} (\repofile{met/tada_extract_window_summary_v1.csv}). Weekdays per window in the footer; 510129 post26 rests on 33 weekdays (46 days). Class 8--13 is the dose variable because the EMFAC NO$_x$ factor for trucks, $6.18$~g\,km$^{-1}$, is thirteen times the passenger-car factor \cite[p.~123]{schulte2018}. Posterior form of the same contrasts, AR(1) error integrated, $g$-prior on the step, summer 2024 as a third baseline (\repofile{hh_window_bayes.py}; \repofile{met/hh_window_bayes_v1.csv}): Grange $+375$ $[218,529]$, $\log_{10}\mathrm{BF}_{10}=4.7$ vs ctrl25, $+456$ $[284,627]$, $5.7$ vs summer24, $+115$ $[-78,305]$, $-0.7$ vs pre26; Louisville $-42$ $[-75,-10]$, $0.6$; $+34$ $[2,65]$, $0.0$; $+66$ $[32,99]$, $3.2$; Brampton $+40$ $[21,60]$, $3.5$; $+4$ $[-18,26]$, $-1.0$; $-11$ $[-50,29]$, $-0.9$. \takeaway{The terminal approach is above both prior years and not above the eleven weeks before opening (Grange $\mathrm{BF}_{10}>10^4$ against 2024 and 2025, $<1$ against pre26) $\Rightarrow$ the approach-road rise predates $\tau$; the residential-adjacent streets did not fall: Louisville $+34$ against pre26, $-42$ against 2025, $+66$ against 2024 ($\mathrm{BF}_{10}>1$ on the 2024 contrast only), Brampton $+4$, $+40$, $-11$ ($\mathrm{BF}_{10}>1$ on the 2025 contrast only, the low-dose summer on that street). The controls are flat. The counts do not attribute the Louisville change to the connector.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}
```

## L1809 fig:networkprofile [figure] file=fig_network_profile.pdf words=287 score=0
missing: object,rule,status | banned: none | private: none

```tex
Weekday diurnal profiles at sixteen Drakewell stations (all-vehicle hourly shares; \repofile{hh_network_profile_fig.py} on \repofile{met/drakewell_profile_v1.csv}). (a) Jensen--Shannon distance between the post- and pre-opening profiles, $\mathrm{JS}_\tau$, against the distance between the 2025 control and summer 2024, $\mathrm{JS}(\mathrm{yr})$; hue by station class; the shaded side is $\mathrm{JS}_\tau<\mathrm{JS}(\mathrm{yr})$, where the opening moved a station's rhythm by less than one ordinary year does (sage wash at $0.35$, every marker hue $\ge3{:}1$ against it; \repofile{met/fig_network_profile_contrast_v1.csv}). (b) Post-opening profiles grouped by peak hour---06--07 (Brampton Road, Jimmy DeLoach Parkway, the I-16 ramp to SR~204), 12 (Grange Road), 15--18 (every interstate, far-field and arterial station, and Louisville Road)---group mean over faint station curves; the peak hour is identical before and after the opening at all sixteen. (c) Night share (20--05) post- against pre-opening on the identity line. \judgement{$H_0$: no station's profile moved at $\tau$ by more than it moves between years. Statistic: $\sqrt{\mathrm{JSD}}$ in bits. Observed: fifteen of sixteen stations lie on the shaded side ($\mathrm{JS}_\tau$ $0.010$--$0.030$); the exception is 519828, Savannah Harbor Parkway to US~17 ($0.055$ across $\tau$ against $0.068$ between years), whose 17:00 share rose from $0.091$ to $0.107$ and whose night share fell from $0.113$ to $0.090$---the one evening peak that sharpened after the opening, still inside its own year-to-year range. Night shares move by less than $0.012$ elsewhere; Brampton's $0.166\to0.150$ against the 2025 control is $0.151\to0.150$ against the spring. Conclusion: $H_0$ is retained at fifteen stations and not rejected at the sixteenth; the daily rhythm is a property of the road, not of the opening---Grange Road's midday peak is the terminal's gate day and Brampton's 06:00 spike ($11\%$ of the day in one hour) predates $\tau$ by two summers. All-vehicle shares; the heavy-class profile is not drawn (hourly class counts are allocated, not observed).} \repofile{met/hh_network_profile_decomp_v1.csv}. \tabback{sec:s82}{8.2\ Network flow and freight dose}
```

## L1804 fig:mdmbf [figure] file= words=128 score=0
missing: object,rule,status | banned: none | private: none

```tex
Queen--Albers panel \cite{queenalbers2009} on the Brampton$\to$Louisville arc (\repofile{hh_network_mdm.py}; \repofile{met/hh_network_mdm_v1.csv}; drawn by \repofile{hh_figures_v3.py}): filtered $\alpha_{B,t}$ with its band, daily and cumulative $\log\mathrm{BF}$ for time variation, standardised one-step errors. \judgement{$\mathrm H_0$: the opening drained Brampton traffic off the Main~St--Louisville path, which predicts $\alpha_B$ falling at $\tau$. Observed $\alpha_B\ 0.68\to0.90$ with the $\log\mathrm{BF}$ accruing after $\tau$: the coupling rose. $\mathrm H_0$ rejected on sign.} A Queen--Albers multiprocess test on the same series, scoring the two causal orderings of the arc against each other, separates them in no window around 15~July or 21~August (every dated window within $\pm0.45$ in log Bayes factor; \repofile{met/hh_network_mdm_multiprocess_v3_510649_510107_511113.csv}): the counts record a change in the strength of the coupling, not in its direction, and date nothing. \tabback{sec:s82}{8.2\ Network flow and freight dose}
```

## L1806 fig:nightgrid [figure] file= words=233 score=0
missing: object,rule,status | banned: none | private: none

```tex
Weekday share of daily volume by clock bin on Brampton Road (510107) and Louisville Road (510649), both directions, in four 79-day windows: summer 2024, the 2025 control, pre-opening 2026 and post-opening 2026, on jointly complete days (51, 57, 56 and 57 of 57), with one-week calendar-block intervals, pointwise. \judgement{$H_0$: the night share (20--05) is unchanged after 15 July 2026 against each of the three pre-windows. Statistic: post-opening minus baseline share, percentage points. Night: against the 2025 control, Brampton E $-1.86$ $[-2.66,-1.05]$, Louisville W $-0.73$ $[-1.72,-0.00]$; against summer 2024, Louisville E $-0.58$ $[-1.18,-0.08]$; the nine remaining night contrasts cross zero, all four against pre-2026 among them. Dusk (17--20): Brampton E $+3.09$, $+1.75$ and $+1.27$ against the control, summer 2024 and pre-2026, each excluding zero; Brampton W $+2.38$ and $+1.31$ against the first two. Second-half minus first-half rows are within their intervals in every post-opening bin; the pre-2026 window drifts on Louisville E (night $-1.08$, dusk $-2.47$, day $+1.79$). Conclusion: $H_0$ is retained on every channel against two of the three baselines and rejected on Brampton E against the 2025 control alone, which is the one window whose night share sits above the other three; the shift the counts record after the opening is an evening one on Brampton, not a night one, and the channels' bootstrap draws are correlated at 0.43--0.84, so the four intervals are nearer two tests than four. Not a night increment, not a connector effect; the heavy-class hourly allocation remains a proxy and is not drawn.} \repofile{met/hh_night_grid_v2.csv}; \repofile{met/hh_night_jointcorr_v2.csv}; \repofile{met/hh_night_coverage_v2.csv}. \tabback{sec:s82}{8.2\ Network flow and freight dose}
```

## L1672 tab:localstatus3 [table] file= words=56 score=0
missing: object,rule,status | banned: say | private: none

```tex
Local computations of 2026-10-10, continued from \tabref{tab:localstatus2}. \takeaway{The weather of post26 is ordinary; the port-sector difference appears on the FEM as on the sensors and is reproduced by a placebo opening date in late 2025; the lateral-turbulence variance the kernel misses is now measured. \stmtref{S4} loses its interim support.} \tabback{sec:admissible}{8\ What the Evidence Lets Us Say}
```

## L1737 tab:pending [table] file= words=81 score=0
missing: object,rule,status | banned: say | private: none

```tex
Outstanding requests, the statement each unblocks, and the response clock (Georgia Open Records Act, O.C.G.A.\ \S\,50-18-71(b)(1)(A): production within three business days, or within that period a description of the records and a timeline; (d): notice within three business days when costs will exceed \$25 \cite{ocga5018}). \takeaway{Seven items; two still on the three-business-day clock (R002587, GA EPD, due 2026-10-07), GDOT answered in substance, the TADA vendor's bulk extract delivered 10-09, and GPA R002588 on a dated timeline; \stmtref{S4} and \stmtref{S6} hinge on the first two.} \tabback{sec:admissible}{8\ What the Evidence Lets Us Say}
```

## L1682 tab:localstatus4 [table] file= words=53 score=0
missing: object,rule,status | banned: say | private: none

```tex
Local computations of 2026-10-11, continued from \tabref{tab:localstatus3}. \takeaway{The pre-period doubled, the trend panel and the two-source test move the autumn-2025 change off the connector and off the lay berth; the heavy-vehicle dose moved at Brampton Road and nowhere else on the network.} \tabback{sec:admissible}{8\ What the Evidence Lets Us Say}
```

## L1880 fig:sourcesplit [figure] file= words=131 score=0
missing: object,rule,status | banned: none | private: none

```tex
Top: monthly excess of the hourly anomaly in the Garden City wedge (indigo) and the Ocean Terminal wedge (orchid) over the other sectors at og, wv and the T640 (\repofile{met/hh_source_sector_monthly_v1.csv}). Bottom: the two interactions of the lay-berth specification at every placebo first-of-month date on pre-connector data, with the true 11~September 2025 estimates as diamonds (\repofile{met/hh_source_split_grid_v1.csv}, \repofile{met/hh_source_split_v1.csv}). \judgement{$\mathrm H_0$: after 11~September 2025 the receptors record less on the Garden City bearing and more on the Ocean Terminal bearing. Rejected: at the T640 the Ocean Terminal interaction is negative ($-0.52\pm0.29$) and so is most of its grid, and the Ocean Terminal positives at wv and og are present at nearly every placebo date. The relocation hypothesis is not supported.} \tabback{sec:s85}{8.5\ Bayesian attribution}
```

## L1319 tab:basis [table] file= words=109 score=1
missing: object,rule,status | banned: none | private: none

```tex
\eqnref{eq:site} re-fitted on the humidity-corrected PurpleAir series \cite{barkjohn2021} and on the Teledyne T640 at AQS 13-051-1002 (\repofile{met/hh_model_basis_sensitivity_v1.csv}; \repofile{met/hh_placebo_tau_v1.csv}). Estimates with one standard error under $\xi=0$ and $\xi=a_{\mathsf{ty}}$; the raw-basis rows are \tabref{tab:model}. The corrected-to-raw ratio by window states how unevenly the correction moved each series. \takeaway{The og interval excludes zero on the corrected basis, at a cost of $0.13$--$0.15$ in magnitude; the T640 has the same sign on 69 port$\times$post hours, and its placebo dates return both signs, so the FEM corroborates a difference between the port-sector hours of 2026 and 2025 and does not date it.} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}
```

## L660 tab:adisposition [table] file= words=39 score=1
missing: object,rule,status | banned: none | private: none

```tex
Disposition of the identification assumptions after the full verification sequence. \takeaway{\arefmark{A1} and \arefmark{A4} support conditional contrasts, not absolute concentrations; \arefmark{A2} remains unresolved and widens \stmtref{S9}; \arefmark{A3} fails as a subtraction rule and is replaced by the regional-covariate specification.} \tabback{sec:ident}{3\ Assumptions, Each Separately Attackable}
```

## L784 tab:remedies [table] file= words=96 score=1
missing: object,rule,status | banned: none | private: none

```tex
Remedies for every failed or untestable check and assumption. The middle column is actionable now from data already public or in the repository; the right column cites the \secref{sec:next}{\S9} request or the calendar event that resolves it. \takeaway{Of the seven failures, four have their present-data remedy in the text (\arefmark{A3}, \chkref{C2}, \chkref{C7}, and the \arefmark{A2} and \chkref{C5} variance step of \S7.5), \chkref{C4} and \chkref{C9} at wv run on the monthly refresh, and two wait on the GPA gate series or on summer 2027; GPA's published monthly turn times are an interim, coarse version of that series.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L564 tab:pool [table] file= words=39 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{Result.} Pooled posterior: $\E[\mu]$, 95\% interval, $\Prob(\mu<0)$, and site $\Prob(\delta_s<0)$. og $\ge0.996$ under every $\xi$; wv $0.93$--$0.99$; hh $0.48$--$0.88$; $\tau_{\mathrm{med}}\approx0.4$. \takeaway{Pooling across the three receptors gives a cluster mean below zero with probability $0.80$--$0.95$; only the og result is robust to every specification.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L518 tab:sensno2 [table] file= words=51 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{Sensitivity, \sat{TEMPO NO$_2$}.} $\est{\mathrm{DiD}^{n}}$ ($10^{15}$ molec\,cm$^{-2}$) at the same half-widths; flat in $\eta$, near zero against ctrl25, negative against pre26. \takeaway{NO$_2$ DiD is flat in half-width and near zero against the 2025 control; NO$_2$ differs by sector (level, \tabref{tab:no2}) and is stable across windows (change).} \tabback{sec:ident}{3\ Assumptions, Each Separately Attackable}
```

## L590 tab:dlm [table] file= words=61 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{Sensitivity A.} Smoothed $\delta_d$ by week after opening ($\mu$g\,m$^{-3}$), $q^{\frac{1}{2}}$, best ramp length of \eqnref{eq:ramp} and its $\Delta\mathrm{BIC}$ against the step, plateau $\est{\delta}$ at the best $\tau_r$. $q\to0$ (constant state) is the step. \takeaway{Under the Gaussian likelihood og stands as a four-week ramp; under a Student-$t$ likelihood (\chkref{C2}, \tabref{tab:tdlm}) the path is flat at the step $\delta$, so the ramp is not retained.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L677 tab:tdlm [table] file= words=80 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{\chkref{C2} refit.} Smoothed level under the Student-$t_\nu$ observation density (constant in every og and wv cell), its se, the share of post days down-weighted below $0.5$, and the pseudo-log-likelihood gain over the Gaussian local-level fit on the same daily inputs. \takeaway{With heavy days down-weighted the smoothed path is flat at the step $\delta$; the four-week ramp of \tabref{tab:dlm} is an artefact of a Gaussian likelihood fitted to a few extreme days.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L506 tab:senspm [table] file= words=40 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{Sensitivity, PM$_{2.5}$.} $\est{\mathrm{DiD}^{y}}$ at $\eta\in\{20^\circ,30^\circ,45^\circ\}$. Post26 port hours (og, hh, wv): 137, 91, 188; 221, 176, 256; 332, 310, 333. Estimates move $\le0.4$ across a $25^\circ$ change. \takeaway{Changing the sector half-width by $25^\circ$ moves the PM$_{2.5}$ estimates by at most $0.4$; the sector definition is not driving the result.} \tabback{sec:ident}{3\ Assumptions, Each Separately Attackable}
```

## L446 tab:rose [table] file= words=58 score=1
missing: object,rule,status | banned: none | private: none

```tex
Mean $a_{s,t}$ ($\mu$g\,m$^{-3}$) by 30$^\circ$ wind sector (from), non-calm hours; $n$ per sector 79--1{,}125. Maximum at every site, ty included: $240^\circ$--$270^\circ$ (WSW--W corridor: I-16, I-95 and inland sources). Port sector ($330^\circ$--$0^\circ$) positive only at hh. \takeaway{The largest PM$_{2.5}$ burden at every receptor, ty included, comes from the west-south-west, the interstate side, not from the terminal bearing.} \tabback{sec:st}{5\ Anomaly Field, Separability, Advection, TEMPO Field}
```

## L455 tab:speed [table] file= words=42 score=1
missing: object,rule,status | banned: none | private: none

```tex
Port-sector increment of $a_{s,t}$ by wind-speed class; port hours in parentheses. \takeaway{The port increment is positive only below 5 m\,s$^{-1}$ and scales roughly as $\frac{1}{u}$, the signature of a weak near-surface source rather than a regional one.} \tabback{sec:st}{5\ Anomaly Field, Separability, Advection, TEMPO Field}
```

## L813 tab:tdlmexact [table] file= words=79 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{\chkref{C2}, exact inputs.} Student-$t_\nu$ refit on the \repofile{hh_sensitivity.py} daily series (\repofile{hh_dlm_t_exact_v1.csv}): Gaussian $q^{\frac{1}{2}}$ on the same inputs, the $t$-level (flat on the grid) at $\nu=3$ / $6$, its se, the share of post days down-weighted below $0.5$, and the pseudo-log-likelihood gain. Post days: 59 og, 56 wv, 46 hh. \takeaway{On the inputs that produced the four-week ramp, every Student-$t$ specification returns a flat level within one se of the step $\delta$ of \tabref{tab:model}.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L934 tab:coincidetest [table] file= words=132 score=1
missing: object,status | banned: none | private: none

```tex
The dispersion test of the foundation panel, fixed before the run (\textsc{Rule} line of the foundation panel, \S\ref{sec:exact}). \Dref{2} is $\beta_{\mathrm{Up}}-\beta_{\mathrm{Down}}$ in the cones of \eqnref{eq:cone}; \Dref{3} is $\beta_{\mathrm{Up},0}-\beta_{\mathrm{Up},-3}$, the present-hour slope less the slope on traffic three hours later; \Dref{4} is $\beta_{\mathrm{Up}\mid\text{stable}}-\beta_{\mathrm{Up}\mid\text{unstable}}$ (stable: 20--05~h local with $u<3$~m\,s$^{-1}$; unstable: 10--15~h). Paired day-block bootstrap 95\%, $B=300$; wind direction from the KSAV column \texttt{drct}. Verdict: dispersion $:\Leftrightarrow$ \Dref{1} $\wedge$ \Dref{2} $\wedge$ \Dref{3}; timing only $:\Leftrightarrow$ \Dref{1} $\wedge\neg$\Dref{2}; none $:\Leftrightarrow\neg$\Dref{1}, with \Dref{1} as in \tabref{tab:coincide} (\repofile{hh_traffic_coincidence.py}; \repofile{traffic_coincidence_stdout_v1.txt}; \repofile{met/hh_traffic_coincidence_verdict_v1.csv}). \takeaway{No cell passes the direction test. At wv every station gives more PM$_{2.5}$ when it lies downwind than when it lies upwind, and at og traffic three hours later predicts the present hour as well as traffic now: the coincidence is a shared clock, not a plume.} \tabback{sec:exact}{7.5\ Local computations completed after the checks}
```

## L988 fig:weekend [figure] file=fig_weekend.pdf words=133 score=1
missing: object,status | banned: none | private: none

```tex
Weekday $-$ weekend excess over Tybee, $\tilde C_s$ (month and log-wind adjusted, full colour; raw contrast as tint), against distance to the nearest counted route; whiskers are whole-week bootstrap 95\% intervals; ticks in (b) are the minimum detectable contrast. Premise: heavy-truck volume on weekends is $0.12$--$0.22$ of weekday volume at the three counted stations, a reduction set by freight schedules, not by the atmosphere. $H_1$: $\tilde C_s>0$. Rule of \tabref{tab:programme}: flat prior, $\Pr(H_1\mid y)\ge0.95$ accepts, $\le0.05$ rejects. \judgement{NO$_2$: $\Pr(\tilde C_s>0\mid y)>0.9999$ at wv, hh and og ($B_{10}>10^{4}$), with $\tilde C_s$ falling from $0.62$ (0.6~km) to $0.39\times10^{15}$~molec~cm$^{-2}$ (3.4~km) $\Rightarrow$ $H_1$ accepted: the weekly freight cycle reaches all three receptors in the steep-gradient tracer. PM$_{2.5}$: $\Pr(\tilde C_s>0\mid y)=0.66,\ 0.31,\ 0.88$ $\Rightarrow$ unresolved, while $\Pr(\tilde C_s<0.5~\mu\mathrm{g\,m^{-3}}\mid y)\ge0.99$ at all three $\Rightarrow$ any weekly road increment in PM$_{2.5}$ is small. Light-duty volume also falls on weekends; the Saturday $-$ Sunday contrast is the second equation that separates the classes.} \tabback{sec:exact}{7.5\ Local computations}
```

## L859 tab:lavar [table] file= words=63 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{\chkref{C5}, public-data step.} Summer port-sector PM$_{2.5}$ increment at the Savannah L\&A reference monitor, 2018--2025, adjusted for hour-of-day $\times$ calendar month (\repofile{hh_la_summer_variance_v1.csv}). \takeaway{Eight summers span $3.3$~$\mu$g\,m$^{-3}$ with sd $1.01$; the 2025 summer is high but inside that spread, so one prior summer cannot fix the og counterfactual and the bound $[-1.3,-0.6]$ is the reportable quantity.} \tabback{sec:checks}{7.4\ Verification of the model and identification assumptions}
```

## L898 tab:pgclass [table] file= words=71 score=1
missing: object,rule,status | banned: none | private: none

```tex
Port-sector PM$_{2.5}$ increment of $a_{s,t}$ ($\mu$g\,m$^{-3}$) by window and Turner class: point estimate and day-block bootstrap 95\% interval, in the form of \tabref{tab:did}; hh has no pre26 record. \takeaway{The post-opening drop in the port-sector increment grows with atmospheric stability at og and wv, the pattern expected when a near-surface source weakens; the ctrl25 stable-class increments are the summer signal that C5 bounds.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L1433 tab:so2cp [table] file= words=103 score=1
missing: object,rule,status | banned: none | private: none

```tex
Single-break posterior for the monthly SO$_2$ record at both Chatham analysers, 2017-01 to 2026-08 (\repofile{hh_so2_cp_two_sites.py}; \repofile{met/so2_monthly_0021_1002_v1.csv}; \repofile{met/so2_cp_two_sites_v1.csv}). $p_{99}$ is the monthly 99th percentile of hourly SO$_2$ on the log scale; share$\ge$MDL is the binomial count of hours at or above 2~ppb. $\log_{10}\mathrm{BF}$ compares one break against none. \takeaway{On the offset-robust statistic the two analysers break two months apart, 0021 first, both inside the 2025-08..10 shutdown; on the offset-sensitive statistic 1002 breaks at the February 2025 re-zero. The source is dated by the first, the instrument by the second.} \tabback{sec:s845}{\S8.4.5 Bearing by kernel regression}
```

## L1280 tab:aggaudit [table] file= words=131 score=1
missing: object,status | banned: none | private: none

```tex
Aggregation audit of every figure that pools observations over time: the statistic each figure draws, the span it pools over, the admissible unit of its series (\tabref{tab:screen}, \tabref{tab:acf}), and whether the three rules of the panel below hold. Rule~1: intervals resample blocks no shorter than the series' dependence. Rule~2: a contrast between spans has as many replicates as there are spans. Rule~3: cells being compared share their seasonal composition, or are compared within season. \takeaway{No figure aggregates hourly PM$_{2.5}$ to the year for inference; the annual means of Fig.~\ref{fig:westside} are drawn, not tested. Three figures fall short of a rule: the neutral slice on Rules~1 and~3, the night grid on Rule~1, and the network profile on Rule~2, whose between-year comparator is a single pair.} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}
```

## L1125 tab:modelchecks [table] file= words=80 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{\modref{M1}--\modref{M3}.} Model checks on the fitted laws (\repofile{hh_model_checks_v1.csv}). Columns: excess kurtosis of the Gaussian innovations, Jarque--Bera $p$, Ljung--Box(7) $p$, best Kolmogorov--Smirnov $p$ over $t_{3,4,6}$, and the leave-one-site-out PIT of the hierarchy. \takeaway{The state form is white everywhere; normality of daily innovations fails in three cells and the $t$ layer covers them; the $t$ law over-corrects in two loo cells where both laws agree anyway; the hierarchy is calibrated but diffuse.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L636 tab:no2model [table] file= words=58 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{Sensitivity C.} NO$_2$ analogue. Every $\est{\delta^n_s}$ negative; wv ($\xi=0$) is the only interval that excludes zero. Pooled $\E\mu=-0.52$, $\Prob(\mu<0)=0.95$ ($\xi=0$); $-0.35$, $0.90$ (ty). Binding constraint: 38--52 port$\times$post scans per site. \takeaway{Post-opening port-sector NO$_2$ is lower at all three receptors, but 38--52 scans per site cap the posterior at $0.95$; additional post-opening scan-hours, and nothing else, resolve it.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L450 fig:rose [figure] file= words=67 score=1
missing: object,rule,status | banned: none | private: none

```tex
PM$_{2.5}$ anomaly roses by wind sector at the four sites (orchid wedge: port sector) and the port-sector increment by wind-speed class. WSW--W is the shared burden (\stmtref{S7}); the port signal is a light-wind, near-field effect. \takeaway{Port-sector PM$_{2.5}$ is a light-wind, near-field signal visible mainly at hh; the shared burden is corridor air from the WSW.} \tabback{sec:st}{5\ Anomaly Field, Separability, Advection, TEMPO Field}
```

## L493 tab:did [table] file= words=76 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{Result (descriptive).} $\est{\mathrm{DiD}_s^{z}(b)}$ at $\eta=30^\circ$, both baselines; day-block bootstrap 95\%; PM$_{2.5}$ excludes HMS days; hh has no pre26 PM$_{2.5}$. Every estimate is negative; the raw PM$_{2.5}$ interval excludes zero at og and wv under both baselines; magnitudes are overstated relative to \tabref{tab:model}. \takeaway{Every descriptive estimate is negative, but the raw PM$_{2.5}$ magnitudes ($\approx-2$) are two- to four-fold larger than the model-based ones and must not be quoted as the effect.} \tabback{sec:results}{6\ Windows, Sectors, DiD, Sensitivity}
```

## L483 tab:win [table] file= words=73 score=1
missing: object,rule,status | banned: none | private: none

```tex
Window comparability; port share = fraction of non-calm hours with $\mathrm{Port}_s$; \met{KSAV} (Savannah airport station) means. Post26 port share is about half of ctrl25: the wind regime differs between windows, and $f_s$ in \secref{sec:model}{\S7 Model Results} absorbs it. \takeaway{Post26 has about half the ctrl25 port-sector hours. Raw DiD therefore confounds source change with the altered wind distribution; \secref{sec:model}{\S7 Model Results} conditions on sector, speed, and stability.} \tabback{sec:ident}{3\ Assumptions, Each Separately Attackable}
```

## L487 tab:no2 [table] file= words=60 score=1
missing: object,rule,status | banned: none | private: none

```tex
\sat{TEMPO NO$_2$} ($10^{15}$ molec\,cm$^{-2}$) by window and sector at the receptor cells (og, hh, wv); ty$_\mathrm{p}$, ty$_\mathrm{o}$: ty on the same scan-hours, port and other sectors. $\Delta\in[0.7,1.7]$ at every site in every window. \takeaway{Port-sector NO$_2$ exceeds other-sector NO$_2$ at every receptor in every window: the wind-sector predicate is doing physical work.} \tabback{sec:ident}{3\ Assumptions, Each Separately Attackable}
```

## L615 tab:covfit [table] file= words=71 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{Sensitivity B.} Covariance fits ($\ell_s$ km, $\ell_t$ h). Gneiting with $\beta=1$ (fully non-separable) is preferred by 12 AIC over the separable model, confirming Obs.~\ref{o:sep}. $\ell_s\approx100$~km: the field is regionally flat across the 30~km network; the nugget is the site-specific share. Product-sum weights: $k_1=0.64$, $k_2=0.21$, $k_3=0$. \takeaway{The non-separable Gneiting model fits best, confirming Obs.~\ref{o:sep}; its 8-hour temporal e-folding is what the Driscoll--Kraay correction below is sized to.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L468 tab:field [table] file= words=85 score=1
missing: object,rule,status | banned: none | private: none

```tex
\sat{TEMPO} field around $Q=P$, 167 cells: decay fit and near--far means ($10^{15}$ molec\,cm$^{-2}$). $L$ sits at the 200~km bound in every window, and far cells hold as much or more increment than near cells: within 25~km, NO$_2$ under flow from the terminal does not fall off with distance from it. Cells nearest the receptors (all windows): hh $1.55$ ($d=4.7$~km), wv $1.31$ ($4.5$), og $1.22$ ($9.0$). \takeaway{No decay length is identified within 25 km of the terminal; the NO$_2$ excess under terminal flow is a corridor property.} \tabback{sec:st}{5\ Anomaly Field, Separability, Advection, TEMPO Field}
```

## L303 tab:codes [table] file= words=80 score=1
missing: object,rule,status | banned: none | private: none

```tex
Codes used in the tables, each introduced once. The receptors are PurpleAir sensors of the Harambee House network; the windows are 79-day blocks chosen so that post26 is matched in season and length by ctrl25. Rust monospace strings throughout the report are files in the repository \reporoot{} and open on GitHub. \takeaway{og, hh and wv are the three west-side receptors and ty is the coastal background; ctrl25 is the same eleven weeks one year earlier.} \tabback{sec:setup}{1\ Universe, Predicates, State}
```

## L232 tab:programme [table] file= words=55 score=1
missing: object,status | banned: none | private: CR1

```tex
Programme of inference: five links, each a Bayesian estimand. Rule for every test in this report: flat prior on the contrast, normal approximation to its block-bootstrap or CR1 sampling distribution; $\Pr(H_1\mid y)\ge0.95$ accepts $H_1$, $\le0.05$ rejects it, otherwise unresolved; $B_{10}=\frac{\Pr(H_1\mid y)}{\Pr(H_0\mid y)}$ at prior odds 1, graded on the Kass--Raftery scale; joint hypotheses take the Fr\'echet lower bound. \tabback{sec:purpose}{0\ Purpose}
```

## L396 tab:cal [table] file= words=62 score=1
missing: object,rule,status | banned: none | private: none

```tex
EPA-corrected PurpleAir vs the EPA Air Quality System (AQS) reference monitor Savannah L\&A, daily means, 2025 ($\ge18$ valid h). Co-movement strong ($r\ge0.81$); common negative bias is the humid-climate under-report of the national correction, stable through 2025-12. \takeaway{The PurpleAir units track the reference monitor ($r\ge0.81$) and share a common negative bias, so differences between hours are trustworthy while absolute levels are not.} \tabback{sec:data}{4\ Coverage, Calibration, Reference}
```

## L433 tab:acf [table] file= words=33 score=1
missing: object,rule,status | banned: none | private: none

```tex
Temporal structure of $a_{s,t}$: $\rho_s(u)$, first $u$ with $\rho_s<0.1$ (block), $n$, $n_{\mathrm{eff}}\approx n\frac{1-\rho_1}{1+\rho_1}$; $\rho_{ss'}(0)$ below the rule. \takeaway{Hourly values are not independent ($\rho_1\approx0.9$); every interval in this report is therefore built on days, not hours.} \tabback{sec:estimand}{2\ Within-Sector Difference-in-Differences}
```

## L440 tab:sep [table] file= words=39 score=1
missing: object,rule,status | banned: none | private: none

```tex
Separability ratio $\kappa_{ss'}(u)$. Weakest for og--wv (closest pair, highest $\rho(0)$), strongest for ty pairs at 3--6~h, the ty transit time (\tabref{tab:geo}). \takeaway{$\kappa_{ss'}(u)>1$ rejects separability. The site model therefore includes the shared regional term $\xi_t$.} \tabback{sec:st}{5\ Anomaly Field, Separability, Advection, TEMPO Field}
```

## L346 tab:geo [table] file= words=57 score=1
missing: object,rule,status | banned: none | private: none

```tex
Receptor geometry: $d$ (km) and bearing $\beta(\text{row}\to\text{col})$. The HH cluster spans 2--4~km; ty lies 27--30~km ESE. At $u\ge1$~m\,s$^{-1}$ the intra-cluster travel time is below one hour; ty is 2--3~h downwind. \takeaway{HH spans 2--4 km; hourly observations cannot resolve within-cluster travel time. ty is 27--30 km east-south-east and resolves the regional background at a longer lag.} \tabback{sec:setup}{1\ Universe, Predicates, State}
```

## L1836 fig:metequiv [figure] file= words=102 score=1
missing: object,rule,status | banned: none | private: none

```tex
(a) $\mathrm{TV}(W_a,W_b)$ on $K=86$ sector$\times$speed$\times$stability cells for the three window pairs (rust: pairs with post26; indigo: pre26 against ctrl25), the 2008--2025 consecutive-year band (grey) and the Dirichlet sampling floor (dashed); (b) $\Pr(\mathrm{Port})$, $\Pr(\mathrm{onshore})$, $\Pr(\mathrm{calm})$ and the stability shares by window (sage ctrl25, indigo pre26, rust post26), with the 2008--2025 port-share band (\repofile{met/hh_met_equivalence_tv_v1.csv}, \repofile{met/hh_met_equivalence_marginals_v1.csv}; drawn by \repofile{hh_figures_v3.py}). \judgement{Object: $m_t$ by window. Diagnostic: the post26--ctrl25 distance sits inside the consecutive-year band at its 88th percentile and the calm and stable shares move toward less dilution. Status: post26 $\in$ climatology; the sector mix $\nvdash\delta_s<0$.} \tabback{sec:s83}{8.3\ Emission and dispersion field}
```

## L1825 fig:sigmatheta [figure] file= words=60 score=1
missing: object,rule,status | banned: none | private: none

```tex
One-minute $\sigma_\theta$ against hourly inputs (\repofile{hh_sigma_theta.py}; \repofile{met/ksav_sigma_theta_v1.csv}; drawn by \repofile{hh_figures_v3.py}). \judgement{$\mathrm H_0$: hourly stability class contains the lateral-turbulence information the kernel needs. $R^2(\log\sigma_\theta\mid\log U,\text{hour},\text{month})=0.63$ with a $2.7$--$5.3$-fold within-class span; $\mathrm H_0$ rejected -- at least $37\%$ of the variance lives below the hour, and an AERMET-style $L$ from hourly inputs recovers $0.4\%$ of it.} \tabback{sec:s83}{8.3\ Emission and dispersion field}
```

## L1812 fig:powermap [figure] file= words=120 score=1
missing: object,rule,status | banned: none | private: none

```tex
Power of the counted network against a diversion of Brampton Road's heavy traffic (\repofile{hh_power_map.py}; \repofile{met/hh_power_map_v1.csv}), with $\hat\sigma_s$, $\rho_s$, $\rho_s^{(n)}$ and $\phi_s^{\min}$ as defined on the `Power map' line of the panel above and $\mathcal S=A\cup L\cup F$: $A=\{0700,1113,0129\}$ the port approach, $L=\{0107,0649\}$ the legacy streets, $F$ the rest. (a) $\rho_s$ on the Esri imagery and transportation layers of Fig.~\ref{fig:map} within $d_s\le15$~km of Gate~3, marker area $\propto\rho_s$; rust $A$, navy $L$, grey $F$. (b) $\rho_s$ ranked, log scale, dashed line $\rho_s=2$; ticks give $\rho_s$ on the Queen--Albers one-step forecast sd ($\delta=0.98$) where the network model supplies one. \judgement{$\mathrm H_0:\ \forall s\in A,\ \rho_s\ge2$. Observed $\rho_{0700}=0.55$, $\rho_{1113}=1.17$, $\rho_{0129}=1.53$ ($1.36$ on the forecast sd), hence $\neg\mathrm H_0$; $\min_{s\in L\cup F}\rho_s=2.68$ and $\min_{s\in L}\rho_s=6.98$, so $\forall s\in L\cup F,\ \rho_s\ge2$; $\rho^{(n)}_A\in[3.2,\,6.8]$ and $\phi^{\min}_A\in[0.29,\,0.62]$. Object: visibility of a diversion at each counter. Diagnostic: $\rho_s$, $\rho_s^{(n)}$, $\phi_s^{\min}$. Status: descriptive; it restates the panel's $\frac{\bar H_B}{\sqrt{S_T}}\approx1.2$ at every station and identifies nothing new.} \tabback{sec:s82}{8.2\ Network flow and freight dose}
```

## L1441 tab:so2sources [table] file= words=114 score=1
missing: object,rule,status | banned: none | private: none

```tex
SO$_2$ point sources within 15~km of AQS 1002 by azimuth, the inventory step of \cite{henry2009} (\repofile{hh_nei_echo_pull.py}, \repofile{hh_so2_point_sources.py}; \repofile{open_data/nei/echo_nei_so2_ga.csv}; NEI facility emissions as republished by EPA ECHO, coordinates from the FRS). Emissions in short tons per year by inventory year; facilities below one ton in every year are omitted. \takeaway{Inside the $5$--$45^\circ$ wedge of \tabref{tab:so2place} and the $17$--$21^\circ$ peak of \tabref{tab:so2nwr} there is one source of consequence, International Paper's Savannah mill, an order of magnitude above every other facility in the county; its permanent closure by 2025-09-30 is the dated document the attribution required \cite{ip8k2025}.} \tabback{sec:s845}{\S8.4.5 Bearing by kernel regression}
```

## L1379 tab:so2method [table] file= words=116 score=1
missing: object,rule,status | banned: none | private: none

```tex
Instrument audit of the two SO$_2$ analysers on the full AQS sample record (\repofile{hh_so2_method_audit.py}; \repofile{hh_aqs_so2_full_pull.py}; \repofile{met/so2_method_audit_v1.csv}): method code, detection limit and POC by site across 2024-01..2026-08, the months in which any of them changes, and the re-zero months identified from the monthly floor $p_{05}$. \takeaway{No field changes at either analyser in the span; each floor is re-zeroed once, 1002 in 2025-02 and 0021 in 2025-06, eight and four months before the 2025-10 end of the $\ge10$~ppb hours; the step the regime table placed in the lay-berth month was the June re-zero straddling a regime boundary. $\therefore$ the stop is not an instrument event.} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}
```

## L1328 tab:pm25method [table] file= words=64 score=1
missing: object,rule,status | banned: none | private: none

```tex
PM$_{2.5}$ channels at AQS 1002 by parameter occurrence code (POC), from the regional AQS consolidation (\repofile{hh_dump_consolidate.py}; \repofile{met/pm25_1002_method_timeline_v1.csv}). Hours or samples per year as reported; method codes as AQS records them. \takeaway{All four design windows lie on method 636; the 2023 change sits inside the control years and nowhere inside a contrast of the estimand.} \tabback{sec:s841}{8.4.1\ Correction basis and the regulatory receptor}
```

## L1383 fig:so2nwr [figure] file= words=104 score=1
missing: object,rule,status | banned: none | private: none

```tex
(a) $\frac{S(\Theta)}{\bar C}$ for the $30^\circ$ sector centred on each bearing, one line per period, with the eq.~11 band on `source on' (indigo) and `floor' (grey); the Garden City and Ocean Terminal wedges are the denim spans. (b) $S$ at the peak sector by period with the bootstrap standard deviation, bearing and eq.~12 $z$ beside each bar (\repofile{hh_fig_so2_nwr.py}; \repofile{met/so2_nwr_sector_v1.csv}). \judgement{Object: the bearing of the SO$_2$ excess. Diagnostic: one peak at $17$--$21^\circ$ in six periods, $z\ge3$ in each, between the two terminal wedges and inside neither. Status: bearing $\vdash$ one source; the date of its stop $\vdash$ the emission side (\tabref{tab:so2method}).} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}
```

## L1457 tab:honestdid [table] file= words=84 score=1
missing: object,rule,status | banned: none | private: none

```tex
The og interaction under a bounded departure from parallel trends, in the relative-magnitudes form of \cite{rambachanroth2023}: the post-period departure is at most $\bar M$ times $m=0.54$, the largest placebo-date interaction before $\tau$ (2025-09 to 2026-02, Fig.~\ref{fig:placebogrid}); interval $\hat\delta\pm(\bar M m+1.96\,\mathrm{se})$; both designs use $\xi=a_{\mathsf{ty}}$, one column each. $\bar M^\ast$ is the smallest $\bar M$ at which the interval reaches zero. \takeaway{Under the one-year design the og decrement holds a departure one quarter the size of the largest pre-period one; under the two-year design it needs none to cover zero.} \tabback{sec:s85}{8.5\ Bayesian attribution}
```

## L1197 tab:openings [table] file= words=64 score=1
missing: object,rule,status | banned: none | private: none

```tex
Event dates of record (\repofile{events/openings_v1.csv}). Each row is a document, not a recollection; the sensitivity column is the spread between documents for the same event. \takeaway{Exactly one event is dated inside the study window, and its two announcements differ by one day; the Ocean Terminal ramp is announced in the future tense and does not enter the design.} \tabback{sec:s81}{8.1\ Route adoption and route availability}
```

## L1018 tab:bridge [table] file= words=113 score=1
missing: object,rule,status | banned: none | private: none

```tex
The traffic layer driven: slope of hourly excess PM$_{2.5}$ on the exposure index of \eqnref{eq:xindex}, expressed as an implied emission factor (g PM$_{2.5}$ per heavy-vehicle-km; upper bound), with 95\% day-block bootstrap intervals in the form of \tabref{tab:did}; hours are smoke-free and non-calm (\repofile{met/hh_traffic_bridge_v1.csv}). \takeaway{The dose--response is present at og and wv and absent at hh on its short record; the factor is ten to twenty times a DPF-era tailpipe, which is the port-sector covariance and the kernel's stability scaling speaking, not the trucks alone---see the panel below, where the data's own response replaces it.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L1028 tab:refit [table] file= words=82 score=1
missing: object,rule,status | banned: none | private: none

```tex
Coefficient sensitivity of the kernel: $\frac{\sigma_z^{\mathrm{orig}}}{\sigma_z^{\mathrm{refit}}}$ ($=\frac{\phi^{\mathrm{refit}}}{\phi^{\mathrm{orig}}}$ for a long line) under the AERMOD v23132 refit $(a,b_s,b_u)=(0.7,1.5,1.0)$ against the original $(0.57,3.0,1.5)$, by Pasquill class and distance; Golder-type $L$ and $\frac{u_*}{U_e}$ as in \repofile{tools/hh_dispersion.py}, no mixing-height cap. Range of $\sigma_z^{-1}$, class 7 over class 1: original 27 / 102 / 299, refit 14 / 47 / 132 at 200 / 500 / 1000~m (\repofile{met/hh_kernel_refit_sensitivity_v1.csv}). \takeaway{The refit halves the kernel's stability range; the data's within-class slope range is forty times wider still, so the six coefficients are not where the misfit lives.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L1113 tab:nusel [table] file= words=78 score=1
missing: object,rule,status | banned: none | private: none

```tex
\textbf{\modref{M4}.} Marginal-likelihood selection of the observation law (\repofile{hh_nu_select_v1.csv}): profile $\hat\nu$, Gaussian $\hat q^{\frac{1}{2}}$, the Gaussian profile gain over $q$ at the floor, the best-$t$ gain over Gaussian, and $\Prob(\nu\le6)$ under the Ju\'arez--Steel (JS) and Fonseca--Ferreira--Migon independence Jeffreys (FJ) priors (\repofile{hh_nu_prior_sensitivity_v1.csv}). \takeaway{og selects the Gaussian law under every regional term and is flat in $q$; heavy tails are selected only in the two cells where normality failed.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}
```

## L1164 tab:adm [table] file= words=56 score=1
missing: object,rule,status | banned: none | private: none

```tex
Admissible statements at the 2026-10-01 cut. Usable now: \stmtref{S1}, \stmtref{S2}, \stmtref{S5}, \stmtref{S7}--\stmtref{S10} and \stmtref{S13} (Fig.~\ref{fig:ladder}). \stmtref{S4} links the residents' interest to the carriers' and waits on route-level truck speeds. \takeaway{The advocacy set is \stmtref{S1}, \stmtref{S2}, \stmtref{S5}, \stmtref{S7}, \stmtref{S8}, \stmtref{S9}, \stmtref{S10} and \stmtref{S13}; the suggested set is \stmtref{S12}; \stmtref{S11} is withdrawn; \stmtref{S3}, \stmtref{S4} and \stmtref{S6} are open, and the last two await route-level truck data.} \tabback{sec:purpose}{0\ From Attribution to a Freight--Community Alliance}
```

## L1696 tab:terrainpop [table] file= words=71 score=1
missing: object,rule,status | banned: none | private: none

```tex
Receptor terrain at the corrected coordinates (\repofile{met/site_elevation_epqs.csv}, \repofile{met/site_terrain_10m.csv}; NAVD88, 1~km window) and ACS 2020--2024 residents by SAGIS polygon \cite{acs2024} (\repofile{tools/hh_acs_pull.py}; \repofile{met/polygon_population_v1.csv}). \takeaway{One 5--6~m terrace under the three west-side receptors; 19\% of the nine-polygon population lives in a polygon with a sensor, and 60\% of those are in hh, the receptor with no pre-opening summer.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}
```

## L1654 tab:localstatus2 [table] file= words=83 score=1
missing: object,rule,status | banned: none | private: none

```tex
Local computations on the Drakewell extract and the hourly series, 2026-10-09 to 10-10 (continuation of \tabref{tab:localstatus}). \takeaway{The route-time grid is rejected on geometry; the class-mix test, the hierarchical bridge, the kernel correction, the calibrated bound, the regime shape test, the $\gamma$ specification check, the coefficient sensitivity, the carrier-side structure, the FRA record, the Geocoding audit, the fusion-model check and the network MDM leave every status unchanged; \stmtref{S4} stays open on identification, now with its power stated.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}
```

## L1617 tab:measures [table] file= words=90 score=1
missing: object,rule,status | banned: none | private: none

```tex
Measures that shape routing and dwell, the mechanism each works through, which loss it moves, and the local data that would let it be tested here. None is claimed to be joint-gain in the sense of \eqnref{eq:jointgain} for Savannah until \stmtref{S4} is decided; the table lists the candidate measures with their evidence base. \takeaway{Every measure that lowers truck-hours lowers $\ell_{\mathrm C}$ and $\ell_{\mathrm D}$ by construction; whether it lowers $\ell_{\mathrm R}$ depends on where the saved hours were being spent, which is the missing route data.} \tabback{sec:purpose}{0\ From Attribution to a Freight--Community Alliance}
```

## L1872 fig:femrecon [figure] file= words=94 score=1
missing: object,status | banned: none | private: CR1

```tex
(a) Post26 $-$ ctrl25 window-mean excess over Tybee for the T640 FEM and the three receptors, FEM interval shaded; descriptive, no test. (b) Each series as the point $(\hat\delta_s\mid\xi=0,\ \hat\delta_s\mid\xi=a_{\mathrm{ty}})$ with its two 95\% CR1 intervals as a cross. $H_1$: $\delta_s<0$ under both regional terms; $H_0$: not $H_1$. Rule of \tabref{tab:programme}: flat prior, $\Pr(H_1\mid y)\ge0.95$ accepts, $\le0.05$ rejects. Joint mass by the Fr\'echet bound $\Pr(H_1\mid y)\ge\Pr(\delta_s^{0}<0\mid y)+\Pr(\delta_s^{\mathrm{ty}}<0\mid y)-1$. \judgement{T640: $\Pr(H_1\mid y)\ge0.968$; og: $\ge0.983$ $\Rightarrow$ $H_1$ accepted at both (quadrant III). wv: $\ge0.763$; hh: $\ge0.237$, with $\Pr(\delta^{\mathrm{ty}}_{hh}<0\mid y)=0.49$ $\Rightarrow$ unresolved. Every point lies above the diagonal $\Rightarrow$ subtracting Tybee shrinks each $|\hat\delta_s|$; the sign holds where the posterior is concentrated, and nowhere does it reverse with credibility.} \tabback{sec:s841}{8.4.1\ Correction basis and the regulatory receptor}
```

## L1866 tab:femrecon [table] file= words=83 score=1
missing: object,rule,status | banned: none | private: none

```tex
Window-mean excess over ty ($\Delta\bar e$: post26$-$ctrl25, daily means, non-smoke, common FEM hours, 15~Jul--31~Aug) and the sector-conditional $\delta_s$ of \eqnref{eq:site}, both on corrected PurpleAir, with the AQS T640 as a fourth receptor (\repofile{met/aqs_fem_vs_receptors_v1.csv}; \repofile{met/hh_model_basis_sensitivity_v1.csv}; drawn in Fig.~\ref{fig:femrecon}). \takeaway{Different estimands: the window mean did not move; the port-sector hours differ between the two summers, and the placebo line above shows that difference predates $\tau$.} \tabback{sec:s841}{8.4.1\ Correction basis and the regulatory receptor}
```

## L1627 tab:readers [table] file= words=59 score=1
missing: object,rule,status | banned: none | private: none

```tex
What each reader will check first, where the report answers it, and what remains open. \takeaway{The report is internally coherent for the statistician and the meteorologist; it is a specified-but-unfitted model for the transport analyst and a documented list of measures for the policy reader. The open items are all in \S9.} \tabback{sec:purpose}{0\ From Attribution to a Freight--Community Alliance}
```

## L1756 tab:extractcov [table] file= words=68 score=1
missing: object,rule,status | banned: none | private: none

```tex
Where the extract corrects the station list (\repofile{met/tada_extract_coverage_v1.csv}): days with rows in ctrl25, pre26 and post26 against the 79 each that the listed end-dates implied. All other live stations hold 75--79 days in every window; 510129 has the 2 August--3 September 2026 hole. \takeaway{Six stations promised by the station list do not cover a window; the seven core and four control stations do.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}
```

## L1802 fig:gaqres [figure] file= words=92 score=1
missing: object,rule,status | banned: none | private: none

```tex
Does the Google Air Quality field resolve the west-side cluster? Left: $\hat\pi$ := share of hours $h$ with $|\{m_{P,h},m_{\mathsf{og},h},m_{\mathsf{hh},h}\}|\ge2$, Jeffreys 95\% interval, one-sided binomial $p$ against $\mathrm H_0{:}\ \pi\le\tfrac12$. Right: within-cluster sd over hour-to-hour sd, log scale (\repofile{hh_gaq_resolution.py}; \repofile{met/gaq_cluster_resolution_v1.csv}; drawn by \repofile{hh_figures_v3.py}). \judgement{$\mathrm H_1{:}\ \pi>\tfrac12$ is accepted for CO ($1.00$), NO$_2$ ($0.99$) and SO$_2$ ($0.68$), all $p<10^{-3}$, and rejected for PM$_{2.5}$ ($0.48\ [0.44,0.52]$, $p=0.88$), O$_3$ ($0.42$) and PM$_{10}$ ($0.27$); where it does resolve, the spatial spread is at most $0.21$ of the temporal one. $\therefore$ for the outcome variable the field is a regional term under \arefmark{A3}, never a receptor.} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}
```

## L1643 tab:localstatus [table] file= words=78 score=1
missing: object,rule,status | banned: none | private: none

```tex
Local computations after the checks, to 2026-10-08: what ran and what it did to a statement, and what is still uncomputed from public releases. Files: \repofile{hh_sensitivity.py}, \repofile{met/hh_weekday_weekend_v1.csv}, \repofile{met/la_sector_increment_by_summer_v1.csv}, \repofile{met/hh_nu_select_v2_grid49.csv}. \takeaway{Three computations finalised (S10 unchanged, C5 bound retained, S11 withdrawn); the M4 grid refinement and three descriptives leave every status unchanged; the GPA turn-time dose and NLCD roughness wait on inputs.} \tabback{sec:next}{9\ Outstanding Requests and Clocks}
```

## L1874 fig:westside [figure] file= words=115 score=1
missing: object,rule,status | banned: none | private: none

```tex
Annual mean PM$_{2.5}$ at the west-side regulatory sites, 1999--2026, years with $\ge50$ valid days (\repofile{met/aqs_westside_annual_1999_2026_v1.csv}; drawn by \repofile{hh_figures_v3.py}). Dashed verticals: closure of 0017 (2012), closure of 0091 (2019), $\tau$. \judgement{$\mathrm H_0$: the regulatory record near the gates has been continuous. Rejected: three sites to one, and the one that remains is 1~km from the receptors; in the 2017--19 overlap the gate-side site ran $1.54$ below L\&A (469 days, $r=0.90$), of which $\approx0.3$ is method bias.} \takeaway{QUARTER AUDIT (1999--2026 daily pull): hollow markers are hard flags (0091 1999 and 2019; 1002 T640 2017, 2023 splice 236$\to$636, 2026; 1002 FRM 2026); half-tone markers are years with one quarter under 75\,\% of the sampling schedule; solid markers have four quarters at schedule. Rules and counts in \repofile{met/hh_westside_year_flags_v1.csv}.} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}
```

## L400 tab:ref [table] file= words=103 score=2
missing: object,status | banned: none | private: none

```tex
PurpleAir minus L\&A reference ($\mu$g\,m$^{-3}$) by window; reference days in parentheses; 2026 reference from \repofile{epa_pm25_2026.csv} (3{,}332 rows) extended by the standalone AirNow pull (\repofile{airq_pull_airnow_block.py}, 2{,}222 hourly rows, all \emph{Savannah L\&A}, 92 days with $\ge18$~h). Rule fixed before the run: ty moves alone $\Rightarrow$ ty sensor; HH move alone $\Rightarrow$ atmosphere; all move together $\Rightarrow$ level shift, cancels in the DiD (DiD below). Outcome on 63--78 days: all four move together ($-0.4$ to $-1.2$ vs pre26, hh on 63 days vs none); a level shift that cancels in the DiD. \takeaway{All four sensors shifted together after opening; the within-sector contrast is unaffected, absolute concentrations should not be quoted.} \tabback{sec:data}{4\ Coverage, Calibration, Reference}
```

## L1050 fig:neutralslice [figure] file= words=102 score=2
missing: object,status | banned: none | private: none

```tex
Neutral-stability hours: decile means of excess over Tybee against deciles of the dose index $X$; bold = month-standardised deciles with 3-day-block intervals, faded = raw deciles. Two shapes compete: a step $\Delta$ (top decile against the rest; an indicator of a source sector) and a slope $\beta$ (excess rising with $X$; a dose). $H_{\mathrm{step}}$: $\Delta>0$; $H_{\mathrm{slope}}$: $\beta>0$. Rule of \tabref{tab:programme}: flat prior, $\Pr(H_1\mid y)\ge0.95$ accepts, $\le0.05$ rejects. \judgement{wv: $\Pr(\beta>0\mid y)=0.999$, $\Pr(\Delta>0\mid y)=0.89$ $\Rightarrow$ $H_{\mathrm{slope}}$ accepted, $H_{\mathrm{step}}$ unresolved. og: $0.55$ and $0.71$; hh: $0.63$ and $0.84$ $\Rightarrow$ both unresolved at both. Month standardisation removes og's apparent step ($0.59\to0.14$). With Fig.~\ref{fig:dosecone}, wv's slope belongs to the shared daily clock: excess and dose index rise together through the day without the directional signature of a plume.} \tabback{sec:exact}{7.5\ Local computations}
```

## L986 fig:dosecone [figure] file=fig_dose_cone.pdf words=105 score=4
missing: none | banned: none | private: none

```tex
\textsc{Object.} Each receptor--station cell as the point $(T_1,T_2)$: $T_1$ the slope of excess on the standardised dilution-weighted dose, $T_2$ the direction contrast; crosses are 3-day-block 95\% intervals; colour = receptor, shape = counted station. \textsc{Rule.} DOSE $:\Longleftrightarrow \mathrm{lo}(T_1)>0\wedge\mathrm{lo}(T_2)>0$; TIMING-ONLY $:\Longleftrightarrow \mathrm{lo}(T_1)>0\wedge 0\in[\mathrm{lo}(T_2),\mathrm{hi}(T_2)]$; NONE otherwise. \textsc{Comparison.} Full colour: fit with wind speed and stability class partialled (new); tint: unadjusted fit (old); gold ring: TIMING-ONLY under the bearing-cone test. \textsc{Status.} No cross enters the DOSE zone; og at Brampton Rd and I-516 and wv at I-516 sit in the TIMING-ONLY strip $\Rightarrow$ counted traffic shares the receptors' daily clock, while no cell shows the upwind--downwind asymmetry a road plume requires. \tabback{sec:exact}{Local computations}
```

