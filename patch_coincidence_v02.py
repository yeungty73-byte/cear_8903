#!/usr/bin/env python
"""patch_coincidence_v02.py -- hh_traffic_coincidence.py v0.1 -> v0.2: --block-days k resamples k consecutive days per block (circular),
so the paired bootstrap honours the 48-61 h dependence of the hourly anomaly (tab:acf) instead of one-day blocks; outputs carry _k{k}_v2.
Idempotent; every edit reports. Run after: for %k in (1 3 5) do python hh_traffic_coincidence.py --block-days %k"""
P = "hh_traffic_coincidence.py"; s = open(P, encoding="utf-8").read()
E = [('"""hh_traffic_coincidence.py v0.1 (2026-10-16, CEAR v1.0.25)', '"""hh_traffic_coincidence.py v0.2 (2026-10-16, CEAR v1.0.25; --block-days)'),
     ('PORT = (320, 20);', 'BLOCK_DAYS = 1\nPORT = (320, 20);'),
     ('        g = df.iloc[np.concatenate([idx[ud[i]] for i in rng.integers(0, len(ud), len(ud))])]',
      '        g = df.iloc[np.concatenate([idx[ud[(s0 + j) % len(ud)]] for s0 in rng.integers(0, len(ud), -(-len(ud) // BLOCK_DAYS)) for j in range(BLOCK_DAYS)])]'),
     ('R.to_csv("met/hh_traffic_coincidence_v1.csv", index=False); V.to_csv("met/hh_traffic_coincidence_verdict_v1.csv", index=False)',
      'R.to_csv(f"met/hh_traffic_coincidence_k{BLOCK_DAYS}_v2.csv", index=False); V.to_csv(f"met/hh_traffic_coincidence_verdict_k{BLOCK_DAYS}_v2.csv", index=False); print("block days:", BLOCK_DAYS)'),
     ('ap.add_argument("--selftest", action="store_true"); a = ap.parse_args();',
      'ap.add_argument("--selftest", action="store_true"); ap.add_argument("--block-days", type=int, default=1); a = ap.parse_args(); BLOCK_DAYS = a.block_days;')]
if "v0.2 (2026-10-16" in s: print("already v0.2")
else:
    for o, n in E:
        c = s.count(o)
        if c != 1: raise SystemExit("anchor %r found %d times -- nothing written" % (o[:60], c))
        s = s.replace(o, n)
    open(P, "w", encoding="utf-8").write(s); print("hh_traffic_coincidence.py -> v0.2 (5 edits)")
