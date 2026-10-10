"""hh_tada_extract_summary.py v0.2 -- CEAR v1.0.12, 2026-10-10 (reconstruction)
Forensic note. v0.1 ran on 2026-10-09 (chat v1.0.8) on the Drakewell bulk extract and produced five met tables. Three were
pushed in commit 626651c (tada_extract_coverage_v1, tada_extract_window_summary_v1, tada_site_coordinates_v1). Two were
delivered as attachments only, with the script, under "NOT in this push -- commit locally":
  met/tada_extract_monthly_weekday_heavy_v1.csv   (cited by tab:tadawin derivation: 510138 548 -> 285 Nov->Dec 2025; 519216 drift)
  met/tada_extract_weekly_heavy_2026_v1.csv       (cited: Parkway/Grange step in week of 13-19 Jul; Louisville 319 -> 310; Feb min 177)
Neither the script nor the two CSVs were committed, and the sandbox that held them was wiped. hh_preliminary_analysis.tex has
cited both paths since v7.49. v0.2 reconstructs them from the same inputs with the definitions the citing text implies; the
quoted values reproduce where the input files were present at reconstruction (Louisville 319.0 -> 309.8 across tau, Feb 2026
176.8, Parkway week of 13 Jul 7,577.6).
Definitions. heavy := FHWA class 8-13 (F8..F13), all directions summed per calendar day; weekday := Mon-Fri.
  monthly: per station x calendar month, mean weekday heavy/day and mean weekday 24h total, with weekday count.
  weekly 2026: per station x Mon-Sun week (labelled by Monday), mean weekday heavy/day with weekday count; weeks with < 3
  weekdays are kept but flagged (weekdays column) -- the TeX minima quote full weeks only.
Usage: python hh_tada_extract_summary.py [tada_raw/drakewell/0000*.csv] [met]
"""
import sys, glob, os, pandas as pd
def load(f):
    d = pd.read_csv(f)
    if 'F1' not in d.columns or 'Statistic' not in d.columns: return None
    d = d[d.Statistic.astype(str).str.match(r'\d{4}-\d{2}-\d{2}')].copy(); d['date'] = pd.to_datetime(d.Statistic)
    for c in [f'F{i}' for i in range(8, 14)] + ['24hr Total']: d[c] = pd.to_numeric(d[c], errors='coerce')
    d['heavy'] = d[[f'F{i}' for i in range(8, 14)]].sum(1)
    return d.groupby('date').agg(heavy=('heavy', 'sum'), total=('24hr Total', 'sum'))
def main(src_glob, out_dir):
    H = {}
    for f in sorted(glob.glob(src_glob)):
        g = load(f)
        if g is not None and len(g): H[os.path.basename(f)[6:12]] = g
    mrows, wrows = [], []
    for s, g in H.items():
        wk = g[g.index.dayofweek < 5]
        m = wk.groupby(wk.index.to_period('M')).agg(h=('heavy', 'mean'), t=('total', 'mean'), n=('heavy', 'size'))
        for p, r in m.iterrows():
            mrows.append(dict(station=s, month=str(p), weekdays=int(r.n), weekday_heavy_mean=round(r.h, 1), weekday_total_mean=round(r.t, 1)))
        w26 = wk[wk.index.year == 2026].groupby(pd.Grouper(freq='W-SUN')).agg(h=('heavy', 'mean'), n=('heavy', 'size'))
        for d, r in w26.iterrows():
            if r.n > 0:
                wrows.append(dict(station=s, week_starting=(d - pd.Timedelta(days=6)).date().isoformat(), week_ending=d.date().isoformat(),
                                  weekdays=int(r.n), weekday_heavy_mean=round(r.h, 1)))
    pd.DataFrame(mrows).to_csv(os.path.join(out_dir, 'tada_extract_monthly_weekday_heavy_v1.csv'), index=False)
    pd.DataFrame(wrows).to_csv(os.path.join(out_dir, 'tada_extract_weekly_heavy_2026_v1.csv'), index=False)
    print('stations', len(H), '| monthly rows', len(mrows), '| weekly rows', len(wrows))
if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'tada_raw/drakewell/0000*.csv', sys.argv[2] if len(sys.argv) > 2 else 'met')
