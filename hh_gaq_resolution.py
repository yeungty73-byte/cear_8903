"""hh_gaq_resolution.py -- CEAR v1.0.12, 2026-10-10
Google Air Quality API history (met/gaq_hourly.csv; 5 sites x 720 h, pulled 10-10) read for what
hh_gaq_check.py (v7.70) did not test: (i) whether the fusion field resolves P, og, hh as distinct
cells at all, pollutant by pollutant; (ii) the multi-pollutant excess over Tybee (ty), i.e. whether
the field carries any port/ship marker (SO2) or only a road marker (NO2, CO) near the terminal.

Identity test: for each pollutant and hour, the number of distinct values among {P, og, hh, wv};
'all four equal' and pairwise-equal hour counts. A field that returns one value for three receptors
0.5-2 km apart cannot carry a within-sector contrast, whatever its hourly correlation.

Outputs
  met/gaq_grid_identity_v1.csv         pollutant, hours, all4_equal, P_eq_og, P_eq_hh, og_eq_hh, distinct_mean
  met/gaq_multipollutant_excess_v1.csv site, pollutant, mean, excess_vs_ty, corr_no2_co, corr_no2_o3
Units as delivered by the API: PM in ug/m3, gases in ppb.
"""
import sys, pandas as pd
src = sys.argv[1] if len(sys.argv) > 1 else 'met/gaq_hourly.csv'
g = pd.read_csv(src); g['t'] = pd.to_datetime(g['hour_utc'], utc=True)
pol = ['pm25', 'pm10', 'no2', 'co', 'o3', 'so2']
w = g.pivot_table(index='t', columns='site', values=pol).dropna()
rows = []
for p in pol:
    land = w[p][['P', 'og', 'hh', 'wv']]
    rows.append(dict(pollutant=p, hours=len(land),
                     all4_equal=int((land.nunique(axis=1) == 1).sum()),
                     P_eq_og=int((w[p]['P'] == w[p]['og']).sum()),
                     P_eq_hh=int((w[p]['P'] == w[p]['hh']).sum()),
                     og_eq_hh=int((w[p]['og'] == w[p]['hh']).sum()),
                     distinct_mean=round(land.nunique(axis=1).mean(), 2)))
ident = pd.DataFrame(rows); ident.to_csv('met/gaq_grid_identity_v1.csv', index=False)
rows = []
for s in ['P', 'og', 'hh', 'wv', 'ty']:
    d = w.xs(s, level=1, axis=1)
    for p in pol:
        rows.append(dict(site=s, pollutant=p, mean=round(d[p].mean(), 3),
                         excess_vs_ty=round((d[p] - w[p]['ty']).mean(), 3),
                         corr_no2_co=round(d['no2'].corr(d['co']), 2) if p == 'no2' else '',
                         corr_no2_o3=round(d['no2'].corr(d['o3']), 2) if p == 'no2' else ''))
ex = pd.DataFrame(rows); ex.to_csv('met/gaq_multipollutant_excess_v1.csv', index=False)
print(ident.to_string(index=False)); print(ex.to_string(index=False))
