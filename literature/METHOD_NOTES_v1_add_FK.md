## METHOD_NOTES add FK -- 2026-10-19 14:30 CDT (15:30 EDT) (CEAR v1.0.30, second session)  [private]
### Correction
FJ said FH had been appended twice; findstr shows 'METHOD_NOTES add FH' once (line 2998). The glued command line failed before the second
type ran. No duplicate; nothing to delete.
### Control-series candidates for W5
met/aqs_daily holds aqs_westside_daily_1999_2026_v1.csv (36 MB; the west-side Chatham sites) and d_1999_2026_88101.csv (1 MB; daily PM2.5
88101 -- the sites it covers are to be listed). met/aqs_region_monthly_v1.csv is monthly (kind, param, site, ym, n, mean, p50, p99,
share_ge_mdl) and so not a daily control. met/aqs_monitors_region_v1.csv begins with Chatham monitors (1002 at W. Lathrop and Augusta,
32.0908 -81.1302; 0021 at 2500 E. President St); the regional rows beyond the 3,000 characters printed decide the candidate -- the run block
prints the distinct state-county-site triples with parameter 88101 and their open and close dates. Rule for choosing r: the 88101 daily
monitor outside Chatham with the longest daily overlap with 1002's 24-HR BLK AVG record over 2021-09 to 2024-07; if d_1999_2026_88101.csv
already carries such a site, it is the control file.
### patch_openwin_v02 (W5) -- written and selftested
--control FILE --control-date-col --control-value-col; inner join on calendar day; series y - r; joined-day count printed. Selftest: a shared
Gaussian hump of 2 ug m^-3 centred mid-2023 in both series cancels in the difference (post minus pre within 0.3). Rule stands from FJ: the
raw-series result is the Descriptive line; the graded verdict is on y - r.
### Ordering of the instruments (reading EW)
W5 (regional difference) before W4 (HMS mask) for a Southeast monitor; both reported; a verdict stands when the differenced series grades
and W4 does not reverse it.
### Open
AIS 2024-2026 route awaits TL's yes on the AccessAIS clip (FJ) or the pasted file-list link.
