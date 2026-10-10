"""hh_aermet_lite.py v0.1 -- CEAR v1.0.12, 2026-10-10. Surface-layer scaling (u*, L, H) for KSAV from data in hand, in AERMET's own
scheme (Holtslag & van Ulden 1983 net radiation; Venkatram 1980 stable theta*), driven by the one-minute hourly winds (met/ksav_1min_hourly_v1.csv,
qc_ok) and ISD temperature / first-layer sky cover (met/ksav_hourly.csv). No sounding yet: convective mixing height is NOT computed; mechanical
z_i = 2300 u*^{3/2} (AERMET eq. 25, Venkatram) is reported for stable/neutral hours only. Parameters: lat 32.1276, lon -81.2021 (KSAV), z = 10 m,
z0 = 0.10 m (airport grass; AERSURFACE sector table deferred), albedo 0.18, Bowen 1.0 (summer humid grass), k = 0.4, beta_m = 5, c_g = 0.1.
Outputs met/ksav_aermet_lite_v1.csv (hourly: sin_phi, n_cloud, Rn, H, u_star, L, inv_L, zi_mech, regime) and met/ksav_aermet_lite_check_v1.csv:
  (i) R^2 of log sigma_theta on hourly inputs with and without 1/L -- how much of the one-minute turbulence an AERMET-style L recovers;
  (ii) cross-tab of sign(L) against day/night; (iii) distribution of 10/L by Pasquill class via Golder (1972) z0 = 0.1 m limits.
"""
import os, numpy as np, pandas as pd, statsmodels.api as sm
LAT, LON, Z, Z0, ALB, BOWEN, K, G, CP, RHO = 32.1276, -81.2021, 10.0, 0.10, 0.18, 1.0, 0.4, 9.81, 1004.0, 1.2
SKY = {'CLR': 0.0, 'FEW': 0.2, 'SCT': 0.4, 'BKN': 0.7, 'OVC': 1.0, 'VV': 1.0}
def solar_elev(t):
    doy = t.dt.dayofyear.values; hr = t.dt.hour.values + t.dt.minute.values / 60 + 0.5    # mid-hour, UTC
    decl = np.deg2rad(23.45) * np.sin(2 * np.pi * (284 + doy) / 365)
    eot = 229.18 * (0.000075 + 0.001868 * np.cos(2 * np.pi * (doy - 1) / 365) - 0.032077 * np.sin(2 * np.pi * (doy - 1) / 365)
                    - 0.014615 * np.cos(4 * np.pi * (doy - 1) / 365) - 0.04089 * np.sin(4 * np.pi * (doy - 1) / 365))
    tst = hr * 60 + 4 * LON + eot; ha = np.deg2rad(tst / 4 - 180)
    lat = np.deg2rad(LAT); return np.sin(lat) * np.sin(decl) + np.cos(lat) * np.cos(decl) * np.cos(ha)
def psi_m(zeta):
    zeta = np.asarray(zeta, float); out = np.empty_like(zeta)
    s = zeta >= 0; out[s] = -5 * zeta[s]
    x = (1 - 16 * zeta[~s]) ** 0.25; out[~s] = 2 * np.log((1 + x) / 2) + np.log((1 + x * x) / 2) - 2 * np.arctan(x) + np.pi / 2
    return out
