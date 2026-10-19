## METHOD_NOTES add FF -- 2026-10-18 20:15 CDT (21:15 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 19:41 CDT: first opening-window verdicts, AQS PM2.5 (24-HR BLK AVG, site 1002 only, 4,625 rows)
| event | verdict | n | Pr(c > 0) | Pr(b < 0) | tau mode |
| 2016-05-27 JDP Connector | TOO-THIN, n = 0 | the 24-hour block average at 1002 begins in 2017 |
| 2022-08-31 JDP extension to I-16 | unresolved | 591 | 0.036 | 0.053 | 180 |
| 2023-07-26 I-16 / SR 307 DDI | REFRACTORY | 614 | 0.892 | 0.994 | 180 |
| 2026-07-15 Brampton Road Connector | TOO-THIN | 167 | one quarter after, as W1 requires |
Reading, before any TeX: (1) the 2022 and 2023 windows overlap (eleven months apart), so W3 cut each at the other -- the 2022 post-period
ends at 2023-07-26 and the 2023 pre-period begins at 2022-08-31; the two verdicts are therefore of one eleven-month pre and post pair
viewed from each end, and 'unresolved then REFRACTORY' reads as a level step down between the two openings, not as two effects. (2) The
2023 pre-window holds June 2023, the Canadian-smoke month; a smoke-lifted pre mean produces a spurious REFRACTORY. Rule, fixed now: before
the verdict stands, HMS smoke days (hms_smoke.py already in the repo) are excluded from the window and the fit repeated; the verdict is
kept only if it holds with and without the smoke days. (3) tau mode 180 with Pr(c > 0) 0.89: the spike term is leaning on the longest
decay in the grid, which is the model's way of fitting a slow drift; tau_share is in the CSV and, by the EQ rule, a share under 0.5 means
'decay scale unresolved'. (4) The Sample Duration split: '24 HOUR' (3,692 rows) belongs to the FRM sites 0091 and 0017 and spans 2008 on,
so the 2016 JDP Connector opening is testable there; '1 HOUR' (4,728 rows) is the hourly 1002 record and is not a daily series for this
model. Rule: run the 2016 event on '24 HOUR' with site 0091 and 0017 separately; the two FRM sites are the only pre-2017 daily record.
### KSAV placebo
met/ksav_hourly.csv columns: hour, tmpf, dwpf, relh, drct, sknt, gust, p01i, alti, mslp, vsby, skyc1, skyl1, wxcodes, ws_ms. Placebo series:
ws_ms (m s^-1), daily mean of the hourly values (the script's groupby on the date part of 'hour' does this once hour is parsed to a date);
an opening should return 'unresolved' at every event; a graded verdict on wind is a window artefact and would discount the PM2.5 one.
### Smoke exclusion, written as the rule it is
W4: days flagged by the NOAA HMS smoke product (hms_smoke.py, met/hms_smoke_days_v1.csv when produced) are dropped from the window before
the fit; the verdict is reported with and without W4 and stands only if both agree. Patch openwin v0.1.2 adds --exclude-dates FILE.
### Directive audit
Verdicts recorded, not yet in the TeX: the overlapping-window reading and the smoke rule precede any panel. The decay-scale reporting rule
(EQ) is already in force.
