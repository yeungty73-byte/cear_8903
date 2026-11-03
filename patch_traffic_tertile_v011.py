"""patch_traffic_tertile_v011.py -- lane HN, 2026-11-03 10:05 CST (11:05 ET). hh_traffic_tertile_response_v1.py v1.0 -> v1.1.
Cause: the first real run (6c4521b2) gave SUPPORTED (high heavy tertile more coherent, -0.071, 90 % (-0.135, -0.022)), but a native hour-of-day
control on the panel shows the mainland merge scale moves by 0.08 across clock hours alone (night 0.076, 06-09 0.089, 10-14 0.109, 15-19 0.153,
Hudson decoupling in the afternoon). An unmatched heavy tertile is partly a clock-hour tertile. v1.1 adds --within-hod (tertiles computed within
each local hour-of-day, so the contrast holds clock hour fixed), --dose volume (observed hourly volume beside the allocated heavy count), the
hour-of-day mix of each tertile in the output, and warning-free parsing (explicit date format; sum(axis=1)). Anchored, idempotent."""
import sys
p = 'hh_traffic_tertile_response_v1.py'; s = open(p, encoding='utf-8').read()
if 'within_hod' in s: print('already v1.1'); sys.exit(0)
R = [
("def analyse(df, traffic, sites=('hudson', 'ogeecheeton', 'tybee', 'woodville'), draws=300, seed=5):\n    sites = list(sites); t = pd.to_datetime(df['hour_utc'], utc=True); df = df.set_index(t)\n    H = traffic['heavy_alloc'].reindex(df.index); loc = df.index.tz_convert('America/New_York')\n    day = (loc.hour >= 6) & (loc.hour <= 19) & (loc.dayofweek < 5); elig = day & H.notna().values & ~df['smoke'].values\n    q = H[elig].quantile([1 / 3, 2 / 3]).values; tert = {'low': elig & (H.values <= q[0]), 'mid': elig & (H.values > q[0]) & (H.values <= q[1]), 'high': elig & (H.values > q[1])}\n",
 "def analyse(df, traffic, sites=('hudson', 'ogeecheeton', 'tybee', 'woodville'), draws=300, seed=5, dose='heavy_alloc', within_hod=False):\n    sites = list(sites); t = pd.to_datetime(df['hour_utc'], utc=True); df = df.set_index(t)\n    H = traffic[dose].reindex(df.index); loc = df.index.tz_convert('America/New_York')\n    day = (loc.hour >= 6) & (loc.hour <= 19) & (loc.dayofweek < 5); elig = day & H.notna().values & ~df['smoke'].values\n    if within_hod:   # v1.1 (HN-M32): tertiles within each local hour-of-day, so the contrast is not a contrast of clock hours\n        rank = H.groupby(loc.hour).rank(pct=True); q = np.array([1 / 3, 2 / 3])\n        tert = {'low': elig & (rank.values <= 1 / 3), 'mid': elig & (rank.values > 1 / 3) & (rank.values <= 2 / 3), 'high': elig & (rank.values > 2 / 3)}\n    else:\n        q = H[elig].quantile([1 / 3, 2 / 3]).values; tert = {'low': elig & (H.values <= q[0]), 'mid': elig & (H.values > q[0]) & (H.values <= q[1]), 'high': elig & (H.values > q[1])}\n    hod_mix = {k: {int(h): int(c) for h, c in pd.Series(loc.hour[v]).value_counts().sort_index().items()} for k, v in tert.items()}\n"),
("    return dict(min_common_mainland_hours=thin, allocated_heavy_flag='H_t = hourly volume x daily heavy share; allocated, not observed', tertile_cuts=q.tolist(), eligible_hours=int(elig.sum()), tertiles=res,\n",
 "    return dict(dose=dose, within_hod=within_hod, hour_of_day_mix=hod_mix, min_common_mainland_hours=thin, allocated_heavy_flag='H_t = hourly volume x daily heavy share; allocated, not observed' if dose == 'heavy_alloc' else 'observed hourly total volume', tertile_cuts=q.tolist(), eligible_hours=int(elig.sum()), tertiles=res,\n"),
("ap.add_argument('--draws', type=int, default=300); a = ap.parse_args()", "ap.add_argument('--draws', type=int, default=300); ap.add_argument('--dose', default='heavy_alloc', choices=['heavy_alloc', 'volume']); ap.add_argument('--within-hod', dest='within_hod', action='store_true'); a = ap.parse_args()"),
("r = analyse(df, tr, draws=a.draws); json.dump", "r = analyse(df, tr, draws=a.draws, dose=a.dose, within_hod=a.within_hod); json.dump"),
("    r = analyse(df, tr, draws=30); assert", "    r = analyse(df, tr, draws=30); r2 = analyse(df, tr, draws=10, within_hod=True, dose='volume'); assert r2['within_hod'] and set(r2['tertiles']) == {'low', 'mid', 'high'}; assert"),
("d['heavy_share'] = d[HEAVY].sum(1)", "d['heavy_share'] = d[HEAVY].sum(axis=1)"),
("d = d[pd.to_datetime(d['Statistic'], errors='coerce').notna()].copy(); d['date'] = pd.to_datetime(d['Statistic'])", "d = d[pd.to_datetime(d['Statistic'], format='%Y-%m-%d', errors='coerce').notna()].copy(); d['date'] = pd.to_datetime(d['Statistic'], format='%Y-%m-%d')"),
("hh_traffic_tertile_response_v1.py -- lane HN, 2026-11-03 09:40 CST", "hh_traffic_tertile_response_v1.py v1.1 -- lane HN, 2026-11-03 09:40 CST; v1.1 10:05 CST: --within-hod, --dose volume, hour_of_day_mix, warning-free parsing"),
]
for a, b in R: assert s.count(a) == 1, 'anchor changed: ' + a[:60]
for a, b in R: s = s.replace(a, b)
open(p, 'w', encoding='utf-8', newline='').write(s); print('patched -> v1.1')
