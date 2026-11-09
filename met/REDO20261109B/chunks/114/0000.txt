## METHOD_NOTES GD -- 2026-10-20 (CEAR v1.0.32, turn 6) -- STOP 2 failure resolved (J1b); the interrupted stream; what is resumable

What happened. The year stream had reached 2023-07-16 (197 of 365 files) when TL interrupted it; the traceback shows the interrupt landed
inside autopush's final git push, so the last partial-file write is the only risk: hh_ais_bulk_v02 appends one file's rows at a time after
the file is fully aggregated, so a row set is either whole or absent; `done` is read from the `source` column, and the resume streams only
the 168 missing files. The log shows about 1.6 min per file, no stall; the apparent silence was autopush printing only every 15 minutes.
Rule A1 for the resume: --every 5 so the heartbeat is visible, and the same command, nothing deleted.

STOP 2 ran on the 197-day file and failed at J1 with "2745 duplicate date_local rows remain" and no duplicate-structure print: the real
daily file does not carry sample_duration or pollutant_standard, so the fixture-shaped filter did nothing and the assertion counted
duplicates across 1999-2026. Two faults, both mine: the header was not printed before the join (I1, FX), and the duplicate count ran before
the year restriction. J1b (patch_ais_pm_v021.py): header printed first; year first; the varying columns inside duplicated dates listed from
the file itself; candidate keys tried in order (sample_duration, duration, pollutant_standard, standard, event_type, method_code, method,
source, qualifier), most frequent value kept and printed; remaining duplicates collapse only if their means agree within 0.1 ug/m3,
otherwise the run stops with the varying columns named for the next --standard/--duration. Native fixtures: event_type duplicates (365 ->
365 days), standard duplicates (same), conflicting means (stops with 'varying columns [mean]'). Assumption: the most frequent label is the
right one; check: the counts are printed beside the choice; action if the two labels are equally frequent and differ in meaning: the
choice is made by flag, not by frequency, and the J1b line in the stdout is the record.

The 2745 figure is informative on its own: for 1002 poc 3 across 1999-2026 (about 10,000 valid days) one row in four is doubled, which is
the event_type pattern (Included / None on exceptional-event days) or the EPD rows duplicating AQS days in the 'plus_epd' build; the
J1b print on the real file will say which, and that answer goes into GE.

Still open and unchanged: fig 10 year aggregation; SO2 and traffic space-time diagnostics; six prose columns into SIGNPOST boxes;
maneuvering mode; second harmonic; class-split V6 at STOP 2 (now after the resume).
