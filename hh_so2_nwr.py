"""hh_so2_nwr.py v0.1.1 -- 2026-10-12 CEAR v1.0.17. Nonparametric wind regression (NWR) of SO2 at AQS 1002 on the 1002 resultant wind,
after Henry, Norris, Vedantham & Turner (2009), Environ. Sci. Technol. 43(11), 4090-4097, eqs 1, 4-6, 8-11 -- the same method the sector
scripts approximated with bins, now with its own uncertainty formulas and the blocked (day) bootstrap the paper validates them against (60 day-block replicates on source_on, episode and floor).
Objects (Henry 2009 notation): E[C | theta, u] = sum_i K1((theta-W_i)/sigma) K2((u-U_i)/h) C_i / sum_i K1 K2        (eq 1)
   f(theta,u) = (1/(N sigma h)) sum_i K1 K2                                                                        (eq 4)
   S(Theta,U) = integral over the sector of f(theta,u) E[C|theta,u] dtheta du = sector apportionment, in ppb       (eqs 5-6)
   var E (eq 8), var f (eq 9), var(fE) (eq 10), var S by Gaussian-correlated sum (eq 11); K1 Gaussian (FWHM 10 deg, sigma = 4.25 deg),
   K2 Epanechnikov (FWHM 1.5 km/h in the paper; here 0.5 m/s).
Inputs: met/aqs_hourly/h_42401_*.csv.gz (site 1002), h_61103_*, h_61104_* (1002 wind); the monthly p05 floor is subtracted first
(hh_so2_offset.py finding), and hours with corrected SO2 < 0.5 ppb are kept (Henry drops < 1 ppb; the floor removal makes that unnecessary).
Periods: 'source_on' 2024-01..2025-09 and 'floor' 2025-10..2026-08, plus the five regimes.
Outputs: met/so2_nwr_grid_v1.csv (period x theta(1 deg) x u(0.5 m/s): E, f, s2), met/so2_nwr_sector_v1.csv (period x 30-deg sector
centred on each degree: S ppb, share of period mean, 1-sigma from eq 11, 1-sigma from the day-block bootstrap, 1-sigma(E) at the peak),
and a printed table of the peaks with Henry's peak-vs-background test (eq 12).
v0.1.1: empty-cell guard (weight sum <= 1e-9 treated as empty) so eq 8 does not divide by an underflowed sum; results unchanged.
Usage: python hh_so2_nwr.py | python hh_so2_nwr.py selftest
"""
import os, sys, numpy as np, pandas as pd
from hh_store import read_gz_glob
KT = 0.514444; TZ = "America/New_York"; SIG = 10 / 2.3548; H = 0.5; UMAX = 8.0; SEED = 8905; NBOOT = 60; BOOT_PERIODS = {"source_on", "episode", "floor"}   # ~1-2 s per NWR evaluation; 60 x 3 periods ~ 10 min
PERIODS = {"source_on": ("2024-01", "2025-09"), "floor": ("2025-10", "2026-08"), "quiet_pre": ("2024-01", "2024-08"),
           "episode": ("2024-09", "2025-02"), "quiet_post": ("2025-03", "2025-07"), "layberth": ("2025-08", "2025-09")}
TH = np.arange(0, 360, 1.0); UU = np.arange(0.5, UMAX + 1e-9, 0.5)
CK1 = 1 / (2 * np.sqrt(np.pi)); CK2 = 0.6                               # integral of K^2: Gaussian, Epanechnikov
def angd(a, b): return (a - b + 180) % 360 - 180
def K1(x): return np.exp(-0.5 * x * x) / np.sqrt(2 * np.pi)
def K2(x): return np.where(np.abs(x) < 1, 0.75 * (1 - x * x), 0.0)
def load():
    so = read_gz_glob("met/aqs_hourly/h_42401_*.csv.gz", dtype={"site": str}); ws = read_gz_glob("met/aqs_hourly/h_61103_*.csv.gz", dtype={"site": str}); wd = read_gz_glob("met/aqs_hourly/h_61104_*.csv.gz", dtype={"site": str})
    def hourly(d, site, scale=1.0):
        d = d[d.site == site].copy(); d["t"] = pd.to_datetime(d.datetime_gmt, utc=True); return pd.to_numeric(d.value, errors="coerce").groupby(d.t).mean() * scale
    H_ = pd.DataFrame({"so2": hourly(so, "1002"), "ws": hourly(ws, "1002", KT), "wd": hourly(wd, "1002")})
    ym = H_.index.tz_convert(TZ).strftime("%Y-%m"); H_["ym"] = ym; H_["day"] = H_.index.tz_convert(TZ).strftime("%Y-%m-%d")
    H_ = H_.join(H_.groupby("ym").so2.quantile(0.05).rename("p05"), on="ym"); H_["c"] = H_.so2 - H_.p05
    return H_.dropna(subset=["c", "ws", "wd"])
