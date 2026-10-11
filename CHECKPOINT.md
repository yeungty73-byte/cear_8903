# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 08:0x CDT (09:0x ET), chat v1.0.14, v12. Read this first in a new chat; it is the state, not the history.

## Finding of record (v12): the two-year pre-period does not date the port-sector difference to the opening
Data: PurpleAir 2024-06-01..2025-06-01 pulled (og 8,597 h, wv 7,949, ty 8,720, hh 5,024; 181,740 points); join v3 re-run -> hh_hourly_v2.csv
20,472 rows, pre-opening span 2024-06-01..2026-07-15; hh_model_ym.py v0.1 on og, wv, hh and the T640 (f1fa82a; met/hh_model_ym_v1.csv,
met/hh_placebo_grid_v1.csv, met/hh_placebo_grid_summary_v1.csv). Wind = KSAV aligned (-1 h). xi = Tybee unless stated.

True tau, delta_s +- se (CR1):
  og   calendar-month gamma -0.66 +- 0.27 [-1.19, -0.14]   year-month gamma -0.36 +- 0.27 [-0.88, +0.16]   (13-month design read -0.72)
  wv   -0.27 +- 0.26                                      -0.07 +- 0.27
  hh   -0.66 +- 0.43                                      -0.61 +- 0.43   (356 days; unidentified)
  T640 -1.92 +- 0.58 [-3.05, -0.78]                       -1.52 +- 0.54 [-2.58, -0.45]   (69 port x post h)
Placebo grid (21 fictitious first-of-month dates 2024-08..2026-04, pre-opening data only):
  og   cm: rank 2/22, p 0.048, no fictitious date excludes zero.  ym: rank 6/22, p 0.24; fictitious dates 2025-09..2026-02 return -0.21 to -0.54,
       i.e. a fake opening anywhere in autumn-winter 2025 reproduces the true-tau value. The sensor interaction is NOT dated to tau.
  wv   grid mean +0.32 / +0.27, 24-29% of fictitious dates exclude zero on the POSITIVE side; true date ranks 16-19/22. Null, with the opposite trend.
  hh   13 usable dates, rank 3-4, p 0.15-0.23. Unidentified.
  T640 rank 1/22 under both gammas, p 0.000 -- but the grid is negative throughout (mean -0.58 cm / -0.41 ym, sd 0.34; 29% / 14% of fictitious
       dates exclude zero negatively; most negative 2024-11-01 at -1.34 / -0.95). The regulatory instrument shows a port-sector decline that was
       already under way in late 2024 and is largest at tau. Rank 1 on a trending grid is not a dated effect; it is the end of a trend.
Reading. Under the specification that frees year-level shifts, the sensor-side delta_og halves and its interval covers zero; the T640's
decrement survives but sits on a two-year downward trend in port-sector PM. Set beside met/so2_mdl_v1.csv (hours >= MDL at 1002: 24% in 2024,
15% in 2025, 2% in 2026) the candidate explanation is a secular decline in port-side emissions -- vessels, handling equipment, fuel -- that
the connector did not cause and that the design cannot separate from it. S4 stays withdrawn; S3 stays open; the sensor delta in tab:model is
now understood as a thirteen-month artefact. This is the central result of the night and it is the one the main analysis section is built on.

## What this means for the paper (PAPER_PLAN_v2 S10, 'what the evidence lets us say' -> main analysis)
The thread that now runs through the screenings: (1) the weather of post26 is ordinary and the sector mix cannot move a receptor by more than
0.1 (met-equivalence); (2) the window mean did not change on sensors or FEM (FEM reconcile); (3) the sector-conditional difference is real on
every instrument but is a 2026-vs-2025 difference (placebo tau) and, with two years of pre-period, a trend rather than a step (this entry);
(4) the port-side marker SO2 collapsed over the same two years; (5) the FRM record never showed the gate-side site as the hotter one. The
freight side (TADA class counts, carrier cycle, MDM null on the Louisville arc) and the EJ layer (ACS block groups; L&A and Hudson Hill share a
79% NH-Black block group; the west-side FRM network went from three sites to one) are the other two legs of the thesis and are unchanged.
TeX v7.75: tab:model gains a two-year column (cm, ym) and the placebo-grid summary becomes a table; S9 placebo panel re-stated on the grid;
S10 gets the trend reading; fig_placebo_grid (new, from met/hh_placebo_grid_v1.csv) and fig_femrecon regenerated once hh_figures_v2.py is in
the repo. Every number above has a met/ row. New text in complete sentences.

## Next item: the port-source trend panel (free data, in hand)
hh_frm_control_2017_19.py v0.3: monthly (not summer-only) port-day-minus-other-day excess at L&A from the T640 24-h record 2017-11..2026 and
at Mercer 2008..2019, KSAV daily port share, with a 12-month centred smoother and the SO2 share >= MDL by month from the raw 42401 files
(2024-2026) on the same axis -> met/port_sector_trend_monthly_v1.csv. Question: is the 2024-2026 decline at the regulatory site a continuation
of a longer decline, and does any residual step remain at 2026-07? Then GPA By-the-Numbers monthly TEU and vessel calls (public PDF) as the
dose series for the port side. Google stays shut until this is read.

## Still owed / housekeeping
- The v7.74 PDF: 'Output written' line and dir of hh_preliminary_analysis.pdf not yet seen (the 03:14 commit found the PDF unchanged).
- hh_figures_v2.py still not in the repo. AQS re-pull for 1002 wind after the lag clears (November). hh_hourly_v2_13month.csv kept in TL's
  home as the pre-extension file. Pricing-for-My-Billing-Account.csv attached by TL: Geocoding and Air Quality 10,000 free events/SKU/month,
  Routes Pro 5,000; usage so far 104 + 27 events.

## Rules
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row. One basis per
contrast; name the estimand; every interaction gets a placebo date before it is read as an effect. Pull before commit. Author-facing notes are
% comments. Wind source is part of the estimand. An unidentified estimate is reported as unidentified, never as a null. A regulatory series
that changes character across a year boundary is a data-quality question first. State each hourly source's label convention before joining.
A placebo grid is read in both directions, and a rank-1 true date on a trending grid is read as the end of a trend, not as a step. New text
is written in complete sentences; notation may serve as predicate, fragments may not.
