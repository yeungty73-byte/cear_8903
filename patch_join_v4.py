"""patch_join_v4.py -- 2026-10-11 CEAR v1.0.16. Derive hh_hourly_join.py v4 from v3 by asserted anchor edits (same discipline as the
TeX builds). Changes: (1) CALIB_SITE hudson -> ogeecheeton (Hudson Hill's B channel reads 0.47-0.64 of A; met/west_sensor_health_monthly_v1);
(2) the PORT comment no longer says APPROXIMATE: P = (32.1300, -81.1450) is Def. 1.3 of the TeX and the same point used by
met/tada_station_coords_v1 and hh_source_split.py, with the half-width sensitivity already in SECTOR_SENS; (3) channel-A-only and
channel-B-only corrected series carried through to hh_hourly_v2.csv as pm25a_<site>, pm25b_<site>, so wv and hh can be re-fitted on one
laser; (4) a missingness-by-wind-sector table (share of hours with no valid PM per site, by window and port/other sector) written to
hh_missing_by_sector_v1.csv beside the join outputs, which is the test of the ignorable-missingness assumption the DiD makes.
Usage: python patch_join_v4.py   (run in the repo root; edits hh_hourly_join.py in place; keeps a _v3_backup copy)
"""
import shutil, sys
P = 'hh_hourly_join.py'
t = open(P, encoding='utf-8').read()
assert '# hh_hourly_join v3 -' in t and 'v4' not in t[:400], 'file is not v3'
shutil.copy(P, 'hh_hourly_join_v3_backup.py')
E = [
 ('# hh_hourly_join v3 - DATA ASSEMBLY',
  '# hh_hourly_join v4 (2026-10-11, chat v1.0.16): CALIB_SITE -> ogeecheeton; PORT comment corrected; pm25a_/pm25b_ single-channel\n'
  '#   series; hh_missing_by_sector_v1.csv. v3 (2026-10-11): KSAV -1 h shift. Details in patch_join_v4.py.\n'
  '# hh_hourly_join v3 - DATA ASSEMBLY'),
 ('LA_SITE, CALIB_SITE = "1002", "hudson"', 'LA_SITE, CALIB_SITE = "1002", "ogeecheeton"  # v4: hudson B/A 0.47-0.64 (met/west_sensor_health_monthly_v1)'),
 ('PORT = {"GCT": (32.1300, -81.1450)}  # APPROXIMATE - verify on a map and edit',
  'PORT = {"GCT": (32.1300, -81.1450)}  # P of Def. 1.3 (TeX); same point as met/tada_station_coords_v1 and hh_source_split.py; SECTOR_SENS carries the half-width sensitivity'),
 ('        rows.append(d[["site", "hour", "cf1", "humidity_a", "temperature_a", "ab_ok"]])',
  '        d["cf1_a"], d["cf1_b"] = a, b\n        rows.append(d[["site", "hour", "cf1", "cf1_a", "cf1_b", "humidity_a", "temperature_a", "ab_ok"]])'),
 ('    pa["pm25"] = np.where(pa.valid, correct(pa.cf1, pa.humidity_a), np.nan)',
  '    pa["pm25"] = np.where(pa.valid, correct(pa.cf1, pa.humidity_a), np.nan)\n'
  '    okab = pa.humidity_a.between(0, 100)\n'
  '    pa["pm25_a"] = np.where(okab & pa.cf1_a.notna() & (pa.cf1_a <= 300), correct(pa.cf1_a, pa.humidity_a), np.nan)\n'
  '    pa["pm25_b"] = np.where(okab & pa.cf1_b.notna() & (pa.cf1_b <= 300), correct(pa.cf1_b, pa.humidity_a), np.nan)'),
 ('    H = W.join(WL).join(met[["drct", "sknt", "ws_ms", "u_ms", "v_ms", "tmpf", "relh", "calm", "solar_elev", "pg_class"]])',
  '    WA = pa.pivot_table(index="hour", columns="site", values="pm25_a"); WA.columns = [f"pm25a_{c}" for c in WA.columns]\n'
  '    WB = pa.pivot_table(index="hour", columns="site", values="pm25_b"); WB.columns = [f"pm25b_{c}" for c in WB.columns]\n'
  '    H = W.join(WL).join(WA).join(WB).join(met[["drct", "sknt", "ws_ms", "u_ms", "v_ms", "tmpf", "relh", "calm", "solar_elev", "pg_class"]])'),
 ('    H.to_csv(D + "hh_hourly_v2.csv")',
  '    H.to_csv(D + "hh_hourly_v2.csv")\n'
  '    # v4: missingness by wind sector -- the DiD treats missing hours as ignorable; this table says whether a receptor drops out\n'
  '    #     preferentially in port-sector hours. share_missing = hours with no valid PM / hours in the cell.\n'
  '    mrows = []\n'
  '    for s in HH:\n'
  '        for w in ("ctrl25", "pre26", "post26"):\n'
  '            for fp in (True, False):\n'
  '                m = (H.win == w) & (H[f"fromport_{s}"] == fp)\n'
  '                mrows.append({"site": s, "win": w, "fromport": fp, "hours": int(m.sum()),\n'
  '                              "share_missing": round(float(H.loc[m, f"pm25_{s}"].isna().mean()), 4) if m.any() else np.nan})\n'
  '    MS = pd.DataFrame(mrows)\n'
  '    MS.to_csv(D + "hh_missing_by_sector_v1.csv", index=False)\n'
  '    print("\\nmissing share by window x sector (a port-sector excess of missing hours is non-ignorable):")\n'
  '    print(MS.pivot_table(index=["site", "win"], columns="fromport", values="share_missing").round(3).to_string())'),
]
for a, b in E:
    assert t.count(a) == 1, f'anchor not found once: {a[:70]!r} ({t.count(a)})'
    t = t.replace(a, b)
open(P, 'w', encoding='utf-8').write(t)
print('hh_hourly_join.py patched to v4; backup hh_hourly_join_v3_backup.py; edits:', len(E))
