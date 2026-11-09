## METHOD_NOTES add FH -- 2026-10-19 03:20 CDT (04:20 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 03:04 CDT: KSAV placebo
| event | verdict | n | Pr(c > 0) | Pr(b < 0) | tau mode | tau share |
| 2016-05-27 | unresolved | 728 | 0.929 | 0.387 | 60 | 0.41 |
| 2022-08-31 | unresolved | 693 | 0.774 | 0.720 | 180 | 0.33 |
| 2023-07-26 | unresolved | 693 | 0.352 | 0.456 | 180 | 0.34 |
| 2026-07-15 | TOO-THIN | 444 | | | | |
The placebo passes: no event grades on daily mean wind speed, and every tau share is under 0.5 (decay scale unresolved, as a null series
should show). One caution for the panel: the 2016 wind 'spike' sits at Pr 0.93, under the threshold but not far; the 2016 PM2.5 result at
0091 (level higher after, no spike) is therefore read beside a wind record that is itself unsettled in mid-2016 -- a Descriptive line, as FG
already ruled, until the FRM series is repeated with the wind as a covariate (v0.2 adds --covariate ws_ms, daily mean, to the design).
The KSAV daily series is 163,916 hourly rows reduced to calendar days in America/New_York by v0.1.2; the earlier failure was tz-aware
against naive, now handled.
### W4 wiring: hh_smoke_days.py
hms_smoke.py takes dates as positional arguments, finds hms_smokeYYYYMMDD.zip under the NOAA HMS archive by listing, intersects the four
Harambee House sites with the polygons and writes <HOME>\events\hms_smoke_flags.csv (dates x sites: none, Light, Medium, Heavy, file not
found). hh_smoke_days.py drives it month by month over a date range and writes met/smoke_days_v1.csv, the --exclude-dates file, under the
rule: Medium or Heavy at any site excludes the day; Light stays; not-found days stay and are counted. Range for the two 1002 windows:
2022-01-01 to 2024-03-31 (820 days, one download each; through autopush).
### tau grid
patch_openwin_v013: TAUS gains 365. The 1002 reruns (with and without W4) follow once met/smoke_days_v1.csv exists.
### Dropbox connector
The session now lists a Dropbox connector as connected. Directive 21 governs: index before mirroring; nothing is pulled from Dropbox by the
assistant until an index listing has been reviewed. First use proposed: list CS8903_CEAR/literature to confirm the five BNP PDFs and the
new bootstrap set are where TL placed them, then the dataRequestsEML folder for the GPA letter dates.
### Open
First 30 lines of hms_smoke.py show it imports requests and pandas at the top but uses re, time, os, sys, io, zipfile below -- if those
imports are not in the lines TL did not paste, the first chunk will fail with NameError; the run block prints the import lines first.
