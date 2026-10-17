#!/usr/bin/env python
"""patch_aggaudit_v013.py v2 (2026-10-16, CEAR v1.0.27): hh_aggregation_audit.py -> v0.1.3 (--standardised). v2 fixes the v1 failure on
Tim's machine: v1 tested a marker string that an earlier partial write had left behind, so it printed `already' while std_stats/part_a_std
were absent and the main block already called them. v2 tests for the functions themselves, normalises CRLF, inserts the block before the
`if __name__` line (the `# audit-v012` marker sits after the main block, so appending there defines the functions too late), and re-checks the three main-block lines. Idempotent."""
import sys, re
F = "hh_aggregation_audit.py"
NEW = '''
# ---- v0.1.3: standardised contrast with calendar-block intervals ----
def std_stats(d, xcol, ycol, q10, w):
    x = pd.to_numeric(d[xcol], errors="coerce").to_numpy(float); y = pd.to_numeric(d[ycol], errors="coerce").to_numpy(float); m = d.month.to_numpy()
    ok = np.isfinite(x) & np.isfinite(y); lo, hi = ok & (x <= q10), ok & (x > q10)
    dif, mass = 0.0, 0.0
    for mo, wm in w.items():
        a, b = hi & (m == mo), lo & (m == mo)
        if a.any() and b.any(): dif += wm * (y[a].mean() - y[b].mean()); mass += wm
    dif = dif / mass if mass > 0.5 else np.nan
    beta = np.nan
    if hi.sum() >= 8:
        cnt = pd.Series(m[hi]).value_counts(); ww = np.array([w.get(mo, 0.0) / cnt[mo] for mo in m[hi]])
        if ww.sum() > 0 and np.std(x[hi]) > 0:
            X = np.c_[np.ones(hi.sum()), x[hi]]; W = ww / ww.sum(); beta = float(np.linalg.lstsq(X * np.sqrt(W)[:, None], y[hi] * np.sqrt(W), rcond=None)[0][1])
    return dif, beta
def std_block_ci(d, xcol, ycol, q10, w, k, B, rng):
    days = pd.DatetimeIndex(pd.to_datetime(d.day)).normalize(); calendar = pd.date_range(days.min(), days.max(), freq="D")
    idx = {day: np.flatnonzero(days == day) for day in calendar}; out = []
    for _ in range(B):
        starts = rng.integers(0, len(calendar), int(np.ceil(len(calendar) / k)))
        pos = np.concatenate([(s + np.arange(k)) % len(calendar) for s in starts])[:len(calendar)]
        sel = np.concatenate([idx[calendar[i]] for i in pos]); out.append(std_stats(d.iloc[sel], xcol, ycol, q10, w))
    a = np.asarray(out); ans = np.full((2, 2), np.nan)
    for j in range(2):
        good = a[np.isfinite(a[:, j]), j]
        if len(good) >= max(30, int(B * 0.8)): ans[:, j] = np.percentile(good, [2.5, 97.5])
    return ans
def part_a_std(B):
    import hh_bridge_neutral_log as LG
    class A_: umin = 5.0; z0 = 0.0; B = 400; x0 = 1e-4
    h, xcols, z0k, N, Bst = LG.build(A_()); neu = (h.pg_class == 4) & (h.ws_ms >= 5.0) & (~h.smoke.astype(bool)) & (~h.calm.fillna(True).astype(bool))
    idx = pd.to_datetime(h.index if "hour_utc" not in h else h.hour_utc, utc=True); loc = pd.DatetimeIndex(idx).tz_convert(TZ)
    h = h.assign(month=loc.month, day=loc.normalize().tz_localize(None)); rows = []; rng = np.random.default_rng(0)
    for s in Bst.SITES:
        d = h.loc[neu & h[xcols[s]].notna() & h[Bst.EXC[s]].notna(), [xcols[s], Bst.EXC[s], "month", "day"]]
        if len(d) < 200: continue
        w = d.month.value_counts(normalize=True).to_dict(); q10 = d[xcols[s]].quantile(0.10); dif, beta = std_stats(d, xcols[s], Bst.EXC[s], q10, w)
        for k in (1, 3, 5):
            (dl, bl), (dh, bh) = std_block_ci(d, xcols[s], Bst.EXC[s], q10, w, k, B, rng)
            v = "dose-shaped" if not (bl <= 0 <= bh) else ("indicator" if not (dl <= 0 <= dh) else "neither")
            rows.append(dict(site=s, k_days=k, Delta_std=round(dif, 3), Delta_lo=round(dl, 3), Delta_hi=round(dh, 3), beta_std=round(beta, 3), beta_lo=round(bl, 3), beta_hi=round(bh, 3), verdict_std=v))
    S = pd.DataFrame(rows); S.to_csv("met/hh_aggaudit_neutral_std_blocks_v1.csv", index=False); print(S.to_string(index=False))
def selftest_std():
    rng = np.random.default_rng(2); n = 6000; month = rng.integers(1, 13, n); summer = month > 6
    lx = rng.normal(-3.0 + 0.6 * summer, 0.5, n); y = 0.5 * summer + rng.normal(0, 0.3, n)
    d = pd.DataFrame(dict(lx=lx, y=y, month=month, day=pd.Timestamp("2024-01-01") + pd.to_timedelta(rng.integers(0, 400, n), "D")))
    q10 = d.lx.quantile(0.1); w = d.month.value_counts(normalize=True).to_dict(); raw = sector_stats(d, "lx", "y", q10)[0]; std = std_stats(d, "lx", "y", q10, w)[0]
    ci = std_block_ci(d, "lx", "y", q10, w, 3, 60, rng); assert raw > 0.15 and abs(std) < 0.08 and np.isfinite(ci).all(), (raw, std, ci)
    print("selftest-std ok: planted month confound raw Delta %.2f -> standardised %.2f; blocks finite" % (raw, std))
'''
raw = open(F, "rb").read(); crlf = b"\r\n" in raw; s = raw.replace(b"\r\n", b"\n").decode("utf-8"); s0 = s
if "def part_a_std(" not in s:
    i = s.find('\nif __name__ == "__main__":'); s = s[:i] + "\n" + NEW + s[i:] if i >= 0 else s + NEW
    print("inserted std_stats / std_block_ci / part_a_std / selftest_std")
if "--standardised" not in s:
    s = s.replace('ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()', 'ap.add_argument("--selftest", action="store_true"); ap.add_argument("--standardised", action="store_true"); a = ap.parse_args()')
if "selftest(); selftest_std()" not in s: s = s.replace("    if a.selftest: selftest()\n", "    if a.selftest: selftest(); selftest_std()\n")
if "part_a_std(a.B) if a.standardised" not in s: s = s.replace('        if "A" in a.part: part_a(a.B)\n', '        if "A" in a.part: part_a_std(a.B) if a.standardised else part_a(a.B)\n')
s = s.replace("hh_aggregation_audit.py v0.1 (", "hh_aggregation_audit.py v0.1.3 (")
ok = all(k in s for k in ("def part_a_std(", "def selftest_std(", "--standardised", "selftest(); selftest_std()", "part_a_std(a.B) if a.standardised"))
if s != s0: open(F, "wb").write((s.replace("\n", "\r\n") if crlf else s).encode("utf-8"))
print("hh_aggregation_audit.py v0.1.3:", "complete" if ok else "INCOMPLETE -- paste the file head and main block", "| changed" if s != s0 else "| unchanged")
