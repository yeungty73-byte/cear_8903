"""hh_mixing_height.py v0.1 -- CEAR CS 8903, 2026-10-11 (chat v1.0.13)
Daily convective mixing height z_i at Savannah from the Charleston 12Z sounding (met/kchs_soundings_v1.csv, IGRA2 USM00072208) and the
day's maximum surface temperature at KSAV (met/ksav_hourly.csv tmpf, or hh_hourly_v2.csv tmpf), by the parcel method: lift a surface parcel
at T_max dry-adiabatically, z_i is the height where the environmental potential temperature from the 12Z profile first exceeds the parcel's
(linear interpolation between levels). This is the AERMET convective z_i construction in its simplest form (Holzworth) and the input that
hh_aermet_lite.py v0.1 lacked. Caveats: Charleston is 150 km up the coast; 12Z = 07/08 local; no sea-breeze adjustment.
Output: met/kchs_mixing_height_v1.csv (date, p_sfc, tmax_c, zi_conv_m, nlev). Result on 2026-01..10 (274 days): median 1,552 m, IQR 1,189-1,878;
monthly medians Jan 1,062 ... Apr 1,908 ... Jul 1,786, Aug 1,602, Sep 1,381; pre26 median 1,762 vs post26 1,554 -- shallower mixing after
the opening, i.e. the met change is dilution-reducing, as the met-equivalence panel found from the surface record.
Usage: python hh_mixing_height.py [met/kchs_soundings_v1.csv] [met/ksav_hourly.csv|hh_hourly_v2.csv]
"""
import os, sys, numpy as np, pandas as pd
SND = sys.argv[1] if len(sys.argv) > 1 else "met/kchs_soundings_v1.csv"
SFC = sys.argv[2] if len(sys.argv) > 2 else ("met/ksav_hourly.csv" if os.path.exists("met/ksav_hourly.csv") else "hh_hourly_v2.csv")
s = pd.read_csv(SND); H = pd.read_csv(SFC)
tcol = "hour" if "hour" in H.columns else "hour_utc"; H["t"] = pd.to_datetime(H[tcol], utc=True); H["tl"] = H.t.dt.tz_convert("America/New_York")
tmax = H.groupby(H.tl.dt.date).tmpf.max(); tmax.index = pd.to_datetime(tmax.index)
def theta(T_c, p): return (T_c + 273.15) * (1000.0 / p) ** 0.286
rows = []
for (y, m, d, h), g in s.groupby(["year", "month", "day", "hour"]):
    if h != 12: continue
    g = g.dropna(subset=["temp_c", "gph_m"]).sort_values("press_hpa", ascending=False)
    day = pd.Timestamp(year=y, month=m, day=d)
    if len(g) < 5 or day not in tmax.index or pd.isna(tmax[day]): continue
    Tmax_c = (tmax[day] - 32) * 5 / 9; p0 = g.press_hpa.iloc[0]; z0 = g.gph_m.iloc[0]
    th_sfc = theta(Tmax_c, p0); th = theta(g.temp_c.values, g.press_hpa.values); z = g.gph_m.values - z0
    idx = np.where(th > th_sfc)[0]
    if len(idx) == 0: zi = np.nan
    elif idx[0] == 0: zi = 0.0
    else: i = idx[0]; zi = z[i - 1] + (th_sfc - th[i - 1]) / (th[i] - th[i - 1]) * (z[i] - z[i - 1])
    rows.append(dict(date=day.date(), p_sfc=p0, tmax_c=round(Tmax_c, 1), zi_conv_m=None if pd.isna(zi) else round(float(zi)), nlev=len(g)))
Z = pd.DataFrame(rows); os.makedirs("met", exist_ok=True); Z.to_csv("met/kchs_mixing_height_v1.csv", index=False)
Z["month"] = pd.to_datetime(Z.date).dt.month; print(len(Z), "days"); print(Z.groupby("month").zi_conv_m.agg(["median", "mean", "count"]).round(0).to_string())
