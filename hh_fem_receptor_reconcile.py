"""hh_fem_receptor_reconcile.py v0.1 -- CEAR CS 8903, 2026-10-10 (chat v1.0.13)
Does the receptor drop delta_s survive (a) a regulatory FEM 1 km away and (b) the choice of PurpleAir correction?
Inputs: hh_hourly_v2.csv (receptors raw pm25_*, corrected pm25loc_*, Tybee, smoke flag, windows) and the AQS T640 hourly
at 13-051-1002 (open_data/aqs/sample_88101_*.json or met/aqs_hourly_chatham_v1.csv).
Design: non-smoke hours only; windows cut to 15 Jul-31 Aug (AQS lag) for ctrl25/post26, pre26 as defined in the file;
common hours (receptor, Tybee and FEM all present); daily means of (X - Tybee) with 4000 day-bootstrap draws, seed 8905.
Outputs: met/aqs_fem_vs_receptors_v1.csv   Tybee-netted excess by window and its change, FEM and each receptor (corrected)
         met/aqs_fem_receptor_paired_v1.csv same-hour receptor minus FEM, and r, by window
         met/receptor_correction_sensitivity_v1.csv  og/hh/wv excess over Tybee under RAW vs LOC-corrected PurpleAir, by window
"""
import glob, json, os, sys, numpy as np, pandas as pd
H = sys.argv[1] if len(sys.argv) > 1 else "hh_hourly_v2.csv"
h = pd.read_csv(H); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True)
if os.path.exists("met/aqs_hourly_chatham_v1.csv"):
    a = pd.read_csv("met/aqs_hourly_chatham_v1.csv", parse_dates=["datetime_gmt"], dtype={"site": str, "param": str})
    a = a[(a.param == "88101") & (a.duration == "1 HOUR") & (a.site == "1002")].dropna(subset=["value"])
    fem = a.set_index("datetime_gmt")["value"].astype(float).rename("fem")
else:
    parts = [pd.DataFrame(json.load(open(f))["Data"]) for f in sorted(glob.glob("open_data/aqs/sample_88101_*.json") + glob.glob("sample_88101_*.json"))]
    a = pd.concat(parts); a = a[(a.sample_duration == "1 HOUR") & (a.site_number == "1002")].dropna(subset=["sample_measurement"])
    fem = a.assign(hour_utc=pd.to_datetime(a.date_gmt + " " + a.time_gmt, utc=True)).set_index("hour_utc")["sample_measurement"].astype(float).rename("fem")
m = h.merge(fem, left_on="hour_utc", right_index=True, how="left")
ns = m[~m.smoke.astype(bool)].copy()
def cut(d, y): return d[(d.hour_utc >= pd.Timestamp(f"{y}-07-15", tz="UTC")) & (d.hour_utc < pd.Timestamp(f"{y}-09-01", tz="UTC"))]
W = {"ctrl25": cut(ns, 2025), "post26": cut(ns, 2026), "pre26": ns[ns.win == "pre26"]}
rng = np.random.default_rng(8905)
def boot(sa, sb):
    if len(sa) < 5 or len(sb) < 5: return (np.nan,) * 4
    bs = np.array([rng.choice(sa.values, len(sa)).mean() - rng.choice(sb.values, len(sb)).mean() for _ in range(4000)])
    return sa.mean() - sb.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5), (bs < 0).mean()
series = {"FEM_1002": "fem", "og": "pm25loc_ogeecheeton", "hh": "pm25loc_hudson", "wv": "pm25loc_woodville"}
out = []
for lab, col in series.items():
    segs = {}
    for k, d in W.items():
        dd = d.dropna(subset=[col, "pm25loc_tybee", "fem"]).set_index("hour_utc")
        segs[k] = (dd[col] - dd["pm25loc_tybee"]).resample("D").mean().dropna()
    r1 = boot(segs["post26"], segs["ctrl25"]); r2 = boot(segs["post26"], segs["pre26"])
    out.append(dict(series=lab, excess_ctrl25=segs["ctrl25"].mean(), excess_post26=segs["post26"].mean(), excess_pre26=segs["pre26"].mean() if len(segs["pre26"]) else np.nan,
                    d_post_ctrl=r1[0], lo=r1[1], hi=r1[2], p_lt0=r1[3], d_post_pre=r2[0], lo2=r2[1], hi2=r2[2], p_lt0_pre=r2[3],
                    n_days=f"{len(segs['ctrl25'])}/{len(segs['post26'])}/{len(segs['pre26'])}", basis="loc-corrected minus loc-corrected Tybee; non-smoke; common FEM hours"))
pd.DataFrame(out).round(4).to_csv("met/aqs_fem_vs_receptors_v1.csv", index=False)
rows = []
for lab, col in series.items():
    if lab == "FEM_1002": continue
    for k, d in W.items():
        dd = d.dropna(subset=[col, "fem"]); rows.append(dict(series=lab, win=k, n_h=len(dd), x_minus_fem=(dd[col] - dd.fem).mean(), r=dd[col].corr(dd.fem)))
pd.DataFrame(rows).round(4).to_csv("met/aqs_fem_receptor_paired_v1.csv", index=False)
sens = []
for s in ["ogeecheeton", "hudson", "woodville"]:
    for k, d in W.items():
        dd = d.dropna(subset=[f"pm25loc_{s}", "pm25loc_tybee", f"pm25_{s}", "pm25_tybee"])
        if len(dd) == 0: continue
        sens.append(dict(site=s, win=k, n_h=len(dd), excess_raw=(dd[f"pm25_{s}"] - dd.pm25_tybee).mean(), excess_loc=(dd[f"pm25loc_{s}"] - dd.pm25loc_tybee).mean(),
                         site_raw=dd[f"pm25_{s}"].mean(), site_loc=dd[f"pm25loc_{s}"].mean(), tybee_raw=dd.pm25_tybee.mean(), tybee_loc=dd.pm25loc_tybee.mean(),
                         loc_over_raw_site=dd[f"pm25loc_{s}"].mean() / dd[f"pm25_{s}"].mean(), loc_over_raw_tybee=dd.pm25loc_tybee.mean() / dd.pm25_tybee.mean(), mean_relh=dd.relh.mean()))
pd.DataFrame(sens).round(4).to_csv("met/receptor_correction_sensitivity_v1.csv", index=False)
print(pd.DataFrame(out).round(2).to_string()); print(pd.DataFrame(rows).round(2).to_string()); print(pd.DataFrame(sens).round(2).to_string())
