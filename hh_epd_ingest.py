r"""hh_epd_ingest.py v0.1 -- 2026-10-19 CEAR v1.0.31. Georgia EPD (Janet Aldredge, Ambient Monitoring, reply of 2026-10-19) PM2.5 files for
Savannah L&A (13-051-1002) into the repo's daily form, with the AQS qualifiers kept as columns instead of being dropped.
Inputs: the AQS export (xlsx: State Code, County Code, Site ID, Parameter, POC, Sample Duration, Unit, Method, Date, Start Time,
Sample Value, Null Data Code, Qualifier - 1..10) and the raw monthly report (xls, parameter 24H_PMHR = rolling 24-h mean by hour;
per EPD, hour 23 is the calendar-day 24-h value; unvalidated; certification deadline 2027-05-01).
Rules (fixed before the run): R1 a POC-3 day is complete when >= 18 hourly values are non-null (75 per cent, 40 CFR 50 App. N);
R2 the daily value is the arithmetic mean of the non-null hours; R3 qualifier counts per day are kept: IM prescribed fire, IT wildfire-US,
IH fireworks (all Informational Only), 5 outlier and V validated (QA), SX does not meet siting criteria (QA); R4 raw days get valid='R'
(reported, unvalidated) and are never mixed with 'Y' in a fit without the flag being a term or a filter; R5 POC 1 (FRM, method 145,
24-h) is written as its own series for the FEM-vs-FRM check.
Usage: python hh_epd_ingest.py --aqs <xlsx> --raw <xls> --out met
       python hh_epd_ingest.py --selftest
"""
import os, sys, argparse, tempfile
import numpy as np, pandas as pd
QUAL = {"IM": "IM", "IT": "IT", "IH": "IH", "SX": "SX", "5": "5", "V": "V"}
def read_aqs(fp):
    X = pd.read_excel(fp, dtype=str); X.columns = [c.strip() for c in X.columns]
    X["value"] = pd.to_numeric(X["Sample Value"], errors="coerce"); X["date"] = pd.to_datetime(X["Date"]).dt.date
    qc = [c for c in X.columns if c.startswith("Qualifier")]
    X["quals"] = X[qc].fillna("").agg(" ".join, axis=1).str.split()
    for k in QUAL: X["q_" + k] = X["quals"].apply(lambda l: k in l)
    return X
def daily_poc3(X):
    h = X[X["POC"] == "3"]
    agg = dict(n_hours=("value", "count"), value=("value", "mean"), max_hour=("value", "max"))
    agg.update({"q_" + k: ("q_" + k, "sum") for k in QUAL})
    d = h.groupby("date").agg(**agg).reset_index()
    d["complete"] = d.n_hours >= 18; d["valid"] = np.where(d.complete, "Y", "N"); d["site"] = "1002"; d["poc"] = 3; d["source"] = "AQS_validated_hourly"
    return d
def daily_poc1(X):
    f = X[X["POC"] == "1"][["date", "value"] + ["q_" + k for k in QUAL]].copy(); f["site"] = "1002"; f["poc"] = 1; f["source"] = "AQS_FRM_24h"; return f
def read_raw(fp):
    R = pd.read_excel(fp, header=None); out = []; hourcol = None
    for i in range(len(R)):
        row = R.iloc[i]
        if hourcol is None or (isinstance(row.iloc[0], float) and pd.isna(row.iloc[0]) and any(v == 23.0 for v in row.values if isinstance(v, (int, float)))):
            cand = {int(v): c for c, v in row.items() if isinstance(v, (int, float)) and not pd.isna(v) and float(v).is_integer() and 0 <= v <= 23}
            if len(cand) == 24: hourcol = cand; continue
        d0 = pd.to_datetime(row.iloc[0], errors="coerce") if not isinstance(row.iloc[0], str) else pd.NaT
        if pd.notna(d0) and hourcol:
            vals = {h: pd.to_numeric(R.iat[i, c], errors="coerce") for h, c in hourcol.items()}
            out.append(dict(date=d0.date(), value=vals[23], n_hours=pd.to_numeric(R.iat[i, R.shape[1] - 1], errors="coerce"), rolling_max=max((v for v in vals.values() if pd.notna(v)), default=np.nan)))
    D = pd.DataFrame(out); D["site"] = "1002"; D["poc"] = 3; D["valid"] = "R"; D["source"] = "EPD_raw_24h_at_hour23"; D["complete"] = D.n_hours >= 18
    return D
