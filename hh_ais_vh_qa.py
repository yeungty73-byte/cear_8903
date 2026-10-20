r"""hh_ais_vh_qa.py v0.1 -- 2026-10-20 CEAR v1.0.32 (turn 4). Receiver-gap QA for the vessel-hour table (met\ais_vh_hourly_<year>_v2.csv).
Why (METHOD_NOTES GB, rule G1). A full receiver outage removes hours (caught by hours_present < 20 in hh_ais_pm_2023_v02); a partial outage
keeps the hour but thins the messages: week 1 shows 2023-01-04 11:00-12:00 UTC at 530-589 msgs against ~1300 in the neighbouring hours while
the vessel-hour counts hold, because one report per vessel per hour suffices for presence. Under the MarineCadastre one-record-per-minute
cap, a hotelling vessel yields ~19 msgs per vessel-hour (3-min reports) and a transit vessel ~47 (part-hour presence), so msgs per vessel-hour
is a stable rate whose collapse flags a thinned hour.
G1  flag an hour when msgs / (vh_transit + vh_hotel) < --frac (default 0.5) of that day's median rate; write met\ais_vh_qa_<year>_v1.csv
    (hour, rate, day_median, flag) and print the flagged hours per day; hh_ais_pm_2023_v02 should treat a day with >= --maxflag (default 4)
    flagged hours like a day with hours_present < 20: dropped, never imputed.
Usage: python hh_ais_vh_qa.py met\ais_vh_hourly_2023_v2.csv [--frac 0.5] [--maxflag 4] | --selftest
"""
import sys, os, argparse
import numpy as np, pandas as pd
def qa(A, frac=0.5, maxflag=4):
    A = A.copy(); A["hour"] = pd.to_datetime(A["hour"], utc=True)
    H = A.groupby("hour").agg(msgs=("msgs", "sum"), vh=("vh_transit", "sum"), vhh=("vh_hotel", "sum")); H["vh"] += H.vhh; H["rate"] = H.msgs / H.vh.clip(lower=1)
    H["day"] = H.index.tz_convert(None).normalize(); H["day_median"] = H.groupby("day").rate.transform("median"); H["flag"] = H.rate < frac * H.day_median
    D = H.groupby("day").flag.sum().rename("n_flagged"); D = D.to_frame(); D["drop_day"] = D.n_flagged >= maxflag
    return H.drop(columns=["vhh", "day"]), D
def selftest():
    hrs = pd.date_range("2023-01-04", periods=48, freq="h", tz="UTC"); rows = []
    for h in hrs:
        thin = h.day == 4 and 11 <= h.hour <= 12
        rows.append(dict(hour=h, cls="cargo", vh_transit=2, vh_hotel=8, vh_unknown=0, msgs=int((2 * 47 + 8 * 19) * (0.4 if thin else 1.0))))
    H, D = qa(pd.DataFrame(rows)); assert int(H.flag.sum()) == 2 and not D.drop_day.any(), (H.flag.sum(), D)
    rows2 = [dict(r, msgs=int(r["msgs"] * (0.3 if r["hour"].day == 5 and r["hour"].hour < 6 else 1))) for r in rows]
    H2, D2 = qa(pd.DataFrame(rows2)); assert D2.loc[pd.Timestamp("2023-01-05"), "drop_day"] and not D2.loc[pd.Timestamp("2023-01-04"), "drop_day"], D2
    print("selftest ok: two thinned hours flagged, day kept; six thinned hours -> day dropped (G1)")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("path"); ap.add_argument("--frac", type=float, default=0.5); ap.add_argument("--maxflag", type=int, default=4); a = ap.parse_args()
    H, D = qa(pd.read_csv(a.path), a.frac, a.maxflag); yr = os.path.basename(a.path).split("_")[3]
    H.to_csv(os.path.join(os.path.dirname(a.path), f"ais_vh_qa_{yr}_v1.csv")); print(f"{len(H)} hours, {int(H.flag.sum())} flagged (< {a.frac} x day median rate); days to drop: {int(D.drop_day.sum())}")
    print(H[H.flag].round(1).to_string()); print(D[D.n_flagged > 0].to_string())
