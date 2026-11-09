## AP. Legacy-street count screen, block length, and the Figure 10 caption audit (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100w = a81719a, 405,656 chars, 78bc4e8dde54)
Sources: TL's findstr of met/hh_metric_screen_counts_v1.csv for 510107, 510649, 510129, 511113, 510138; L1552 of the TeX (fig:porttrend caption);
the findstr hits for tab:so2cp, fig_so2cp, share_ge_mdl, tab:tadawin.

### AP.1 Legacy streets through the battery (weekday window rows)
Brampton 510107 heavy, E/W: month 0.146/0.146, weekday 0.066/0.077, residual 0.79/0.78; acf_1 0.44/0.44, acf_7 0.16/0.15; independence lag 8/10
business days; between-level share week 0.48/0.47, month 0.39/0.37, year 0.16/0.15. Louisville 510649 heavy, E/W: month 0.087/0.057, weekday
0.095/0.046; acf_1 0.37/0.38; independence lag 16/10; week 0.48/0.54, month 0.34/0.31, year 0.25/0.21. Louisville total: month 0.25/0.29 (the
only strongly seasonal count series), acf_1 0.56/0.57, independence lag 7/7, week 0.71/0.72. I-516 510129 heavy N/S: independence lag 4/10,
week 0.38/0.45, month 0.23/0.32, year 0.15/0.26. Grange 511113 heavy E/W: independence lag 10/9, week 0.46/0.40, month 0.39/0.34, year 0.22/0.17.
Camera site 510138 heavy N/S: acf_1 0.75/0.88, acf_30 0.40/0.51, independence lag 60/undefined, week 0.78/0.92, month 0.70/0.88, year 0.66/0.86 --
a trend, not a count process; this is the classifier event (F8 share 0.13 -> 0.02) seen from the autocorrelation side, and it confirms the
tab:heavydose decision to set the camera sites aside.
Reading. Three things follow and one is consequential. (i) The weekday is not the dominant structure on the legacy streets as it was on the
feeder stations (AO.2): month and weekday are of one size, 5--15 percent each, and 78--82 percent is residual. (ii) The month level keeps a
third of the heavy variance on Brampton, Louisville and Grange, so the heavy-dose-by-month remark after tab:tadawin is admissible at the month
for these streets, and the summer-to-summer ratios of tab:heavydose are window contrasts, not yearly means; the year level (0.15--0.25) is the
one to avoid. (iii) The independence lag on the legacy heavy series is 8--16 business days: longer than the one-week block every count bootstrap
in the TeX uses (tab:tadawin 2,000-draw weekly blocks; tab:heavydose weekly blocks; hh_count_septest and hh_night_grid_v02 block_weeks=1 as the
headline row). One-week blocks under-cover the dependence and their intervals are too narrow; the two- and four-week rows the v2 scripts
already compute are the ones to read, and tab:tadawin and tab:heavydose owe a re-run at block lengths of two and four weeks before their
intervals are cited as 95 percent. The Fig. 17 caption written in v7.100w cites one-week intervals; its block-4 rows were beyond the
connector's truncation and are read next turn from a paste, after which the caption's numbers move to the four-week row.

### AP.2 Figure 10 (fig:porttrend) caption audit, L1552
The caption draws (a) the monthly within-month contrast with the twelve-month centred mean, (b) the same series folded on calendar month with
2017--2025 in grey and 2026 in rust, (c) monthly SO2 p99 and share at or above the MDL. No yearly aggregate is drawn or stated; the by-year
table exists only in hh_port_trend.py's console print. Panel (b) is a by-year comparison of monthly contrasts, which is the admissible form
(AN.6). Panel (c)'s two statistics are exactly the exceedance frequency and exceedance magnitude the SO2 gauge (AO.1) permits, with the
share statistic already marked as the calibration record in tab:so2place. The caption stands. The yearly statements in the manuscript are
tab:heavydose's winter-to-winter ratios and the v7.76 remark's "back to 2024 levels", both of which AP.1(ii)--(iii) now qualify by block
length rather than by level. If the figure TL has in mind as "Fig 10" is another one, its number in the compiled PDF is the thing to paste.

### AP.3 Carried into the TeX (patch_v7100x.py)
Two dl lines: the count ceiling as a Note after the tab:tadawin Note in the 8.2 panel; the SO2 ceiling as a Gauge after the SO2 floor Gauge in
the 8.4 panel. Each cites hh_metric_screen.py and its CSV. Not carried: the block-length re-run of tab:tadawin and tab:heavydose (a script
change, hh_tada_season.py / the tadawin bootstrap, to accept block_weeks 1/2/4 and print all three), and the Fig. 17 caption's move to the
four-week row.

### AP.4 Open
(1) paste the block_weeks=4 window_contrast night and dusk rows of met/hh_night_grid_v2.csv; (2) attach met/hh_count_covdiagnostics_v2.csv whole;
(3) name which script writes met/tada_extract_window_summary_v1.csv (tab:tadawin's source) so its bootstrap gains the block-length argument;
(4) the compiled PDF's figure numbering for the "Fig 10" question.
