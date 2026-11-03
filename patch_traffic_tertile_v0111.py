"""patch_traffic_tertile_v0111.py -- lane HN, 2026-11-03 10:20 CST (11:20 ET). hh_traffic_tertile_response_v1.py v1.1 -> v1.1.1.
Cause (TL run 0b575373): --within-hod returned TOO-THIN (137/161 common hours in the low tertile) with an absurd contrast of -0.87: the per-hour
percentile ranks were computed over ALL days of each clock hour, and weekend hours (excluded from the eligible set) occupy the low third of every
hour's rank, so the eligible low tertile was nearly empty and its pairwise distances fell to the d = 1 sentinel. Fix: rank within hour-of-day over
eligible hours only (H.where(elig)). Native check on a 60-day fixture with weekday counts 10x weekend (eligible = weekday 06-19): v1.1 low tertile 43 hours / high 280;
v1.1.1 low 196 / high 210 (ties at the thirds account for the remainder). Anchored, idempotent."""
import sys
p = 'hh_traffic_tertile_response_v1.py'; s = open(p, encoding='utf-8').read()
if 'H.where(elig).groupby' in s: print('already v1.1.1'); sys.exit(0)
A = "        rank = H.groupby(loc.hour).rank(pct=True); q = np.array([1 / 3, 2 / 3])\n"
B = "        rank = H.where(elig).groupby(loc.hour).rank(pct=True); q = np.array([1 / 3, 2 / 3])   # v1.1.1: ranks over eligible hours only\n"
assert s.count(A) == 1, 'anchor changed'
s = s.replace(A, B).replace('v1.1 10:05 CST:', 'v1.1 10:05 CST; v1.1.1 10:20 CST ranks over eligible hours only:')
open(p, 'w', encoding='utf-8', newline='').write(s); print('patched -> v1.1.1')
