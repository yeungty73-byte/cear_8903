## METHOD_NOTES add FG -- 2026-10-18 20:25 CDT (21:25 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 19:44 CDT: FRM openings, KSAV placebo failure, hms_smoke interface
FRM ('24 HOUR', 3,692 rows): site 0017 TOO-THIN at every event (n = 0 inside every window -- its record lies outside all four); site 0091
2016 JDP Connector: unresolved, n 548, Pr(c > 0) 0.087, Pr(b < 0) 0.019, tau mode 90 -- so b is positive if anything (Pr(b < 0) = 0.019
means Pr(b > 0) = 0.981): PM2.5 at 0091 sat higher after the 2016 connector than before, within four quarters, with no spike; a REFRACTORY
does not appear there. The FRM record samples one day in three, so n 548 over eight quarters is about 70 per cent of the schedule.
1002 under '24 HOUR' is TOO-THIN everywhere (118, 416, 160 days) -- that duration is not 1002's main record. tau_share for the 1002
24-HR BLK AVG verdicts: 2022 0.95, 2023 0.89, both on the 180-day grid edge, so by EQ the decay scale is 'at the grid's upper edge' and
the grid must be extended (365 days) before the spike term means anything; v0.1.3 adds 365 to TAUS.
KSAV placebo failed: 'hour' is tz-aware UTC and the window bounds are naive. patch_openwin_v012 converts aware stamps to America/New_York
and reduces to the calendar day, so the daily mean of ws_ms is the series. The same patch adds W4 (--exclude-dates) with both verdicts
written and a W4_agree flag.
hms_smoke.py takes dates as positional arguments (it parsed '--help' as a date); its output file is unknown to me -- TL to paste the first
30 lines (type hms_smoke.py | more) so W4 can be wired to the file it writes.
### What AQS can and cannot do here (TL: 'not as amazing as we first thought? can't substitute GPA?')
AQS is a regulatory compliance network, not a research array: in Chatham County it is one FRM filter site sampling one day in three until
2016 (0091), a second FRM site (0017) outside our windows, and one continuous site (1002) from 2017. It cannot substitute for GPA's gate
series because it observes a different thing -- concentration at one or two points, not truck movements -- and its temporal density is
below what an opening analysis needs (a 1-in-3-day sampler loses two thirds of a spike that decays in 30 days). What it does give is the
only pre-2017 daily record in the county, which is why the 2016 opening has any test at all. The substitutes for GPA's $280 series remain
the ones in DATA_GRAB_CANDIDATES_v1: AIS berth dwell (hourly, 2015-2024, running now), BTS berthing times (2025 on), GPA's monthly TEU, and
for the traffic side the TADA stations (2024 on) and HPMS AADT (annual); none is gate counts, and the request reply stands.
### Rules for the next runs
(1) TAUS gains 365 (v0.1.3); (2) W4 smoke exclusion on the 1002 2022 and 2023 windows once hms_smoke's output file is known; (3) KSAV placebo
with the tz fix; (4) the 2022/2023 overlap is reported as one pre-post pair in any panel; (5) the 2016 FRM result enters as 'no refractory
at 0091; level higher after, Pr 0.98; spike absent' -- a Descriptive line until W4 and the placebo are through.
