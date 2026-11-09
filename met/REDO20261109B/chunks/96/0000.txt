## METHOD_NOTES add FL -- 2026-10-19 14:40 CDT (15:40 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 14:06 CDT: two findings in the monitor table
(1) The 'region' monitor file holds Chatham monitors only -- 0017 Market Street (POC 1 1999-2012, POC 2 1999-2011), 0091 Mercer
(1999-2019-06-30), 1002 L&A (POC 3 from 2017-11-07; POC 23 2017-11-07 to 2023-07-31; POC 1 from 2023-03-13). There is no regional control
in the repo; hh_aqs_control_pull.py v0.1 pulls one from the AQS API (Glynn, Duval, Charleston; 2021-2024; daily 88101; Excluded dropped) and
prints the overlap with 1002 so the longest-overlap site is chosen by rule, not by hand. Credentials from the environment (AQS_EMAIL, AQS_KEY).
(2) At 1002, POC 23 closed on 2023-07-31 and POC 1 opened on 2023-03-13 -- an instrument changeover inside the 2023 window, five days after
the DDI date and inside the smoke month. The 24-HR BLK AVG series we fitted averages across POCs by day, so the 2022-2024 hump can be a POC
artefact as readily as a regional one. Rule W6, fixed now: fit per POC (--filter POC=3, then POC=1, then POC=23) and accept a verdict only
when the POC that spans the whole window (POC 3) returns it; the pooled series is Descriptive. d_1999_2026_88101.csv (columns site, poc,
param, duration, date_local, mean, max, n_obs, pct_obs, event_type, valid) is the per-POC daily file for this; its 'valid' column is to be
honoured (--filter valid=True) and 'mean' is the value.
### Order of the W checks for the 1002 windows, as now fixed
W6 (per POC) -> W5 (minus regional control) -> W4 (smoke days out), each reported; a verdict stands when W6's POC 3 series grades under W5
and W4 does not reverse it. The raw pooled verdicts of 19:41 and 13:56 are Descriptive.
### AccessAIS clip (TL: yes)
Steps, in the browser: marinecadastre.gov/accessais -> draw a rectangle from (31.85, -81.25) to (32.25, -80.55) -> dates 2024-01-01 to
2026-06-30 -> vessel type filter cargo and tanker if offered, else none -> request; the clip arrives by email link as CSV (zipped); save to
open_data\ais\accessais_savannah_2024_2026.zip. hh_ais_pull v0.3 gains --local to run reduce() on it (next patch, after the file's columns
are seen). If AccessAIS rejects the request as over 2 GB, split by year.
### Hjort bias correction (EX)
No code change; Status wording for lopsided intervals.
