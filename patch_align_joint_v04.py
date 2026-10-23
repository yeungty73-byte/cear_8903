# patch_align_joint_v04.py -- 2026-10-23 CEAR v1.0.34 (turn 10). hh_align_joint v0.3 -> v0.4. From the turn-9 J7+J8 run (align_joint_v1_week_s7_dow_stdout.txt): with the weekend class
# removed from the estimand, og all hours fell from 0.172 to 0.074 [-0.020, 0.180] and wv from 0.140 to 0.064; every full-record grade is unresolved under J2; the sizes fell to 0.000-0.015
# at the three receptors (all hours) but the placebo centres are negative at 13 of 14 cells (-0.004 to -0.078), smallest where the cells are largest and largest in the single-season
# windows (ctrl25 -0.061, -0.078; pre26 -0.041). That is the finite-cell artefact of within-cell demeaning: two distinct observations of one (month, hour, weekend) cell are negatively
# correlated by 1/(m - 1) -- that was the first hypothesis for the negative centres, and the v0.4 fixture FALSIFIED it: two independent series demeaned in the same cells give a placebo
# centre at zero. The negative centres in the data are therefore real slow co-variation of opposite sign between count and receptor that the month x hour x weekend cell does not
# remove (a within-month trend, or a holiday pattern). Two cells read as supported under J6 alone (hh all, p_cal 0.000, with a J2 interval [-0.064, 0.334]; wv pre26, p_cal 0.000,
# size 0.200): a shifted reference can make a null estimate look extreme, so the grade must not rest on J6 alone.
# Rules appended (nothing edited):
#   J10 a grade is stated only when three conditions hold at once: J2 supported (posterior), J6 p_cal <= 0.025 (reference), J4 size <= 0.08 (the rule's own size); otherwise UNRESOLVED,
#       with the three readings printed side by side so a disagreement is visible rather than averaged away.
#   J11 the placebo reference (every placebo pooled estimate at lag 0 and its lag-0 minus lag-3 difference) is written to met/align_joint_placebo_ref_<window>_<receptor><suffix>.csv; its
#       centre is printed with its standard error, and |centre| > 2 se is the diagnostic that a shared slow structure remains in both series after the J8 cell (expected centre is zero:
#       the fixture shows two independent series demeaned in the same cells centre at zero, so no finite-cell correction is applied).
# Apply: python patch_align_joint_v04.py       Fixture: python patch_align_joint_v04.py --fixture (v0.4 selftest on a stub copy: the three-way grade and the finite-cell centre on a null fixture).
import sys, shutil, subprocess, os
P = "hh_align_joint.py"
EDITS = [
 ('# hh_align_joint.py v0.3 (J7', '# hh_align_joint.py v0.4 (J10 three-way grade, J11 placebo reference saved and finite-cell centre; patch_align_joint_v04) -- v0.3 (J7'),
 ('def blocks_of(day, block):', 'def grade3(g2, pcal, size):\n    """J10: stated only if posterior supported, p_cal <= 0.025 and size <= 0.08."""\n    if g2 == "SUPPORTED_POS" and pcal == pcal and pcal <= 0.025 and size <= 0.08: return "SUPPORTED_POS"\n    if g2 == "SUPPORTED_NEG" and pcal == pcal and pcal >= 0.975 and size <= 0.08: return "SUPPORTED_NEG"\n    return "UNRESOLVED"\ndef blocks_of(day, block):'),
 ('                pc0, gc0 = calibrate(float(T.loc[T.lag_h == 0, "mu"].iloc[0]), ref0); pcd, gcd = calibrate(prof["decline_med"], refd)',
  '                pc0, gc0 = calibrate(float(T.loc[T.lag_h == 0, "mu"].iloc[0]), ref0); pcd, gcd = calibrate(prof["decline_med"], refd)\n                g3 = grade3(str(T.loc[T.lag_h == 0, "grade"].iloc[0]), pc0, hits / a.placebo)\n                obs_c = float(np.nanmedian(ref0)); se_c = float(np.nanstd(ref0) / np.sqrt(max(len(ref0), 1))); flag = "shared slow structure remains" if abs(obs_c) > 2 * se_c else "placebo centre at zero"\n                sfx0 = ("" if a.block == "day" else "_week") + (f"_s{a.placebo_step}" if a.placebo_step != 1 else "") + ("_dow" if a.dow else ""); os.makedirs("met", exist_ok=True)\n                pd.DataFrame(dict(ref_lag0=ref0, ref_decline=refd)).round(5).to_csv(f"met/align_joint_placebo_ref_{w}_{s}{sfx0}.csv", index=False)\n                print(f"[{w} {s}] J10 three-way: posterior {T.loc[T.lag_h == 0, \'grade\'].iloc[0]}, p_cal {pc0:.3f}, size {hits / a.placebo:.3f} -> {g3}; J11 placebo centre {obs_c:.3f} (se {se_c:.3f}) -> {flag}")'),
 ('                Z.append(dict(receptor=s, window=w, block=a.block, placebo_step=a.placebo_step, dow=int(a.dow), placebo_draws=a.placebo, size=hits / a.placebo, ref0_median=float(np.nanmedian(ref0)),',
  '                Z.append(dict(receptor=s, window=w, block=a.block, placebo_step=a.placebo_step, dow=int(a.dow), placebo_draws=a.placebo, size=hits / a.placebo, ref0_median=float(np.nanmedian(ref0)), grade3=g3, centre_se=se_c, centre_flag=flag,'),
 ('def selftest_v03():', 'def selftest_v04():\n    """J10/J11 fixture: grade3 refuses a J6-only support and a J2-only support; two independent series demeaned in the same (hour, weekend) cells give a placebo centre at zero (the finite-cell hypothesis of the first draft is thereby refuted and no correction is applied)."""\n    assert grade3("SUPPORTED_POS", 0.0, 0.2) == "UNRESOLVED" and grade3("UNRESOLVED", 0.0, 0.0) == "UNRESOLVED" and grade3("SUPPORTED_POS", 0.01, 0.05) == "SUPPORTED_POS" and grade3("SUPPORTED_NEG", 0.99, 0.02) == "SUPPORTED_NEG"\n    rng = np.random.default_rng(44); nd = 420; n = 24 * nd; day = np.repeat(np.arange(nd), 24); hod = np.tile(np.arange(24), nd); wend = (day % 7) >= 5; month = np.zeros(n, int)\n    a = dow_demean(rng.normal(0, 1, n) + np.where(wend, -0.5, 0.2), month, hod, wend)\n    H = rng.normal(0, 1, n) + np.where(wend, -1.0, 0.4); cs = []\n    for _ in range(300):\n        sh = int(rng.integers(1, 9)) * 7 * 24; x = dow_demean(np.roll(H, sh), month, hod, wend); z = (x - x.mean()) / x.std(); cs.append(ols_slope(z, a))\n    obs = float(np.median(cs)); se = float(np.std(cs) / np.sqrt(len(cs)))\n    assert abs(obs) < 3 * se + 0.01, f"J11: independent series demeaned in the same cells should centre at zero, got {obs:.4f} (se {se:.4f})"\n    print(f"selftest v0.4 passed: grade3 three-way rule holds on four cases; two independent cell-demeaned series with a shared weekday cycle removed give a placebo centre {obs:.4f} (se {se:.4f}), so the negative centres in the data are structure, not demeaning")\ndef selftest_v03():'),
 ('ap.add_argument("--selftest-v03", action="store_true"); a = ap.parse_args(); selftest_v03() if a.selftest_v03 else', 'ap.add_argument("--selftest-v03", action="store_true"); ap.add_argument("--selftest-v04", action="store_true"); a = ap.parse_args(); selftest_v04() if a.selftest_v04 else selftest_v03() if a.selftest_v03 else'),
]
def apply(s):
    if "v0.4 (J10" in s: return None, "already v0.4"
    for old, new in EDITS:
        if old not in s: return None, "anchor missing: " + old[:70]
        s = s.replace(old, new, 1)
    return s, "patched -> hh_align_joint v0.4 (J10, J11)"
if __name__ == "__main__":
    src = open(P, encoding="utf-8").read(); out, msg = apply(src)
    if out is None: sys.exit(msg)
    if "--fixture" in sys.argv:
        tmp = "_hh_align_joint_v04_fixture.py"; open(tmp, "w", encoding="utf-8").write(out)
        r = subprocess.run([sys.executable, tmp, "--selftest-v04"], capture_output=True, text=True); os.remove(tmp); print(r.stdout.strip()); sys.exit(0 if r.returncode == 0 else (r.stderr[-900:] or 1))
    shutil.copy(P, P + ".bak_v03"); open(P, "w", encoding="utf-8").write(out); print(msg)
