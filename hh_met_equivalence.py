"""hh_met_equivalence.py v0.1 -- CEAR CS 8903, 2026-10-10 (chat v1.0.13)
Is the post-opening window meteorologically equivalent to its comparators, and how much of
delta_s could sector-mix alone produce?  KSAV ISD hourly (met/ksav_hourly.csv) + hh_sector_rose.csv.
Windows: post26 = 2026-07-15 + 79 d; ctrl25 = 2025-07-15 + 79 d; pre26 = 79 d before tau;
placebo = the same calendar window in 2008..2024.
(1) Dirichlet-multinomial on sector(12) x U-class(4) x stability(S/N/U) cells; posterior total
    variation TV(post26, ctrl25) against the consecutive-year TV reference 2008-09..2024-25.
(2) Sector-mix implied shift  m_s = sum_k (p_k^post - p_k^ref) a_{s,k}  with a_{s,k} the sector
    anomaly of hh_sector_rose.csv (first-order re-weighting bound on a met-driven drop), and the
    sector x stability version with anom_stable / anom_unstable.
(3) Marginal shares (port 320-020, afternoon onshore 060-180, calm < 0.5 m/s, stability proxy)
    with Jeffreys-Beta 95% intervals, and the 2008-2025 placebo envelope of the port share.
Stability proxy is Turner-like from solar elevation, sky cover and U (declared proxy, not AERMET).
Outputs: met/hh_met_equivalence_tv_v1.csv, met/hh_met_equivalence_mix_v1.csv,
         met/hh_met_equivalence_marginals_v1.csv.  Seed 8905.
Usage: python hh_met_equivalence.py [met/ksav_hourly.csv] [hh_sector_rose.csv]
"""
import sys, numpy as np, pandas as pd
KSAV = sys.argv[1] if len(sys.argv) > 1 else "met/ksav_hourly.csv"
ROSE = sys.argv[2] if len(sys.argv) > 2 else "hh_sector_rose.csv"
TAU = pd.Timestamp("2026-07-15", tz="UTC"); DAYS = 79; ND = 4000
rng = np.random.default_rng(8905)

df = pd.read_csv(KSAV, parse_dates=["hour"]).dropna(subset=["drct", "ws_ms"]).copy()
df["t"] = df["hour"].dt.tz_convert("America/New_York")
lat, lon = np.radians(32.13), -81.20
doy = df["hour"].dt.dayofyear.values; hutc = df["hour"].dt.hour.values + df["hour"].dt.minute.values / 60
decl = np.radians(23.44) * np.sin(2 * np.pi * (284 + doy) / 365)
eot = 9.87 * np.sin(4 * np.pi * (doy - 81) / 364) - 7.53 * np.cos(2 * np.pi * (doy - 81) / 364) - 1.5 * np.sin(2 * np.pi * (doy - 81) / 364)
ha = np.radians(15 * (hutc + lon / 15 + eot / 60 - 12))
elev = np.degrees(np.arcsin(np.sin(lat) * np.sin(decl) + np.cos(lat) * np.cos(decl) * np.cos(ha)))
day = elev > 0
U = df["ws_ms"].values; cloudy = np.isin(df["skyc1"].fillna("CLR").values, ["OVC", "BKN"])
ins = np.where(elev > 60, "S", np.where(elev > 35, "M", np.where(elev > 15, "W", "N")))
def pg(u, i, d, c):
    if d and i != "N":
        if i == "S": return "A" if u < 2 else ("B" if u < 5 else "C")
        if i == "M": return "B" if u < 3 else ("C" if u < 6 else "D")
        return "B" if u < 2 else ("C" if u < 5 else "D")
    if c: return "D" if u >= 3 else "E"
    return "F" if u < 3 else ("E" if u < 5 else "D")
