# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 08:1x CDT (09:1x ET), chat v1.0.14, v13. Read this first in a new chat; it is the state, not the history.

## Correction to v12, and the finding of record (v13)
v12 read the T640's negative placebo grid as a secular decline in port-side emissions. The trend panel (hh_port_trend.py, 59a4593;
met/port_sector_trend_monthly_v1.csv, met/port_trend_step_v1.csv, met/so2_monthly_v1.csv) does not support that reading and it is withdrawn.
- No long-run trend. On the L&A daily record 2017-11..2026-08 (2,989 days) the port-share slope has a time trend of +0.07 +- 0.15 per year.
  The 12-month centred port-sector excess oscillates around zero: 2018 -0.29, 2019 +0.16, 2020 -1.05, 2021 -0.68, 2022 -0.49, 2023 +0.34,
  2024 -0.32, 2025 -0.02, 2026 -1.07 (7 months). 2026 is at the low end of the range and 2020 was as low.
- A change in autumn 2025, seen on three independent instruments. (i) PurpleAir og: the year-month placebo grid (met/hh_placebo_grid_v1.csv)
  is near zero for fictitious dates up to 2025-08 and -0.21 to -0.54 for 2025-09 .. 2026-02. (ii) SO2 at 1002: monthly p99 is 14-21 ppb in
  Aug-Sep 2025 and <= 3 ppb in every month from Oct 2025 to Aug 2026; the share of hours >= MDL falls from 0.16-0.19 (Aug-Sep 2025) to <= 0.04.
  (iii) T640 monthly port-sector excess: -2.48 (Jan 2026), -2.02 (Feb), -4.32 (Apr), -3.53 (Jul), against +0.56 to +0.92 in Oct-Dec 2025
  (the Oct-Dec 2025 months have 11-12 port days each; the 2026 months have 3-9). The port-sector air at the west-side sites changed
  between September and December 2025, nine to ten months before the connector opened.
- The step at tau is unidentified. share x post at L&A is -9.9 +- 5.0 (HC1) with the trend term and -9.6 without it; the post-opening daily
  record holds 48 days and four port days, and the month-block bootstrap returns zero in draws that omit those months (its upper bound of
  0.000 is that artefact, not evidence). The number is reported as unidentified.
- SO2 caveat. Sep 2024 - Feb 2025 shows a high share of hours >= MDL (up to 0.89 in Jan 2025) with a mean just above 2 ppb: a baseline
  excursion of the analyser, not plumes. The informative SO2 statistic is p99 (plume tail), and it is the p99 that collapses after Sep 2025.

## Hypothesis of record (to be tested, not asserted)
Georgia Ports began 'fast-track routing' with a lay berth at Ocean Terminal on 11 September 2025 (first vessel 19:00 that day): ships that
formerly waited at an offshore anchorage 33 miles out now pre-stage at Ocean Terminal, two miles downriver of Garden City, and Ocean
Terminal is taking over the smaller vessel calls as its 2,650-ft wharf completes (AJC 2026-09-29). Hotelling and manoeuvring emissions
that used to arrive on the GCT bearing (330-000 from the receptors) would partly relocate to the Ocean Terminal bearing (east of the cluster).
This is a logistics change that moved the exposure geography -- the freight / dispersion / EJ link the project exists to study -- and its date
matches the three-instrument change above. It is a hypothesis; the test is the next script.

## Next script: hh_source_split.py
Same fit_site core, two source points (Garden City Terminal; Ocean Terminal, coordinates to be fixed from the GPA facility map and stated),
two candidate dates (2025-09-11 lay berth; 2026-07-15 connector), receptors og/wv/hh/T640, year-month gamma. Estimands: the OT-sector x
post(2025-09-11) interaction (predicted positive if hotelling moved), the GCT-sector x post(2025-09-11) interaction (predicted negative), and
whether anything remains for GCT x post(2026-07-15) once 2025-09-11 is in the model. Placebo grid on both dates. GPA By-the-Numbers monthly
vessel calls and TEU as the dose series. Google stays shut.

## State of the repo and the TeX
main = 59a4593. hh_preliminary_analysis.tex is v7.74 (284,719 B). The local pdflatex stops at tocloft.sty (MiKTeX package absent);
compiles are done on Overleaf, which is where the PDF comes from -- commit it alongside the TeX. v7.75 (when the source split is read):
tab:model two-year column; placebo-grid table; the trend panel; the autumn-2025 change and the lay-berth hypothesis in S10 with its date;
SO2 p99 series; the sensor delta described as a thirteen-month artefact. Every number has a met/ row. Complete sentences.

## Still owed
hh_figures_v2.py into the repo (fig_femrecon, fig_placebo_grid, fig_port_trend). AQS 1002 wind re-pull in November. Pandas warnings in
hh_port_trend (tz dropped on to_period) are cosmetic.

## Rules
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row. One basis per
contrast; name the estimand; every interaction gets a placebo date before it is read as an effect. Pull before commit. Author-facing notes are
% comments. Wind source is part of the estimand. An unidentified estimate is reported as unidentified, never as a null. A regulatory series
that changes character across a year boundary is a data-quality question first. State each hourly source's label convention before joining.
A placebo grid is read in both directions; a rank-1 true date on a trending grid is the end of a trend, not a step; and a change that
precedes the treatment date on several instruments is dated to its own onset, then explained, before any treatment effect is claimed.
New text is written in complete sentences; notation may serve as predicate, fragments may not.
