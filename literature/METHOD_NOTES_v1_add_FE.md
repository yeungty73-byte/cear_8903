## METHOD_NOTES add FE -- 2026-10-18 20:05 CDT (21:05 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 19:35 CDT: opening windows failed on column names; AIS 2024-01 monthly download started
AQS daily file columns are 'Date Local', 'Arithmetic Mean', 'Site Num', 'Sample Duration', 'POC', 'Observation Count', ...; my guessed
snake_case names were wrong and the script raised instead of listing columns. patch_openwin_v011.py: names matched after dropping case,
spaces and punctuation; --filter COL=VALUE (repeatable) before the daily mean; a missing column prints the available names and stops.
Rule for the PM2.5 run, fixed now: hold the series to one sample duration ('Sample Duration=24-HR BLK AVG') and to Event Type 'None' or
'Included' as the aggregation audit did, then the daily mean over POCs; site identity by 'Site Num' (0021, 1002, 0109, ...). KSAV hourly
columns are unknown to me; the run block prints them first and the wind run follows with the right names (the daily mean of hourly wind
speed is the placebo series).
AIS 2024-01 monthly: download started at 19:35 CDT; about 10 GB; through autopush, so the M1 and M2 lines arrive by commit.
### From reading EQ: tau as a selected model, not a parameter
hh_opening_windows reports tau_mode and tau_share; by Clyde-Lee the per-draw grid choice is model selection inside the bootstrap, so the
Status line of any opening panel states the decay scale only when tau_share >= 0.5 and otherwise 'decay scale unresolved'. Written here
before the first real run.
### Directive audit
The failure was a column-name guess made without checking the file; the fix lists columns on a miss so the next guess is not needed.