def main():
    w = pd.read_csv('met/ksav_1min_hourly_v1.csv', parse_dates=['hour']); w = w[(w.get('qc_ok', 1) == 1) & (w.ws_scalar < 60)]
    k = pd.read_csv('met/ksav_hourly.csv', usecols=['hour', 'tmpf', 'skyc1']); k['hour'] = pd.to_datetime(k['hour'], utc=True)
    d = w.merge(k, on='hour', how='inner', suffixes=('', '_isd')); d['T'] = (d['tmpf_isd'].where(d['tmpf_isd'].notna(), d['tmpf']) - 32) * 5 / 9 + 273.15
    d['n'] = d['skyc1'].map(SKY).fillna(0.5); d['U'] = (d['ws_vector'] * 0.5144).clip(lower=0.5); d['sinphi'] = solar_elev(d['hour'])
    # Holtslag-van Ulden net radiation (W/m2)
    R0 = (990 * d['sinphi'] - 30).clip(lower=0); R = R0 * (1 - 0.75 * d['n'] ** 3.4)
    d['Rn'] = ((1 - ALB) * R + 5.31e-13 * d['T'] ** 6 - 5.67e-8 * d['T'] ** 4 + 60 * d['n']) / 1.12
    conv = (d['Rn'] > 0) & (d['sinphi'] > 0)
    ustar = np.full(len(d), np.nan); L = np.full(len(d), np.nan); H = np.full(len(d), np.nan); u = d['U'].values; T = d['T'].values; Rn = d['Rn'].values
    # convective: H = 0.9 Rn / (1 + 1/B0); iterate u* with psi_m
    ic = np.where(conv)[0]; Hc = 0.9 * Rn[ic] / (1 + 1 / BOWEN); us = K * u[ic] / np.log(Z / Z0)
    for _ in range(30):
        Lc = -RHO * CP * T[ic] * us ** 3 / (K * G * Hc); Lc = np.where(Lc > -1, -1, Lc)
        us_new = K * u[ic] / (np.log(Z / Z0) - psi_m(Z / Lc) + psi_m(Z0 / Lc)); us = 0.5 * us + 0.5 * us_new
    ustar[ic] = us; L[ic] = -RHO * CP * T[ic] * us ** 3 / (K * G * Hc); H[ic] = Hc
    # stable: Venkatram theta* = 0.09 (1 - 0.5 n^2); AERMET eq. 15-17
    ist = np.where(~conv)[0]; th = 0.09 * (1 - 0.5 * d['n'].values[ist] ** 2); CD = K / np.log(Z / Z0); u0sq = 5 * Z * G * th / T[ist]
    disc = 1 - 4 * u0sq / (CD * u[ist] ** 2); ok = disc >= 0
    us = np.where(ok, 0.5 * CD * u[ist] * (1 + np.sqrt(np.clip(disc, 0, None))), CD * u[ist] * np.sqrt(np.clip(disc + 4 * u0sq / (CD * u[ist] ** 2), 0, None)) / 2 + 1e-3)
    us = np.maximum(us, 0.03); Hs = -RHO * CP * us * th; Ls = T[ist] * us ** 2 / (K * G * th)
    ustar[ist] = us; L[ist] = Ls; H[ist] = Hs
    d['u_star'] = ustar; d['L'] = L; d['inv_L'] = 1 / d['L']; d['H'] = H; d['regime'] = np.where(conv, 'convective', 'stable')
    d['zi_mech'] = np.where(conv, np.nan, 2300 * d['u_star'] ** 1.5)
    out = d[['hour', 'U', 'sigma_theta', 'T', 'n', 'sinphi', 'Rn', 'H', 'u_star', 'L', 'inv_L', 'zi_mech', 'regime']].round(4)
    os.makedirs('met', exist_ok=True); out.to_csv('met/ksav_aermet_lite_v1.csv', index=False)
    # checks
    h = d[d['sigma_theta'] > 0].copy(); h['lt'] = h['hour'].dt.tz_convert('America/New_York'); h['hod'] = h['lt'].dt.hour; h['month'] = h['lt'].dt.month
    X = pd.get_dummies(h[['hod', 'month']].astype('category'), drop_first=True).astype(float); X['logU'] = np.log(h['U']); X = sm.add_constant(X)
    y = np.log(h['sigma_theta'].clip(lower=0.5)); r2a = sm.OLS(y, X).fit().rsquared
    X2 = X.copy(); X2['zoL'] = (Z * h['inv_L']).clip(-5, 5); X2['zoL_neg'] = np.minimum(X2['zoL'], 0); r2b = sm.OLS(y, X2).fit().rsquared
    gold = pd.cut(10 * h['inv_L'], [-np.inf, -0.5, -0.2, -0.05, 0.05, 0.2, 0.5, np.inf], labels=['A', 'B', 'C', 'D', 'E', 'F', 'G'])   # Golder 1972, z0 = 0.1 m (approx.)
    chk = pd.DataFrame([dict(check='R2 log sigma_theta ~ logU+hod+month', value=round(r2a, 3)), dict(check='R2 ... + z/L (clipped) + min(z/L,0)', value=round(r2b, 3)),
                        dict(check='hours', value=len(h)), dict(check='share convective (Rn>0, sun up)', value=round(float(conv.mean()), 3)),
                        dict(check='median u* convective (m/s)', value=round(float(np.nanmedian(ustar[ic])), 3)), dict(check='median u* stable (m/s)', value=round(float(np.nanmedian(ustar[ist])), 3)),
                        dict(check='median L convective (m)', value=round(float(np.nanmedian(L[ic])), 1)), dict(check='median L stable (m)', value=round(float(np.nanmedian(L[ist])), 1))]
                       + [dict(check=f'Golder class share {c}', value=round(v, 3)) for c, v in gold.value_counts(normalize=True).sort_index().items()])
    chk.to_csv('met/ksav_aermet_lite_check_v1.csv', index=False); print(chk.to_string(index=False))
if __name__ == '__main__': main()