def nwr(W, U, C):
    """E, f, varE, varf on the (TH, UU) grid; eqs 1, 4, 8, 9."""
    N = len(C); E = np.zeros((len(TH), len(UU))); F = np.zeros_like(E); VE = np.zeros_like(E); VF = np.zeros_like(E)
    for a, th in enumerate(TH):
        k1 = K1(angd(th, W) / SIG)
        for b, u in enumerate(UU):
            w = k1 * K2((u - U) / H); sw = w.sum()
            if sw <= 1e-9: E[a, b] = np.nan; F[a, b] = 0; VE[a, b] = np.nan; VF[a, b] = 0; continue
            e = (w * C).sum() / sw; E[a, b] = e; F[a, b] = sw / (N * SIG * H)
            VE[a, b] = CK1 * CK2 * (w * (C - e) ** 2).sum() / sw ** 2
            VF[a, b] = CK1 * CK2 * F[a, b] / (N * SIG * H)
    return E, F, VE, VF
def sectors(E, F, VE, VF, half=15.0):
    """S(Theta,U) for 30-deg sectors centred on each degree, all speeds (eqs 5-6, 10-11); returns S (ppb) and sd_S."""
    P = F * np.nan_to_num(E) * 1.0 * H                                    # f*E dtheta du with dtheta = 1 deg
    S2 = (VF * np.nan_to_num(E) ** 2 + np.nan_to_num(VE) * F ** 2) * (1.0 * H) ** 2
    s = np.sqrt(S2); S = np.zeros(len(TH)); V = np.zeros(len(TH))
    for a, th in enumerate(TH):
        idx = np.where(np.abs(angd(TH, th)) <= half)[0]
        S[a] = P[idx, :].sum()
        sa = s[idx, :].sum(axis=1)                                          # collapse speeds (uncorrelated across u in eq 11)
        dth = angd(TH[idx][:, None], TH[idx][None, :]); rho = np.exp(-0.5 * (dth / SIG) ** 2)
        V[a] = (sa[:, None] * sa[None, :] * rho).sum()
    return S, np.sqrt(V)
def run(Hdf, out=True, boot=NBOOT):
    rows_g, rows_s = [], []; rng = np.random.default_rng(SEED)
    for name, (a, b) in PERIODS.items():
        D = Hdf[(Hdf.ym >= a) & (Hdf.ym <= b)]
        if len(D) < 500: continue
        W, U, C = D.wd.values, D.ws.values, D.c.values; mean_c = C.mean()
        E, F, VE, VF = nwr(W, U, C); S, sdS = sectors(E, F, VE, VF)
        bs = []
        if boot and name in BOOT_PERIODS:
            days = D.day.values; ud = np.unique(days); idx_by_day = {d: np.where(days == d)[0] for d in ud}
            for _ in range(boot):
                pick = rng.choice(ud, len(ud)); ii = np.concatenate([idx_by_day[d] for d in pick])
                Eb, Fb, VEb, VFb = nwr(W[ii], U[ii], C[ii]); Sb, _ = sectors(Eb, Fb, VEb, VFb); bs.append(Sb)
            sdB = np.std(np.array(bs), axis=0)
        else: sdB = np.full(len(TH), np.nan)
        for a_, th in enumerate(TH):
            for b_, u in enumerate(UU):
                rows_g.append(dict(period=name, theta=th, u=u, E=E[a_, b_], f=F[a_, b_], sd_E=np.sqrt(VE[a_, b_]) if np.isfinite(VE[a_, b_]) else np.nan, n_h=len(D)))
            rows_s.append(dict(period=name, centre_deg=th, S_ppb=S[a_], share_of_mean=S[a_] / mean_c if mean_c > 0 else np.nan, sd_S_eq11=sdS[a_], sd_S_boot=sdB[a_], mean_c_ppb=mean_c, n_h=len(D)))
    G = pd.DataFrame(rows_g); Sdf = pd.DataFrame(rows_s)
    if out: os.makedirs("met", exist_ok=True); G.round(4).to_csv("met/so2_nwr_grid_v1.csv", index=False); Sdf.round(4).to_csv("met/so2_nwr_sector_v1.csv", index=False)
    return G, Sdf
