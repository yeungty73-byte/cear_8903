## METHOD_NOTES GE -- 2026-10-20 (CEAR v1.0.32, turn 7) -- reference hygiene (W1), E1 emission-scaled hotelling, partial-year link, stream resume

W1 reference hygiene. The turn-6 addendum listed DOIs from memory; TL is right that this is the red flag. The remedy is mechanical, not a
promise: hh_ref_verify.py (selftest ok) queries Crossref per line, prints MATCH / DOI_DIFFERS / NOT_FOUND with the found DOI, and writes a
CSV; the addendum is corrected from that CSV and a line the verifier cannot find is dropped. The addendum now carries no DOI except one
copied from a reference list in a paper in literature/ (Iphar OE 2024, p. 23 of the Data in Brief paper). Rule: no DOI enters a wish list
unless it was copied from a document in the repo or returned by the verifier.

E1 (patch_ais_pm_v022, Model B beside Model A). From Cheng 2024 Q6 and Lee 2020 Q9: aux_pm = 0.45 x (1776 x 0.22 x vh_cargo_hotel + 1985 x
0.26 x vh_tanker_hotel) g per day, standardized. Against Model A only the class weighting changes (tanker 1.32 x cargo per vessel-hour)
and tanker transit leaves the hotelling term; the absolute scale is irrelevant to a standardized regressor. Assumption: fleet-average
auxiliary power and load factor; check: none possible without per-vessel engine data; action: the caption states the scaling source and
that Model A is the unscaled companion. Both tables are written; verdicts are read from Model A unless Model B changes one.

J1b on the real file (ais_pm_2023_v021_partial_stdout.txt). Header: site, poc, param, duration, date_local, mean, max, n_obs, pct_obs,
event_type, valid. 696 rows for 1002 poc 3 in 2023 = 348 dates x 2 durations ('1 HOUR', '24-HR BLK AVG'); mean, max, n_obs, pct_obs and
event_type vary inside a date. J1b kept '1 HOUR' by frequency (equal counts; first in order). Decision for TL: '24-HR BLK AVG' is the
regulatory daily value for a continuous monitor and the one fig:westside compares with FRM; the '1 HOUR' mean is the mean of hourly values.
They agree to rounding when the day is complete; pct_obs holds the completeness. Next run adds --duration "24-HR BLK AVG" and the spread.

Partial-year link (180 joined days, not for verdicts): cargo_transit, cargo_hotel, tanker UNRESOLVED; wind and wet SUPPORTED_NEG; dow1
(Tuesday) +0.14 SUPPORTED and dow6 (Sunday) -0.17 SUPPORTED_NEG on log PM: the receptor has a week where the hotelling exposure has none
(GC), the truck signature the weekday dummies absorb. 348 PM dates, not the 193 AIS days, limit n.

Stream. Resumed at 07-17 with --every 5; 'pull failed, retry next tick: unstaged changes' is autopush pulling while the clip appends to the
CSV it also commits; harmless (data local; final push and the STOP 2 pushdoc carry it); autopush patch queued: stash before pull.

Delivery note. The GitHub connector was not selected for this turn, so these five files arrive as attachments and TL places them (cmd block)
rather than through a native push; nothing else differs from the usual commit.

Still open and unchanged: fig 10 year aggregation; SO2 and traffic space-time diagnostics; six prose columns into SIGNPOST boxes; maneuver
mode (Q8); second harmonic; 2025 column map (Q11); class-split V6 at STOP 2.
