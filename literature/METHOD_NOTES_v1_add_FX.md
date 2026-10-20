## METHOD_NOTES add FX -- 2026-10-20 05:15 CDT (06:15 EDT) (CEAR v1.0.31)  [private]
### Correction: KSAV was guessed, not read
TL's correction stands: the inventory (bigcsv_profile_v1, inventory_3roots) was attached and the met\ksav_YYYY.csv files are IEM ASOS
exports -- station, valid, lon, lat, elevation, tmpf, dwpf, relh, drct, sknt, gust, p01i, alti, mslp, vsby, skyc1, skyl1, wxcodes --
yet v0.1 wrote a column-name guesser and it failed on 'valid'. v0.1.1 reads the file as it is: valid (UTC), drct, sknt (knots), p01i
(inches), KSAV days with fewer than 18 observations dropped. Rule written for myself as much as for the script: before any join is
coded, the column header of every input is printed from the inventory or from the file, never assumed (rule I1; it joins the
'index before mirroring' family).
### V7, the day convention
The AIS hours are UTC and the IEM 'valid' is UTC, so both exposures aggregate to the UTC day; the 1002 daily PM is the EST day. The
five-hour offset is stated beside the result, and --shift 1 refits with the PM day moved one day; a verdict enters the TeX only if it
holds at shift 0 and shift 1. The hourly join (hh_hourly_join) is the right instrument where it exists; this is the daily one.
