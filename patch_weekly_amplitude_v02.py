# patch_weekly_amplitude_v02.py -- 2026-10-23 CEAR v1.0.34 (turn 12). hh_weekly_amplitude v0.1 -> v0.2.
# Repair: the turn-11 run failed at run() with "'numpy.ndarray' object has no attribute 'values'": (loc.dayofweek >= 5) on a DatetimeIndex already returns an ndarray. Fixed with np.asarray.
# Rule appended (nothing edited):
#   K5  --ab-clean (default on): Barkjohn, Gantt and Clements' channel rule, applied hour by hour -- an hour is kept when |A - B| < 5 ug m-3 OR 2|A - B| / (A + B) < 0.61; the receptor's
#       anomaly is set to NaN on rejected hours before E1; the kept share per receptor is printed and written. Your K4 inventory: og 0.983, wv 0.882, Tybee 0.997, Hudson Hill 0.398 --
#       Hudson Hill's two channels disagree in six hours of ten, so every Hudson Hill result in the hourly foundation stood on hours the sensor's own criterion rejects. --no-ab-clean
#       reproduces v0.1 (old beside new). The rule is a daily rule in the paper; its hourly use is stated as an adaptation, not as the paper's.
# Apply: python patch_weekly_amplitude_v02.py      Fixture: python patch_weekly_amplitude_v02.py --fixture (v0.2 selftest on a stub copy: the dayofweek repair on a real DatetimeIndex, and the A-B mask on a fixture with one receptor whose B channel drifts).
import sys, shutil, subprocess, os
P = "hh_weekly_amplitude.py"
EDITS = [
 ('# hh_weekly_amplitude.py v0.1', '# hh_weekly_amplitude.py v0.2 (K5 A-B channel rule hour by hour; dayofweek repair; patch_weekly_amplitude_v02) -- v0.1'),
 ('def run(a):\n    from hh_diurnal_align import hourly_heavy',
  'def ab_mask(A, B, abs_lim=5.0, rel_lim=0.61):\n    """K5: True where the hour passes Barkjohn\'s channel rule (NaN channels fail)."""\n    A = np.asarray(A, float); B = np.asarray(B, float); d = np.abs(A - B); s = np.abs(A + B)\n    with np.errstate(divide="ignore", invalid="ignore"): rel = np.where(s > 0, 2 * d / s, np.inf)\n    return (~np.isnan(A)) & (~np.isnan(B)) & ((d < abs_lim) | (rel < rel_lim))\ndef week_keys(idx):\n    """dayofweek and ISO-week labels from a tz-aware DatetimeIndex, as arrays (the turn-11 repair)."""\n    loc = idx.tz_convert(TZ); wend = np.asarray(loc.dayofweek >= 5); iso = loc.isocalendar(); week = np.asarray(iso.year.astype(int) * 100 + iso.week.astype(int))\n    return loc, wend, week\ndef run(a):\n    from hh_diurnal_align import hourly_heavy'),
 ('    h = h[~h.smoke.astype(bool)]; loc = h.index.tz_convert(TZ); wend = (loc.dayofweek >= 5).values; iso = loc.isocalendar(); week = (iso.year.astype(int) * 100 + iso.week.astype(int)).values',
  '    h = h[~h.smoke.astype(bool)]; loc, wend, week = week_keys(h.index); kept = {}\n    if a.ab_clean:\n        for s, col in EXC.items():\n            site = col.replace("excess_", "")\n            if col in h and f"pm25a_{site}" in h and f"pm25b_{site}" in h:\n                ok = ab_mask(h[f"pm25a_{site}"].values, h[f"pm25b_{site}"].values); kept[s] = float(ok[h[col].notna().values].mean()) if h[col].notna().any() else float("nan")\n                h.loc[~ok, col] = np.nan\n        print("[K5] A-B channel rule, hourly: kept share " + ", ".join(f"{s} {v:.3f}" for s, v in kept.items()))'),
 ('    for s, col in EXC.items():\n        if col in h: r, d = bb_amplitude(h[col].values.astype(float), wend, week, a.B, rng); rows.append(dict(series=s, kind="receptor PM2.5 anomaly, ug m-3", **r, grade=grade(r["pr_pos"]))); draws[s] = d',
  '    for s, col in EXC.items():\n        if col in h: r, d = bb_amplitude(h[col].values.astype(float), wend, week, a.B, rng); rows.append(dict(series=s, kind="receptor PM2.5 anomaly, ug m-3", ab_kept=round(kept.get(s, float("nan")), 4), **r, grade=grade(r["pr_pos"]))); draws[s] = d'),
 ('ap.add_argument("--holc", default="");', 'ap.add_argument("--holc", default=""); ap.add_argument("--no-ab-clean", dest="ab_clean", action="store_false");'),
 ('def selftest():', 'def selftest_v02():\n    """K5 fixture and the dayofweek repair: a real tz-aware index yields array keys; a receptor whose B channel drifts loses the drifted hours and its amplitude is recovered from the kept hours."""\n    idx = pd.date_range("2025-06-02", periods=24 * 70, freq="h", tz="UTC"); loc, wend, week = week_keys(idx)\n    assert isinstance(wend, np.ndarray) and isinstance(week, np.ndarray) and wend.dtype == bool and len(set(week)) >= 10, (type(wend), type(week))\n    rng = np.random.default_rng(12); n = len(idx); A = 8 + rng.normal(0, 1, n); B = A + rng.normal(0, 0.5, n); drift = np.zeros(n, bool); drift[n // 2:] = True; B[drift] += 12\n    ok = ab_mask(A, B); assert ok[:n // 2].mean() > 0.98 and ok[n // 2:].mean() < 0.02, (ok[:n // 2].mean(), ok[n // 2:].mean())\n    x = np.where(wend, -0.5, 0.5) + rng.normal(0, 1, n); x_bad = x.copy(); x_bad[drift] += np.where(wend[drift], 3.0, -3.0)   # the drifted half carries a reversed cycle\n    r_all, _ = bb_amplitude(x_bad, wend, week, 800, rng); xm = x_bad.copy(); xm[~ok] = np.nan; r_kept, _ = bb_amplitude(xm, wend, week, 800, rng)\n    assert abs(r_kept["A"] - 1.0) < 0.3 and r_all["A"] < 0.3, (r_all, r_kept)\n    print(f"selftest v0.2 passed: week keys are arrays from a tz-aware index ({len(set(week))} ISO weeks); A-B rule keeps {ok[:n // 2].mean():.3f} of clean hours and {ok[n // 2:].mean():.3f} of drifted hours; amplitude on all hours {r_all[\'A\']:.3f} against {r_kept[\'A\']:.3f} on kept hours (true 1.0)")\ndef selftest():'),
 ('a = ap.parse_args(); selftest() if a.selftest else run(a)', 'ap.add_argument("--selftest-v02", action="store_true"); a = ap.parse_args(); selftest_v02() if a.selftest_v02 else selftest() if a.selftest else run(a)'),
]
def apply(s):
    if "v0.2 (K5" in s: return None, "already v0.2"
    for old, new in EDITS:
        if old not in s: return None, "anchor missing: " + old[:70]
        s = s.replace(old, new, 1)
    return s, "patched -> hh_weekly_amplitude v0.2 (K5, dayofweek repair)"
if __name__ == "__main__":
    src = open(P, encoding="utf-8").read(); out, msg = apply(src)
    if out is None: sys.exit(msg)
    if "--fixture" in sys.argv:
        tmp = "_hh_weekly_amplitude_v02_fixture.py"; open(tmp, "w", encoding="utf-8").write(out)
        r = subprocess.run([sys.executable, tmp, "--selftest-v02"], capture_output=True, text=True); os.remove(tmp); print(r.stdout.strip()); sys.exit(0 if r.returncode == 0 else (r.stderr[-900:] or 1))
    shutil.copy(P, P + ".bak_v01"); open(P, "w", encoding="utf-8").write(out); print(msg)