def peaks(Sdf, period):
    s = Sdf[Sdf.period == period].set_index("centre_deg"); S = s.S_ppb.values; th = s.index.values
    ipk = [i for i in range(len(S)) if S[i] >= S[(i - 1) % len(S)] and S[i] >= S[(i + 1) % len(S)] and S[i] > 0.05 * S.max()]
    out = []
    for i in sorted(ipk, key=lambda k: -S[k])[:4]:
        j = int(np.argmin(np.roll(S, -i)[:90])); jb = (i + j) % len(S)                      # nearest background minimum within 90 deg ahead
        x, y = S[i], S[jb]; sx, sy = s.sd_S_eq11.values[i], s.sd_S_eq11.values[jb]
        sd = np.sqrt(max(sx ** 2 + sy ** 2 - 2 * sx * sy * np.exp(-0.5 * (angd(th[i], th[jb]) / SIG) ** 2), 1e-12)); z = (x - y) / sd
        out.append(dict(period=period, peak_deg=int(th[i]), S_ppb=round(x, 3), share=round(s.share_of_mean.values[i], 3), background_deg=int(th[jb]), z_peak_minus_bg=round(z, 2)))
    return pd.DataFrame(out)
def main():
    G, Sdf = run(load()); pd.set_option("display.width", 220)
    for p in PERIODS:
        if (Sdf.period == p).any(): print(f"== {p}: peaks of the 30-deg sector apportionment (eq 6), z of peak minus background (eq 12)"); print(peaks(Sdf, p).to_string(index=False))
    s = Sdf[Sdf.period == "source_on"]
    print("\nsource_on: 30-deg sector centred 25 deg: S =", round(float(s[s.centre_deg == 25].S_ppb.iloc[0]), 3), "ppb, share", round(float(s[s.centre_deg == 25].share_of_mean.iloc[0]), 3),
          "sd eq11", round(float(s[s.centre_deg == 25].sd_S_eq11.iloc[0]), 3), "sd boot", round(float(s[s.centre_deg == 25].sd_S_boot.iloc[0]), 3))
def selftest():
    r = np.random.default_rng(4); t = pd.date_range("2024-01-01", "2025-09-30 23:00", freq="h", tz="UTC"); n = len(t)
    wd = r.uniform(0, 360, n); ws = r.gamma(2, 1.2, n); c = r.gamma(0.8, 0.4, n)
    src = (np.abs(angd(wd, 25)) <= 8) & (ws > 1); c[src] += r.gamma(3, 5, src.sum())
    Hd = pd.DataFrame({"so2": c, "ws": ws, "wd": wd}, index=t); Hd["ym"] = t.tz_convert(TZ).strftime("%Y-%m"); Hd["day"] = t.tz_convert(TZ).strftime("%Y-%m-%d"); Hd["c"] = c; Hd["p05"] = 0
    G, Sdf = run(Hd, out=False, boot=20)
    pk = peaks(Sdf, "source_on"); assert abs(angd(pk.peak_deg.iloc[0], 25)) <= 5 and pk.z_peak_minus_bg.iloc[0] > 3, pk
    s = Sdf[Sdf.period == "source_on"]; r25 = s[s.centre_deg == 25].iloc[0]
    assert 0.5 < r25.sd_S_boot / r25.sd_S_eq11 < 2.0, (r25.sd_S_boot, r25.sd_S_eq11)                  # eq 11 within a factor 2 of the bootstrap (Henry Fig 7)
    print("selftest ok: peak at", int(pk.peak_deg.iloc[0]), "deg, z", pk.z_peak_minus_bg.iloc[0], "; sd eq11 vs boot", round(r25.sd_S_eq11, 3), round(r25.sd_S_boot, 3))
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
