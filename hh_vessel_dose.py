"""hh_vessel_dose.py v0.1 -- 2026-10-11 CEAR v1.0.16
The vessel-side dose beside the SO2 record at AQS 13-051-1002 (L&A). Inputs: open_data/gpa/gpa_vessel_calls_fy2022_2026.csv
(calls by terminal per GPA fiscal year, Jul-Jun), open_data/gpa/gpa_savannah_monthly_teu_2003_2026.csv, met/so2_monthly_v1.csv
(hourly SO2 reduced by month: share of hours >= MDL 2 ppb, p99). Fiscal-year calls are spread evenly over the twelve months of the
fiscal year (the only public resolution); that is a step function, not a monthly count, and is labelled so.
Outputs: met/vessel_dose_monthly_v1.csv (month, OT calls/month, GCT calls/month, TEU, SO2 share >= MDL, p99) and
met/vessel_dose_regimes_v1.csv (the SO2 regimes read off the monthly table, each with its mean share, p99, OT and GCT calls per month,
TEU per month). Reading rule: a dose series explains an air series only if the air changes when the dose changes; here the regimes
are defined on the air and the dose is read inside them.
Usage: python hh_vessel_dose.py
"""
import os, numpy as np, pandas as pd
REGIMES = [('2024-01', '2024-08', 'quiet, pre-episode'), ('2024-09', '2025-02', 'episode: share 0.32-0.89, p99 to 44.9'),
           ('2025-03', '2025-07', 'quiet'), ('2025-08', '2025-09', 'lay-berth months: share 0.16-0.19, p99 14-21'),
           ('2025-10', '2026-08', 'floor: share <= 0.04, p99 <= 3.1')]

def fy_of(ym):
    y, m = int(ym[:4]), int(ym[5:]); return y + 1 if m >= 7 else y

def main():
    V = pd.read_csv('open_data/gpa/gpa_vessel_calls_fy2022_2026.csv').set_index('fiscal_year')
    T = pd.read_csv('open_data/gpa/gpa_savannah_monthly_teu_2003_2026.csv')[['ym', 'teu_total']]
    S = pd.read_csv('met/so2_monthly_v1.csv').rename(columns={'month': 'ym'})
    S = S[S.n_h >= 300].copy()
    M = S.merge(T, on='ym', how='left')
    M['fy'] = M.ym.map(fy_of)
    M['ot_calls_per_month'] = M.fy.map(V.ocean_terminal) / 12.0
    M['gct_calls_per_month'] = M.fy.map(V.garden_city_terminal) / 12.0
    M = M[['ym', 'fy', 'n_h', 'share_ge_mdl', 'p99', 'mean_ge_mdl', 'teu_total', 'ot_calls_per_month', 'gct_calls_per_month']]
    M['regime'] = ''
    for a, b, lab in REGIMES:
        M.loc[(M.ym >= a) & (M.ym <= b), 'regime'] = f'{a}..{b}'
    os.makedirs('met', exist_ok=True)
    M.round(4).to_csv('met/vessel_dose_monthly_v1.csv', index=False)
    R = M[M.regime != ''].groupby('regime').agg(months=('ym', 'size'), share_ge_mdl=('share_ge_mdl', 'mean'), p99_mean=('p99', 'mean'),
                                              p99_max=('p99', 'max'), ot_calls_pm=('ot_calls_per_month', 'mean'),
                                              gct_calls_pm=('gct_calls_per_month', 'mean'), teu_pm=('teu_total', 'mean')).reset_index()
    R['label'] = R.regime.map({f'{a}..{b}': lab for a, b, lab in REGIMES})
    R.round(3).to_csv('met/vessel_dose_regimes_v1.csv', index=False)
    pd.set_option('display.width', 220)
    print(R.round(3).to_string(index=False))
    x = M.dropna(subset=['teu_total', 'ot_calls_per_month'])
    print('corr(share_ge_mdl, OT calls/month) =', round(np.corrcoef(x.share_ge_mdl, x.ot_calls_per_month)[0, 1], 3),
          '| corr(share, GCT calls/month) =', round(np.corrcoef(x.share_ge_mdl, x.gct_calls_per_month)[0, 1], 3),
          '| corr(share, TEU) =', round(np.corrcoef(x.share_ge_mdl, x.teu_total)[0, 1], 3), '| n =', len(x))

if __name__ == '__main__':
    main()
