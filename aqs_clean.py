import os, glob
import numpy as np, pandas as pd

D = r"C:\Users\TimothyLeung" + "\\"
AQ = D + "airq\\"
# AQS daily summary carries several rows per monitor-day (sample duration x pollutant standard x event_type; AQS API
# docs). One row per site-param-POC-day: duration -> DUR_PREF, standard -> STD_PREF, event_type -> EVT_PREF.
# Metric: PM 24-hr mean; SO2 daily max 1-hr; O3 daily max 8-hr (ppm).
# Teledyne T640 PM2.5 (EPA notice 16 May 2024; AQS PM2.5 advisory): 236/238 = raw unaligned (exclude);
# 736/738 = EPA-aligned data under a new POC (2017 - mid-2023); 636/638 = on-instrument alignment (mid-2023 on).
# Completeness, by pollutant:
#   PM2.5 / PM10 : 40 CFR 50 App. N 4.2 - every calendar quarter >= 75% of SCHEDULED samples; schedule (1/3/6-day)
#                  inferred per site-param-quarter from the modal gap between sample dates.
#   O3           : 40 CFR 50 App. U - >= 75% of days in the state O3 monitoring season in a year (Georgia: March 1 -
#                  October 31, 40 CFR 58 App. D Table D-3 and AQS ozone-season table).
#   SO2          : 40 CFR 50 App. T - a day is complete with >= 75% of hours (18 of 24) reported; a quarter is
#                  complete with >= 75% complete days; a year needs all four quarters. POCs are not combined.
EXCLUDE_METHODS = {"88101": {"236", "238"}, "88502": {"236", "238"}}
POC_PRIORITY = {("1002", "88101"): ["23", "3", "1"]}
O3_SEASON = (3, 10)
SO2_MIN_HOURS = 18
DUR_PREF = {"88101": ["24 HOUR", "24-HR BLK AVG", "1 HOUR"], "88502": ["24-HR BLK AVG", "1 HOUR"],
            "81102": ["24 HOUR"], "85101": ["24 HOUR", "24-HR BLK AVG", "1 HOUR"],
            "42401": ["1 HOUR"], "44201": ["8-HR RUN AVG BEGIN HOUR"], "42602": ["1 HOUR"], "42101": ["1 HOUR"]}
STD_PREF = {"88101": "PM25 24-hour 2024", "42401": "SO2 1-hour 2010", "44201": "Ozone 8-hour 2015",
            "81102": "PM10 24-hour 2006"}
EVT_PREF = ["Events Included", "No Events", "Concurred Events Excluded", "Events Excluded"]
NUM = ["arithmetic_mean", "first_max_value", "observation_count", "observation_percent", "aqi"]
MAXHR = ["42401", "44201", "42602", "42101"]
CAPTURE = 0.75

fs = sorted(f for f in glob.glob(AQ + "aqs_daily_*.csv") if "clean" not in os.path.basename(f))
d = pd.concat([pd.read_csv(f, dtype=str, low_memory=False) for f in fs], ignore_index=True)
for c in NUM:
    if c in d:
        d[c] = pd.to_numeric(d[c], errors="coerce").astype(float)
d["pollutant_standard"] = d.pollutant_standard.fillna("(none)")
d["event_type"] = (d["event_type"] if "event_type" in d else pd.Series("(n/a)", index=d.index)).fillna("(n/a)")
d["method_code"] = (d["method_code"] if "method_code" in d else pd.Series("", index=d.index)).fillna("")
d = d.drop_duplicates()
ex = np.array([m in EXCLUDE_METHODS.get(p, ()) for p, m in zip(d.parameter_code, d.method_code)])
print(f"rows {len(d)} | excluded per EPA T640 advisory: {int(ex.sum())}")
d = d[~ex]
site = ["site_number", "parameter_code", "poc", "date_local"]
d["_dr"] = [(DUR_PREF.get(p, []) + [s]).index(s) for p, s in zip(d.parameter_code, d.sample_duration)]
d["_sr"] = np.where(d.pollutant_standard == d.parameter_code.map(STD_PREF), 0, 1)
d["_er"] = d.event_type.map({e: i for i, e in enumerate(EVT_PREF)}).fillna(9)
c = d.sort_values(site + ["_dr", "_sr", "_er"]).drop_duplicates(site, keep="first").drop(columns=["_dr", "_sr", "_er"])
c["value"] = np.where(c.parameter_code.isin(MAXHR), c.first_max_value, c.arithmetic_mean)
c["metric"] = np.where(c.parameter_code == "44201", "daily max 8-hr",
                       np.where(c.parameter_code.isin(MAXHR), "daily max 1-hr", "24-hr mean"))
