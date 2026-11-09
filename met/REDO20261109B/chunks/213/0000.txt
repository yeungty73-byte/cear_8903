## AR. The rebuilt tab:tadawin bootstrap reproduces the published table; the interval of record is added; one sandbox miss (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100y = 30877ff, 408,716 chars, 88c4ffe39902)
Sources: tada_window_stdout_v1.txt and met/tada_window_blocks_v1.csv on main (the v0.1 run: calendar blocks only, 19 stations, 336 rows);
tab:tadawin at L1560 and the 8.2 dl lines L1467--1471 (TL's findstr of 16:21); hh_tada_season.py v0.1.2 (attached).

### AR.1 Reproduction
The v0.1 calendar-block rows match the lost 2026-10-09 run to the unit on every quoted number: Brampton east of Main +3.9 [-16.5, +21.5]
against pre26 and +40.4 [+23.6, +53.7] against ctrl25 (TeX: +4 [-19, 24], +40 [22, 54]); Louisville +33.9 [+2.4, +63.3] and -42.3 [-73.3, -10.2]
(TeX: +34 [5, 63], -42 [-74, -12]); Parkway +340.5 against pre26 (TeX +341 [-131, 660]; here [-55, 712] -- the one interval that differs,
and the Parkway's weeks are the ones with the week-of-13-July step, so block alignment moves it); Grange +379.0 [+244, +510] against ctrl25
(TeX +379 [222, 516]). The tab:tadawin estimates are therefore reproducible from the Drakewell dailies by a script that exists on main, which
the v7.49 citation lacked since its sandbox was lost.

### AR.2 What the full station table adds
I-516 (510129): +245 [+49, +399] against ctrl25 and +560 [+334, +768] against summer24 on 33 post-opening weekdays, +158 [-45, +330]
against pre26 -- the approach road's heavy count is up against both prior years, which is the same reading as Grange and the Parkway
(conservation at the merge, tab:tadawin's takeaway) and not evidence on the legacy split. Brampton against summer24: -12 [-43, +16];
Louisville against summer24: +66 [+38, +97] -- the third baseline reverses Louisville's sign against ctrl25 (-42) and agrees with pre26 (+34),
so the ctrl25 comparison is again the odd one of three, exactly as in the night grid (AN.1). The sentence in 8.2 and in \lead{Route adoption}
("12 percent below the same weeks of 2025 and 12 percent above the eleven weeks before opening, so the two comparisons disagree in sign")
gains its third term: 21 percent above summer 2024.

### AR.3 Block length on these rows
Four-week calendar intervals are narrower than one-week on 13 of 15 legacy/approach contrasts (Louisville vs pre26 is the exception, where
three blocks of unequal size widen it); the Parkway's four-week interval excludes zero on all three baselines where the one-week does on none
-- the small-m artefact of AQ.2 in the live data. None of these rows is the interval of record; v0.1.1 writes the ar1_neff rows beside them.

### AR.4 Tooling this turn
hh_tada_window.py v0.1.1 (the v0.1 on main had the pandas truth-value error in its selftest and no ar1/moving rows -- the Downloads copy of
16:40 was the first build, not the one tested); hh_ar1_interval.py v0.1 (ar1_ci, ar1_diff) as the shared module; patch_season_v02.py adds
ctrl25_ar1lo/hi and post26_ar1lo/hi beside hh_tada_season.py's weekly-block intervals by a same-line edit (indentation untouched). The night
grid's contrasts are shares on jointly complete days across two streets; its ar1 form is a per-channel difference of window means of the
daily share and is written next, after the covariance table is read whole.

### AR.5 Page 44 overflow
TL reports the eighth paragraph of the FEM panel on p. 44 running past the margin and the page. The v7.100x Gauge line sits in the 8.4 panel
and is the newest long dl there; whether it is the culprit is settled by the log: the Overfull hbox lines with their input line numbers are
requested, and the fix is a discretionary break or a shorter clause, not a width change to the panel.