df["pg"] = [pg(u, i, d, c) for u, i, d, c in zip(U, ins, day, cloudy)]
df["stab"] = df["pg"].map({"A": "U", "B": "U", "C": "U", "D": "N", "E": "S", "F": "S"})
df["sector"] = ((df["drct"] % 360) // 30).astype(int)
df["ucls"] = pd.cut(df["ws_ms"], [-0.01, 1.5, 3, 5, 99], labels=["U1", "U2", "U3", "U4"]).astype(str)
df["port"] = ((df["drct"] >= 320) | (df["drct"] < 20)).astype(int)
df["onshore_pm"] = ((df["drct"] >= 60) & (df["drct"] < 180) & df["t"].dt.hour.between(13, 20)).astype(int)
df["calm"] = (df["ws_ms"] < 0.5).astype(int)
df["cell"] = df["sector"].astype(str) + "_" + df["ucls"] + "_" + df["stab"]

def win(start):
    return (df["hour"] >= start) & (df["hour"] < start + pd.Timedelta(days=DAYS))
W = {"post26": win(TAU), "ctrl25": win(TAU - pd.DateOffset(years=1)), "pre26": (df["hour"] >= TAU - pd.Timedelta(days=DAYS)) & (df["hour"] < TAU)}
for y in range(2008, 2025): W[f"h{y}"] = win(pd.Timestamp(year=y, month=7, day=15, tz="UTC"))
cells = sorted(df["cell"].unique()); K = len(cells)
def counts(mask, col, cats): return df.loc[mask, col].value_counts().reindex(cats, fill_value=0).values
def draws(n, a0): return rng.dirichlet(n + a0, ND)
def tv(a, b): return 0.5 * np.abs(a - b).sum(1)

P = {k: draws(counts(m, "cell", cells), 1.0 / K) for k, m in W.items()}
hist = [f"h{y}" for y in range(2008, 2025)] + ["ctrl25"]
consec = np.array([tv(P[a], P[b]).mean() for a, b in zip(hist[:-1], hist[1:])])
allp = np.array([tv(P[a], P[b]).mean() for i, a in enumerate(hist) for b in hist[i + 1:]])
noise = tv(draws(counts(W["ctrl25"], "cell", cells), 1 / K), draws(counts(W["ctrl25"], "cell", cells), 1 / K))
tvrows = []
for a, b in [("post26", "ctrl25"), ("post26", "pre26"), ("pre26", "ctrl25")]:
    d = tv(P[a], P[b])
    tvrows.append(dict(pair=f"{a}_vs_{b}", K=K, tv_mean=d.mean(), tv_lo=np.percentile(d, 2.5), tv_hi=np.percentile(d, 97.5),
                       pct_among_all_hist_pairs=(allp < d.mean()).mean(), p_exceeds_consec_max=(d > consec.max()).mean()))
tvrows.append(dict(pair="consecutive_years_2008-2025", K=K, tv_mean=np.median(consec), tv_lo=consec.min(), tv_hi=consec.max(), pct_among_all_hist_pairs=np.nan, p_exceeds_consec_max=np.nan))
tvrows.append(dict(pair="sampling_noise_floor_ctrl25", K=K, tv_mean=noise.mean(), tv_lo=np.percentile(noise, 2.5), tv_hi=np.percentile(noise, 97.5), pct_among_all_hist_pairs=np.nan, p_exceeds_consec_max=np.nan))
pd.DataFrame(tvrows).round(4).to_csv("met/hh_met_equivalence_tv_v1.csv", index=False)

rose = pd.read_csv(ROSE)
PS = {k: draws(counts(m, "sector", list(range(12))), 1 / 12) for k, m in W.items()}
df["sec_stab"] = df["sector"].astype(str) + "_" + np.where(df["stab"] == "S", "S", "U")
ss_cats = [f"{k}_{s}" for k in range(12) for s in ("S", "U")]
PSS = {k: draws(counts(m, "sec_stab", ss_cats), 1 / 24) for k, m in W.items()}
mix = []
for site in ["ogeecheeton", "hudson", "woodville", "tybee"]:
    r = rose[rose.site == site].sort_values("sector_deg")
    a = r["anom"].values; a2 = np.column_stack([r["anom_stable"].values, r["anom_unstable"].values]).ravel()
    for ref in ["ctrl25", "pre26"]:
        d1 = (PS["post26"] - PS[ref]) @ a; d2 = (PSS["post26"] - PSS[ref]) @ a2
        mix.append(dict(site=site, ref=ref, mix_sector=d1.mean(), lo=np.percentile(d1, 2.5), hi=np.percentile(d1, 97.5), p_lt0=(d1 < 0).mean(),
                        mix_sector_x_stab=d2.mean(), lo2=np.percentile(d2, 2.5), hi2=np.percentile(d2, 97.5)))
pd.DataFrame(mix).round(4).to_csv("met/hh_met_equivalence_mix_v1.csv", index=False)

marg = []
for k in ["ctrl25", "pre26", "post26"]:
    m = W[k]; n = int(m.sum())
    for var in ["port", "onshore_pm", "calm", "stab_S", "stab_N", "stab_U"]:
        x = int(df.loc[m, var].sum()) if not var.startswith("stab") else int((df.loc[m, "stab"] == var[-1]).sum())
        b = rng.beta(x + .5, n - x + .5, ND)
        marg.append(dict(window=k, var=var, n=n, value=x / n, lo=np.percentile(b, 2.5), hi=np.percentile(b, 97.5)))
    marg.append(dict(window=k, var="ws_ms_mean", n=n, value=df.loc[m, "ws_ms"].mean(), lo=np.nan, hi=np.nan))
ps_hist = np.array([df.loc[W[h], "port"].mean() for h in hist])
marg.append(dict(window="placebo_2008-2025", var="port", n=len(hist), value=np.median(ps_hist), lo=ps_hist.min(), hi=ps_hist.max()))
pd.DataFrame(marg).round(4).to_csv("met/hh_met_equivalence_marginals_v1.csv", index=False)
np.save("met/_tv_post26_ctrl25_draws.npy", tv(P["post26"], P["ctrl25"])); np.save("met/_tv_consec.npy", consec); np.save("met/_tv_allpairs.npy", allp)
print(pd.DataFrame(tvrows).round(3).to_string()); print(pd.DataFrame(mix).round(3).to_string()); print(pd.DataFrame(marg).round(3).to_string())
