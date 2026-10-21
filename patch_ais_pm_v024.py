# patch_ais_pm_v024.py -- 2026-10-20 CEAR v1.0.32 (turn 15). hh_ais_pm_2023_v02 v0.2.3 -> v0.2.4: rules S2 and H1 (METHOD_NOTES GL). The
# vessel-hour year has two peaks (Apr-May, Oct-Nov); the second harmonic carries 7x the first for transit (ais_season_gate_stdout.txt), so the
# one-harmonic season of v0.2.x was mis-specified. v0.2.4 adds cos2/sin2 at 182.6 days and a holiday indicator (12-24, 12-25, 12-26, 01-01,
# 07-04, 11-23) to every model (A, B, C). Run: python patch_ais_pm_v024.py && python hh_ais_pm_2023_v02.py --selftest
p = "hh_ais_pm_2023_v02.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "cos2" in s: raise SystemExit("already at v0.2.4; nothing to do")
a1 = '    X += [np.cos(2 * np.pi * doy / 365.25), np.sin(2 * np.pi * doy / 365.25)] + [np.asarray(M.index.dayofweek == d, dtype=float) for d in range(1, 7)]'
b1 = ('    hol = np.isin(M.index.strftime("%m-%d"), ["12-24", "12-25", "12-26", "01-01", "07-04", "11-23"]).astype(float)  # H1\n'
      '    X += [np.cos(2 * np.pi * doy / 365.25), np.sin(2 * np.pi * doy / 365.25), np.cos(4 * np.pi * doy / 365.25), np.sin(4 * np.pi * doy / 365.25), hol] + [np.asarray(M.index.dayofweek == d, dtype=float) for d in range(1, 7)]  # S2')
a2 = '    names = ["intercept"] + list(cols) + ["cos", "sin"] + [f"dow{d}" for d in range(1, 7)]; Xm = np.column_stack(X)'
b2 = '    names = ["intercept"] + list(cols) + ["cos", "sin", "cos2", "sin2", "holiday"] + [f"dow{d}" for d in range(1, 7)]; Xm = np.column_stack(X)'
for a in (a1, a2):
    if a not in s: raise SystemExit("anchor not found: " + a[:70])
s = s.replace(a1, b1, 1).replace(a2, b2, 1).replace("v0.2.3 (LF-1 log-wind regime probabilities, Model C)", "v0.2.4 (S2 second harmonic, H1 holidays) -- v0.2.3 (LF-1 log-wind regime probabilities, Model C)", 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_ais_pm_2023_v02 v0.2.4")
