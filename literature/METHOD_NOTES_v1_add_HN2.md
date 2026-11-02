# METHOD_NOTES_v1_add_HN2.md — lane HN, CEAR v1.0.39, 2026-11-01 20:55 CST (21:55 ET)
Private speech.

## HN-M5  Run fault and repair (rule I1: header from the inventory, never assumed)
TL run 20:4x CST: KeyError 'time_utc'. My loader assumed a long panel (site, time_utc, var). The inventory row for hh_hourly_v2.csv and hh_hourly_v2_columns.txt show a WIDE panel: hour_utc, pm25_{hudson,ogeecheeton,tybee,woodville}, pm25loc_*, pm25a_*, pm25b_*, drct, sknt, ws_ms, u_ms, v_ms, tmpf, relh, calm, solar_elev, pg_class, fromport_{ogeecheeton,hudson,woodville}, excess_{ogeecheeton,hudson,woodville}, no2_{ogeecheeton,hudson,woodville,tybee}, win, date_local, smoke. SO2 is not in this panel (it lives in the AQS 1002 tables), so --vars so2 was wrong as well.
Repair: patch_tensor_topology_v011.py adds build_tensor_wide (melts <var>_<site>), prints the header first, auto-selects wide when --sitecol is absent, and adds a wide fixture to the self-test. Verified natively on the fixture: sites [a,b], tensor (2,48,2), the planted NaN preserved, structural absence {no2: [b]} recorded. Prefix matching is exact on '<var>_' so pm25 does not swallow pm25loc/pm25a/pm25b.
Consequence for axes.json on the real panel: excess has Tybee as a structural absence (Tybee is the reference site), which the directive-2 rule records rather than zero-fills; the response filtration on excess therefore runs on three sites and its H1 is vacuous.
Still open: SO2 enters through met/aqs_daily or the AQS hourly pull as a separate --panel run once a long-format hourly SO2 file is named from the inventory.