c["yr"] = c.date_local.str[:4]

inv = c.groupby(["parameter_code", "site_number", "poc"]).agg(days=("value", "size"))
rank = {}
for (sn, pc), g in inv.reset_index().groupby(["site_number", "parameter_code"]):
    order = list(POC_PRIORITY.get((sn, pc), [])) or list(g.sort_values("days", ascending=False).poc)
    order += [p for p in g.poc if p not in order]
    rank.update({(sn, pc, p): i for i, p in enumerate(order)})
c["_rk"] = [rank[(a, b, p)] for a, b, p in zip(c.site_number, c.parameter_code, c.poc)]
first = c.sort_values(["site_number", "parameter_code", "date_local", "_rk"]).drop_duplicates(
    ["site_number", "parameter_code", "date_local"])
c["primary"] = c.index.isin(first.index)
c = c.drop(columns="_rk")
pri = c[c.primary].copy()
pri["dt"] = pd.to_datetime(pri.date_local)
pri["q"], pri["mo"] = pri.dt.dt.quarter, pri.dt.dt.month
# App. T complete-day test for SO2 (hourly observation count on the 1-hour daily row)
pri["day_ok"] = True
so2 = pri.parameter_code == "42401"
pri.loc[so2, "day_ok"] = pri.loc[so2, "observation_count"].fillna(0) >= SO2_MIN_HOURS
print(f"SO2 days with < {SO2_MIN_HOURS} hourly values: {int((so2 & ~pri.day_ok).sum())} of {int(so2.sum())} "
      f"(kept in means, not counted toward completeness)")

print("\nprimary series segments (POC/method, from..to, days):")
for (sn, pc), g in pri.sort_values("date_local").groupby(["site_number", "parameter_code"]):
    run = ((g.poc != g.poc.shift()) | (g.method_code != g.method_code.shift())).cumsum()
    s = g.groupby(run).agg(poc=("poc", "first"), m=("method_code", "first"), a=("date_local", "min"),
                           b=("date_local", "max"), n=("value", "size"))
    s = s[s.n >= 5]
    print(f" {sn} {pc}: " + "; ".join(f"POC {r.poc}/{r.m} {r.a}..{r.b} ({r.n})" for r in s.itertuples()))

rows = []
for (sn, pc, yr, q), g in pri[pri.parameter_code != "44201"].groupby(["site_number", "parameter_code", "yr", "q"]):
    gap = g.dt.sort_values().diff().dt.days.dropna()
    step = int(gap.mode().iloc[0]) if len(gap) else 1
    step = min([1, 3, 6], key=lambda s: abs(s - step))
    cal = sum(pd.Period(f"{yr}-{m:02d}").days_in_month for m in range(3 * q - 2, 3 * q + 1))
    n_ok = int(g.day_ok.sum())
    rows.append({"site_number": sn, "parameter_code": pc, "yr": yr, "q": q, "step": step, "n": len(g),
                 "n_complete_days": n_ok, "sched": round(cal / step), "capture": n_ok / (cal / step)})