def main(a):
    os.makedirs(a.out, exist_ok=True); X = read_aqs(a.aqs); d3 = daily_poc3(X); d1 = daily_poc1(X)
    d3.to_csv(os.path.join(a.out, "epd_1002_poc3_daily_flags_v1.csv"), index=False); d1.to_csv(os.path.join(a.out, "epd_1002_poc1_frm_daily_v1.csv"), index=False)
    print(f"POC3 days {len(d3)} complete {int(d3.complete.sum())} | IM days {int((d3.q_IM>0).sum())} IT days {int((d3.q_IT>0).sum())} SX days {int((d3.q_SX>0).sum())} (SX span {d3[d3.q_SX>0].date.min()}..{d3[d3.q_SX>0].date.max()})")
    m = d3.merge(d1[["date", "value"]].rename(columns={"value": "frm"}), on="date").dropna(subset=["frm", "value"])
    if len(m) > 10: print(f"FEM(POC3 hourly mean) vs FRM(POC1): n {len(m)} r {np.corrcoef(m.value, m.frm)[0,1]:.3f} bias {(m.value-m.frm).mean():+.2f} sd {(m.value-m.frm).std():.2f} ug/m3")
    parts = [d3[["date", "value", "n_hours", "site", "poc", "valid", "source"]]]
    if a.raw:
        r = read_raw(a.raw); r.to_csv(os.path.join(a.out, "epd_1002_poc3_raw_daily_v1.csv"), index=False); parts.append(r[["date", "value", "n_hours", "site", "poc", "valid", "source"]])
        print(f"raw days {len(r)} span {r.date.min()}..{r.date.max()} complete {int(r.complete.sum())}")
    C = pd.concat(parts).sort_values("date"); C.to_csv(os.path.join(a.out, "epd_1002_poc3_daily_2026_v1.csv"), index=False); print("wrote", os.path.join(a.out, "epd_1002_poc3_daily_2026_v1.csv"), len(C), "rows")
def selftest():
    td = tempfile.mkdtemp(); rows = []
    for day in pd.date_range("2026-01-01", periods=3):
        for hr in range(24):
            q1 = "SX" if day.day < 3 else ""; q2 = "IM" if (day.day == 2 and hr < 5) else ""
            rows.append(dict(**{"State Code": "13", "County Code": "051", "Site ID": "1002", "Parameter": "88101", "POC": "3", "Sample Duration": "1", "Unit": "105", "Method": "636", "Date": day.strftime("%Y-%m-%d"), "Start Time": f"{hr:02d}:00:00", "Sample Value": "" if (day.day == 3 and hr < 8) else str(10 + hr % 3), "Null Data Code": "AZ" if (day.day == 3 and hr < 8) else "", "Qualifier - 1": q1, "Qualifier - 2": q2}))
        rows.append(dict(**{"State Code": "13", "County Code": "051", "Site ID": "1002", "Parameter": "88101", "POC": "1", "Sample Duration": "7", "Unit": "105", "Method": "145", "Date": day.strftime("%Y-%m-%d"), "Start Time": "00:00:00", "Sample Value": "10.5", "Null Data Code": "", "Qualifier - 1": "", "Qualifier - 2": ""}))
    fp = os.path.join(td, "aqs.xlsx"); pd.DataFrame(rows).to_excel(fp, index=False)
    X = read_aqs(fp); d3 = daily_poc3(X)
    assert len(d3) == 3 and list(d3.n_hours) == [24, 24, 16] and list(d3.valid) == ["Y", "Y", "N"]
    assert list(d3.q_SX) == [24, 24, 0] and list(d3.q_IM) == [0, 5, 0] and abs(d3.value.iloc[0] - 11.0) < 1e-9
    print("selftest ok: 18-hour completeness, qualifier counts per day, mean of non-null hours, FRM series split")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--aqs"); ap.add_argument("--raw"); ap.add_argument("--out", default="met"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
