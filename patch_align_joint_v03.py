# patch_align_joint_v03.py -- 2026-10-23 CEAR v1.0.34 (turn 9). hh_align_joint v0.2 -> v0.3. Forced by the turn-8 week-block run: the size did not fall (og all 0.200, og weekdays 0.190,
# wv weekdays 0.310, hh weekdays 0.235) although the fixture's week-long shock did; and the weekday windows are the worst. The inflation is therefore not block length but the placebo
# itself: a shift of k days with k not a multiple of 7 misaligns the weekly cycle that count and receptor share (the hour x month anomaly removes no day-of-week structure), so the
# placebo world is not a no-response world but a wrong-weekday world, and its estimates scatter around a nonzero centre.
# Rules appended (nothing edited):
#   J7  --placebo-step 7 (default): placebo shifts are whole weeks, k in {7, 14, ..., 56} days, so the null keeps the weekly alignment and destroys only the within-week, hour-level one;
#       --placebo-step 1 reproduces v0.2 (old beside new).
#   J8  --dow: the anomaly treatment of both series adds the weekend flag to the hour x month cell (Eq. 6 extended), so the shared weekly cycle is removed from the estimand and the
#       placebo reference centres on zero; without --dow the J6 p_cal is still valid as a test of response beyond the weekly cycle, but the J4 size is not interpretable.
#   J9  "Mean of empty slice" draws (a block set with fewer than 61 paired hours) are counted and printed as dropped draws; a cell with more than 10 per cent dropped draws is NO_VARIATION.
# Apply: python patch_align_joint_v03.py       Fixture: python patch_align_joint_v03.py --fixture (v0.3 selftest on a stub copy: a shared weekly cycle and no response; mixed-step placebos
# without --dow must inflate the size above 0.10; whole-week placebos with --dow must bring it to 0.08 or under).
import sys, shutil, subprocess, os
P = "hh_align_joint.py"
EDITS = [
 ('# hh_align_joint.py v0.2 (J5', '# hh_align_joint.py v0.3 (J7 whole-week placebo, J8 weekend-class anomaly, J9 dropped-draw count; patch_align_joint_v03) -- v0.2 (J5'),
 ('    keys = list(Hz); days = np.unique(day); idx = {d: np.where(day == d)[0] for d in days}; out = {k: np.empty(B) for k in keys}',
  '    keys = list(Hz); days = np.unique(day); idx = {d: np.where(day == d)[0] for d in days}; out = {k: np.empty(B) for k in keys}; joint_draws.dropped = 0'),
 ('            m = ~np.isnan(a[ix]) & ~np.isnan(Hz[k][ix]); out[k][b] = ols_slope(Hz[k][ix][m], a[ix][m]) if m.sum() > 60 else np.nan',
  '            m = ~np.isnan(a[ix]) & ~np.isnan(Hz[k][ix]); ok = m.sum() > 60; out[k][b] = ols_slope(Hz[k][ix][m], a[ix][m]) if ok else np.nan; joint_draws.dropped += int(not ok)'),
 ('def blocks_of(day, block):', 'def dow_demean(x, month, hod, wend):\n    """J8: remove the (month, hour-of-day, weekend) cell mean from x (NaN-safe)."""\n    s = pd.Series(np.asarray(x, float)); return (s - s.groupby([np.asarray(month), np.asarray(hod), np.asarray(wend)]).transform("mean")).values\ndef blocks_of(day, block):'),
 ('    h = h[~h.smoke.astype(bool) & ~h.calm.fillna(True).astype(bool)]; h["wkday"] = h.day.dt.dayofweek < 5',
  '    h = h[~h.smoke.astype(bool) & ~h.calm.fillna(True).astype(bool)]; h["wkday"] = h.day.dt.dayofweek < 5; h["wend"] = ~h.wkday'),
 ('            H = hourly_heavy(fs[0]).reindex(h.index); roads[st] = (H - H.groupby([h.month, h.hod]).transform("mean")).values; print(f"{st}: {os.path.basename(fs[0])}")',
  '            H = hourly_heavy(fs[0]).reindex(h.index); roads[st] = dow_demean(H.values, h.month, h.hod, h.wend) if a.dow else (H - H.groupby([h.month, h.hod]).transform("mean")).values; print(f"{st}: {os.path.basename(fs[0])}" + (" (J8 weekend-class anomaly)" if a.dow else ""))'),
 ('            a_ = g[col].values.astype(float); day = blocks_of(g.day.values, a.block)',
  '            a_ = dow_demean(g[col].values, g.month, g.hod, g.wend) if a.dow else g[col].values.astype(float); day = blocks_of(g.day.values, a.block)'),
 ('            dr = joint_draws(a_, Hz, day, a.B, rng); T, prof = summarise(dr, list(roads), lags); T["receptor"] = s; T["window"] = w; P.append(T)',
  '            dr = joint_draws(a_, Hz, day, a.B, rng); drop_share = joint_draws.dropped / max(a.B * len(Hz), 1); T, prof = summarise(dr, list(roads), lags); T["receptor"] = s; T["window"] = w; T["dropped_share"] = round(drop_share, 4)\n            if drop_share > 0.10: T["grade"] = "NO_VARIATION"; print(f"[{w} {s}] J9: {drop_share:.1%} of draws had under 61 paired hours -> NO_VARIATION")\n            P.append(T)'),
 ('                    sh = int(rng.integers(3, 60)) * 24; Hp = {(r, 0): zscore(pd.Series(np.roll(roads[r], sh)[gi])).values for r in roads}',
  '                    sh = (int(rng.integers(1, 9)) * a.placebo_step if a.placebo_step > 1 else int(rng.integers(3, 60))) * 24; Hp = {(r, 0): zscore(pd.Series(np.roll(roads[r], sh)[gi])).values for r in roads}'),
 ('                Z.append(dict(receptor=s, window=w, block=a.block, placebo_draws=a.placebo, size=hits / a.placebo,',
  '                Z.append(dict(receptor=s, window=w, block=a.block, placebo_step=a.placebo_step, dow=int(a.dow), placebo_draws=a.placebo, size=hits / a.placebo, ref0_median=float(np.nanmedian(ref0)),'),
 ('                print(f"[{w} {s}] J6 calibrated: lag-0 p_cal {pc0:.3f} {gc0}; decline p_cal {pcd:.3f} {gcd}; size {hits / a.placebo:.3f} (block {a.block})")',
  '                print(f"[{w} {s}] J6 calibrated: lag-0 p_cal {pc0:.3f} {gc0}; decline p_cal {pcd:.3f} {gcd}; size {hits / a.placebo:.3f}; placebo centre {float(np.nanmedian(ref0)):.3f} (block {a.block}, step {a.placebo_step} d, dow {int(a.dow)})")'),
 ('sfx = "" if a.block == "day" else "_week";', 'sfx = ("" if a.block == "day" else "_week") + (f"_s{a.placebo_step}" if a.placebo_step != 1 else "") + ("_dow" if a.dow else "");'),
 ('ap.add_argument("--block", choices=["day", "week"], default="day");', 'ap.add_argument("--block", choices=["day", "week"], default="day"); ap.add_argument("--placebo-step", dest="placebo_step", type=int, default=7); ap.add_argument("--dow", action="store_true");'),
 ('def selftest_v02():', 'def selftest_v03():\n    """J7/J8 fixture: count and receptor share a weekday cycle, no hourly response; mixed-step placebos without weekend demeaning must inflate the size above 0.10; whole-week placebos with it must hold 0.08 or under (week blocks throughout)."""\n    rng = np.random.default_rng(33); nd = 280; n = 24 * nd; day = np.repeat(np.arange(nd), 24); wk = day // 7; dow = day % 7; hod = np.tile(np.arange(24), nd); wend = dow >= 5\n    cyc = np.where(wend, -1.0, 0.4)[:]; H = cyc + np.repeat(rng.normal(0, 0.5, nd), 24) + rng.normal(0, 0.5, n); roads = {"A": H, "B": H + rng.normal(0, 0.3, n)}\n    a = 0.6 * cyc + 0.4 * np.repeat(rng.normal(0, 1, nd), 24) + rng.normal(0, 1, n)\n    def dm(x): return x if not SELF_DOW else dow_demean(x, np.zeros(n, int), hod, wend)\n    def size(step, use_dow):\n        global SELF_DOW; SELF_DOW = use_dow; aa = dm(a); hits = 0\n        for _ in range(60):\n            sh = (int(rng.integers(1, 9)) * step if step > 1 else int(rng.integers(3, 60))) * 24\n            Hp = {}\n            for r in roads:\n                x = dm(np.roll(roads[r], sh)); Hp[(r, 0)] = (x - x.mean()) / x.std()\n            dp = joint_draws(aa, Hp, day, 60, rng, blocks=wk); pooled = np.nanmean(np.column_stack([dp[(r, 0)] for r in roads]), 1); hits += int(grade(np.nanmean(pooled > 0)) != "UNRESOLVED")\n        return hits / 60\n    s_old, s_new = size(1, False), size(7, True)\n    assert s_old > 0.10, f"J7/J8 fixture: mixed-step placebos without weekend demeaning should inflate the size, got {s_old:.3f}"\n    assert s_new <= 0.08, f"J7/J8: whole-week placebos with weekend demeaning should hold the size, got {s_new:.3f}"\n    print(f"selftest v0.3 passed: size with mixed-step placebos and no weekend class {s_old:.3f} -> whole-week placebos with weekend class {s_new:.3f} (week blocks)")\nSELF_DOW = False\ndef selftest_v02():'),
 ('ap.add_argument("--selftest-v02", action="store_true"); a = ap.parse_args(); selftest_v02() if a.selftest_v02 else selftest() if a.selftest else run(a)',
  'ap.add_argument("--selftest-v02", action="store_true"); ap.add_argument("--selftest-v03", action="store_true"); a = ap.parse_args(); selftest_v03() if a.selftest_v03 else selftest_v02() if a.selftest_v02 else selftest() if a.selftest else run(a)'),
]
def apply(s):
    if "v0.3 (J7" in s: return None, "already v0.3"
    for old, new in EDITS:
        if old not in s: return None, "anchor missing: " + old[:70]
        s = s.replace(old, new, 1)
    return s, "patched -> hh_align_joint v0.3 (J7, J8, J9)"
if __name__ == "__main__":
    src = open(P, encoding="utf-8").read(); out, msg = apply(src)
    if out is None: sys.exit(msg)
    if "--fixture" in sys.argv:
        tmp = "_hh_align_joint_v03_fixture.py"; open(tmp, "w", encoding="utf-8").write(out)
        r = subprocess.run([sys.executable, tmp, "--selftest-v03"], capture_output=True, text=True); os.remove(tmp); print(r.stdout.strip()); sys.exit(0 if r.returncode == 0 else (r.stderr[-900:] or 1))
    shutil.copy(P, P + ".bak_v02"); open(P, "w", encoding="utf-8").write(out); print(msg)