Q = pd.DataFrame(rows)
qq = Q.pivot_table(index=["site_number", "parameter_code", "yr"], columns="q", values="capture")
qq = qq.reindex(columns=[1, 2, 3, 4]).fillna(0.0)
comp_q = (qq >= CAPTURE).all(axis=1)
o3 = pri[pri.parameter_code == "44201"]
o3_in = o3[o3.mo.between(*O3_SEASON)]
season_days = {yr: (pd.Timestamp(f"{yr}-{O3_SEASON[1]:02d}-01") + pd.offsets.MonthEnd(0) -
                    pd.Timestamp(f"{yr}-{O3_SEASON[0]:02d}-01")).days + 1 for yr in o3.yr.unique()}
o3c = o3_in.groupby(["site_number", "parameter_code", "yr"]).size().rename("n").reset_index()
o3c["capture"] = o3c.n / o3c.yr.map(season_days)
comp_o = o3c.set_index(["site_number", "parameter_code", "yr"]).capture >= CAPTURE
comp = pd.concat([comp_q, comp_o]).rename("complete")
cap = pd.concat([qq.round(2).add_prefix("cap_q"),
                 o3c.set_index(["site_number", "parameter_code", "yr"]).capture.round(3).rename("cap_season").to_frame()])

steps = Q.groupby(["site_number", "parameter_code", "yr"]).step.agg(lambda s: "/".join(sorted({str(x) for x in s})))
print("\nsampling schedule (days between samples) by year:")
print(steps.unstack("yr").fillna("").to_string())
print("\nozone season capture (Mar 1 - Oct 31; App. U needs >= 0.75 each year):")
print(o3c.pivot_table(index="site_number", columns="yr", values="capture").round(3).to_string())

keep = ["date_local", "yr", "site_number", "local_site_name", "latitude", "longitude", "parameter_code", "parameter",
        "poc", "primary", "sample_duration", "pollutant_standard", "event_type", "metric", "value", "units_of_measure",
        "observation_count", "observation_percent", "aqi", "method_code"]
c[[k for k in keep if k in c]].to_csv(AQ + "aqs_daily_clean.csv", index=False)
ann = pri.groupby(["site_number", "parameter_code", "yr"]).agg(days=("value", "size"), mean=("value", "mean"),
                                                                p98=("value", lambda s: s.quantile(0.98)))
ann = ann.join(comp).join(cap)
ann["complete"] = ann.complete.astype("boolean").fillna(False).astype(bool)
ann = ann.reorder_levels(["parameter_code", "site_number", "yr"]).sort_index()
print("\nannual mean, primary series (* = fails the completeness rule for that pollutant):")
dec = np.where(ann.index.get_level_values(0) == "44201", 3, 2)
lab = pd.Series([f"{v:.{k}f}" for v, k in zip(ann["mean"], dec)], index=ann.index) + np.where(ann.complete, "", "*")
print(lab.unstack("yr").fillna("").to_string())
bad = ann[~ann.complete].drop(columns=["mean", "p98"])
print("\nwhy flagged:")
print(bad.dropna(axis=1, how="all").round(2).to_string())

ov = pri[pri.parameter_code == "88101"].pivot_table(index="date_local", columns="site_number", values="value")
cols = list(ov.columns)
print("\nPM2.5 site overlaps:")
for i in range(len(cols)):
    for j in range(i + 1, len(cols)):
        pr = ov[[cols[i], cols[j]]].dropna()
        if len(pr) > 20:
            print(f" {cols[j]} - {cols[i]}: n={len(pr)} {pr.index.min()}..{pr.index.max()} r={pr.corr().iloc[0, 1]:.3f} "
                  f"mean diff={(pr[cols[j]] - pr[cols[i]]).mean():+.3f}")
ann.round(4).to_csv(AQ + "aqs_annual_clean.csv")
Q.to_csv(AQ + "aqs_quarter_capture.csv", index=False)
print("\nwrote airq\\aqs_daily_clean.csv, aqs_annual_clean.csv, aqs_quarter_capture.csv")
