# FIGURE_PROGRAMME_v3 addendum -- three-stakeholder analyses from data in hand (CEAR v1.0.20, 2026-10-13 23:5x CDT)
Supersedes nothing in FIGURE_PROGRAMME_v2; adds three candidates. Rule unchanged: a figure enters only if it carries an argument, is drawn
under hh_style.py (Palette 20 Denim, one rc block, full-width 7.0 x 2.7 in, labels >= 7.5 pt, white background, legend on its own row,
caption ending in \judgement{} with an Object--Diagnostic--Status line) and passes the word-box QA at the width it prints.

The alliance has three parties whose losses do not move together: residents R (receptor dose), carriers C (cycle time, cost per truck-hour) and
drivers D (unpaid time, rest, parking). C and D are not one party: the carrier's saved road minutes are not the driver's saved unpaid hours
(Viscelli pp. 104, 112; Jason's Law notes N). The analyses below are chosen because each ties two of the three through a quantity already on disk.

## F17 (candidate) -- The night residual: heavy traffic on the residential grid outside gate hours, before and after
Data: Drakewell dailies (dbx_cear\drakewell\0000*.csv, 27 stations; hourly volumes per direction, daily class F1-F15); KSAV hourly (Turner class);
tab:pgclass (stable-class increment); GPA gate hours from the measures table.
Statistic: per station and window (ctrl25, pre26, post26), the share of weekday heavy-proxy volume falling 18:00-06:00, with a weekly-block bootstrap
interval; per direction (toward gate / away) by hour; and the product of the night share with the E-G stable-class port-sector increment of tab:pgclass.
Why it binds the three parties: trucks on Brampton/Louisville at night are drivers staging for a gate that is closed (D: unpaid, unparked), under
the stable boundary layer in which a near-surface source delivers its largest increment (R: tab:pgclass E-G cells), on a schedule the carrier and
terminal set (C: gate windows). If the night share fell after opening while the day share did not, the connector moved the staging, not the trips.
Caption line: Object -- the hour-of-day distribution of heavy traffic on the two residential streets. Diagnostic -- night share by window with
interval, direction split. Status -- descriptive; the dose link runs through tab:pgclass and is not a new identification.
Open: the dailies hold hourly VOLUME and daily CLASS; the night share of heavy traffic is therefore volume-weighted by the daily heavy share
(hh_tada_dose.py already allocates class to hours this way) and must be labelled as such. Needs one header dump of a daily file before the script
is written (see block).

## T-new (candidate) -- Three losses, one axis: posterior and prior
Data: delta_s posteriors (tab:model, tab:pool), carrier cycle (235 min, gate 8-17%, road <= 5%) from the carrier panel, driver unpaid hours
(33.5 h/week, Viscelli) -- the last two are literature priors, not local measurements.
Statistic: for each measure in tab:measures, the sign of its effect on each of R, C, D with its evidential status (posterior / literature prior /
unmeasured), as a 3-column decision table with the joint-gain predicate of eq. joint-gain evaluated per row.
Why: this is the decision object of 8.6 made explicit per party; it makes the C/D split visible (gate windows: C gains, D gains only if the window
is paid or schedulable; connector-end parking: D gains, C neutral, R gains only at night).
Status: a table, not a figure; no new computation; cites Viscelli, Jason's Law, ATRI by page.

## F18 (candidate) -- Where the counts can and cannot see a diversion: the power map
Data: met/hh_network_mdm_v1.csv (forecast sd at each station), met/hh_network_mdm_multiprocess_v3_*.csv, tab:heavydose means.
Statistic: for each counted station, the ratio (mean weekday heavy at Brampton) / (one-step forecast sd at that station) -- the quantity the 8.2
panel computes for I-516 (about 1.2) -- plotted on the station map with the two multiprocess results annotated.
Why: it answers the carrier-side reader's first question (where are the trucks?) with the honest statistic: at which counters a complete diversion
would even be visible. It is the figure form of "unidentified by power, not only by topology".
Status: all inputs on disk; no new model.

## Not proposed
A Stan fit of 8.5.1: the route layer still has no datum (S4); the panel's own Status line forbids it until a route sample or connector count arrives.
