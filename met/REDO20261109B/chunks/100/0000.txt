## METHOD_NOTES add FP -- 2026-10-19 17:05 CDT (18:05 EDT) (CEAR v1.0.31)  [private]
### Georgia EPD reply (Janet Aldredge, Manager, Data Analysis Unit, Ambient Monitoring Program, EPD, DNR; Data-request-2.eml)
Not GPA. This answers the AQS/PM2.5 line, and it gets its own line in DATA_REQUESTS.md with its own clock: validated hourly through
2026-08-31; validated daily (24-h) through 2026-06-30; raw unvalidated continuous from 2026-09-01 to the day of reply; certification by
the EPA deadline 2027-05-01, with the warning that review before then 'could technically' change values. Two files arrived: the AQS
export (xlsx, 1.1-8.31.2026) and the raw monthly report (xls, 9.1-10.19.2026, parameter 24H_PMHR, 'use hour 23 for the 24-hr average').
Filed to open_data\epd\ and the .eml to datarequesteml\ by TL; the connector moves text only, so the two spreadsheets travel by TL's copy.
### What the files contain (native run of hh_epd_ingest.py v0.1)
Site 13-051-1002 (Savannah L&A). POC 1 = FRM, method 145, 24-h, 181 scheduled days, 178 values, 2026-01-01..06-30 (1-in-1 schedule).
POC 3 = continuous FEM, method 636, hourly, 5,832 hours, 5,817 non-null, 2026-01-01..08-31; 243 days, all 243 with >= 18 hours.
Null codes: AZ QC audit 15, AF scheduled not collected 1, AT calibration 1, TS holding time 1 (AQS code table).
Qualifiers (AQS code table, EPA fire tiering document): IM prescribed fire, Informational Only, on 53 of 243 days (2026-01-02..08-20);
IT wildfire-US, Informational Only, 8 days, 2026-04-18..04-26; IH fireworks 2 hours; 5 = outlier and V = validated on 32 days;
SX = Does Not Meet Siting Criteria, QA qualifier, on every POC-3 hour and every POC-1 day from 2026-01-01 through 2026-04-13 (103
days), absent from 04-14 onward. Rule S1 (fixed now): the SX span is a monitor-state term in every 2026 fit on 1002 -- either a filter
or an indicator -- and the TeX states it beside any 2026 number; the siting fault was resolved on 2026-04-14 by the record, cause unknown
until EPD is asked (question drafted below). Rule S2: IM and IT days join the W4 exclusion set (met\smoke_days_v1.csv) for 2026 after a
one-line check that the 47 existing exclusion dates and these 61 do not disagree on any shared day.
FEM against FRM, 178 paired days: r 0.948, FEM - FRM bias +1.30 ug/m3, sd 2.17. The +1.3 is the device offset the thirteen-month
design parked under 'FEM rows restated once met\aqs_fem_vs_receptors_v1.csv enters'; this is that file's first 178 rows.
Raw report: 49 days 2026-09-01..10-19, 48 complete, mean 6.47 ug/m3 (3.47 to 12.56); 10-19 has 12 hours and no hour-23 value.
Written as valid = 'R', never pooled with 'Y' without the flag as a term (rule R4 in the script).
### Consequence for the opening windows
2026-07-15 was TOO-THIN with n 0 after the POC-3 filter because the daily file ended before the window; with the validated days to
08-31 and the raw days to 10-19 the post-window count is 47 validated + 48 raw = 95 days. The window is re-run with --daily on the
merged file and --filter valid=Y first (47 post days; still thin), then valid in {Y, R} as a sensitivity, both through autopush; the
verdict is stated only if the two agree in sign. Nothing changes for 2023-07-26.
### Question back to EPD (one line, for TL to send)
"Thank you -- two short follow-ups: (1) the SX qualifier runs on both POCs from 1/1 to 4/13/2026 and stops on 4/14; what changed at the
site on that date? (2) is a monitor history (POC 1 / 3 / 23 start and end dates, method changes, relocations) for 13-051-1002 available
as a table?" Reply is logged under the EPD line, 30-day clock from the date sent.
### Directive 1 this turn
No reading graph was run natively; lyd86b ran on TL's machine (graph_lyd86b_stdout.txt, commit 1c6a477) and its stdout is to be pasted
back so the FA quotations can be checked against the full-text lift table. The code tables read this turn are the AQS qualifier and
null-code lists, which are reference, not literature.
