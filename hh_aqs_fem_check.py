"""hh_aqs_fem_check.py v0.1 -- CEAR CS 8903, 2026-10-10 (chat v1.0.13)
The FRM/FEM leg, read on its own terms. AQS site 13-051-1002 (32.0908 N, 81.1302 W) runs a Teledyne T640
(FEM, 1 h, POC 3) and an R&P 2025 FRM (24 h, POC 1); site 13-051-0021 runs O3. 1002 sits inside the west-side
receptor cluster, so it is the only regulatory-grade PM2.5 series that can be set against delta_s.
Input: met/aqs_hourly_chatham_v1.csv (hh_aqs_pull.py reduce) + met/ksav_hourly.csv. AQS lag: data end 2026-09-01,
so post26 here is 15 Jul .. 31 Aug (48 d) and every comparator is cut to the same calendar span.
Outputs: met/aqs_fem_1002_windows_v1.csv (window means, port-sector 320-020 and non-port, night 00-06 ET),
         met/aqs_fem_1002_did_v1.csv (daily-mean DiD 2026 vs 2025, 4000 day-bootstrap draws, seed 8905).
NOT yet done here: HMS smoke-hour exclusion (hh_windows_v2 shows 72 smoke h in post26, 0 in ctrl25/pre26) --
join hh_hourly_v2.csv smoke flag before any TeX number is asserted from this table.
"""
import sys, numpy as np, pandas as pd
AQS = sys.argv[1] if len(sys.argv) > 1 else "met/aqs_hourly_chatham_v1.csv"
KSAV = sys.argv[2] if len(sys.argv) > 2 else "met/ksav_hourly.csv"
r = pd.read_csv(AQS, parse_dates=["datetime_gmt"], dtype={"site": str, "param": str})
pm = r[(r.param == "88101") & (r.duration == "1 HOUR") & (r.site == "1002")].dropna(subset=["value"]).copy()
k = pd.read_csv(KSAV, parse_dates=["hour"])[["hour", "drct", "ws_ms"]]
m = pm.merge(k, left_on="datetime_gmt", right_on="hour", how="left")
m["port"] = (m.drct >= 320) | (m.drct < 20); m["tl"] = m.datetime_gmt.dt.tz_convert("America/New_York")
def span(a, b): return (m.datetime_gmt >= pd.Timestamp(a, tz="UTC")) & (m.datetime_gmt < pd.Timestamp(b, tz="UTC"))
W = {"jul15-aug31_2024": span("2024-07-15", "2024-09-01"), "ctrl25_jul15-aug31_2025": span("2025-07-15", "2025-09-01"),
     "post26_jul15-aug31_2026": span("2026-07-15", "2026-09-01"), "may27-jul14_2025": span("2025-05-27", "2025-07-15"),
     "pre26_may27-jul14_2026": span("2026-05-27", "2026-07-15")}
rows = []
for lab, mask in W.items():
    s = m[mask]
    rows.append(dict(window=lab, n_h=len(s), mean=s.value.mean(), median=s.value.median(), p90=s.value.quantile(.9),
                     mean_port=s[s.port].value.mean(), n_port=int(s.port.sum()), mean_nonport=s[~s.port].value.mean(),
                     mean_night_00_06=s[s.tl.dt.hour.between(0, 6)].value.mean()))
pd.DataFrame(rows).round(3).to_csv("met/aqs_fem_1002_windows_v1.csv", index=False)
d = m.set_index("datetime_gmt").value.resample("D").mean()
segs = {"p26": d["2026-05-27":"2026-07-14"].dropna(), "q26": d["2026-07-15":"2026-08-31"].dropna(),
        "p25": d["2025-05-27":"2025-07-14"].dropna(), "q25": d["2025-07-15":"2025-08-31"].dropna()}
rng = np.random.default_rng(8905); bs = []
for _ in range(4000):
    mm = {k_: rng.choice(v.values, len(v)).mean() for k_, v in segs.items()}
    bs.append((mm["q26"] - mm["p26"]) - (mm["q25"] - mm["p25"]))
bs = np.array(bs)
did = pd.DataFrame([dict(stat="DiD_daily_mean_2026_vs_2025", est=(segs["q26"].mean() - segs["p26"].mean()) - (segs["q25"].mean() - segs["p25"].mean()),
                         lo=np.percentile(bs, 2.5), hi=np.percentile(bs, 97.5), p_lt0=(bs < 0).mean(),
                         n_days=",".join(f"{k_}={len(v)}" for k_, v in segs.items()), smoke_excluded="no (pending hh_hourly_v2 flag)")])
did.round(3).to_csv("met/aqs_fem_1002_did_v1.csv", index=False)
print(pd.DataFrame(rows).round(2).to_string()); print(did.round(3).to_string())
