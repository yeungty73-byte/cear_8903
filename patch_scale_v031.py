# patch_scale_v031.py -- 2026-10-22 CEAR v1.0.34 (turn 3). hh_scale_var_decomp.py v0.3 -> v0.3.1.
#  F10h  a series whose working-scale variance is zero (two stations returned heavy = 0 every week) is reported NO_VARIATION: no shares, no year effect;
#        and a year-effect term whose bootstrap interval has zero width is graded NO_VARIATION, never SUPPORTED_NEG or SUPPORTED_POS (the turn-2 batch graded
#        519816 and 519818 as SUPPORTED_NEG on 0.0 [0.0, 0.0]).
#  W2b   a value column that is already a rate (heavy_share) is not divided by weekdays_n.
# Anchors are exact lines of v0.3; the patch refuses when an anchor is missing or already patched. --fixture tests on a stub built from the v0.3 anchor lines.
import sys, shutil
P = "hh_scale_var_decomp.py"
A1 = 'rows.append(dict(term=n, base=years[0], ols=b0[j], lo=q[0], med=q[1], hi=q[2], pr_pos=p, grade="SUPPORTED_POS" if p >= 0.975 else "SUPPORTED_NEG" if p <= 0.025 else "UNRESOLVED"))'
B1 = 'rows.append(dict(term=n, base=years[0], ols=b0[j], lo=q[0], med=q[1], hi=q[2], pr_pos=p, grade="NO_VARIATION" if q[2] - q[0] <= 1e-12 else "SUPPORTED_POS" if p >= 0.975 else "SUPPORTED_NEG" if p <= 0.025 else "UNRESOLVED"))  # F10h'
A2 = '    ss = nested_ss(df, w, grain); ann = df.groupby("year").v.agg(["mean", "median", "count"]); thr = minweeks if grain == "week" else minday'
B2 = ('    if len(df) < 3 or float(np.var(np.asarray(w, float))) <= 1e-12:\n'
      '        print(f"[{tag}] F10h NO_VARIATION: {len(df)} rows, working-scale variance {float(np.var(np.asarray(w, float))) if len(df) else 0:.3g}; no shares, no year effect"); os.makedirs(out, exist_ok=True)\n'
      '        pd.DataFrame([dict(tag=tag, grain=grain, scale=diag["scale"], verdict="NO_VARIATION", n=len(df))]).to_csv(os.path.join(out, f"scale_decomp_{tag}.csv"), index=False); return None, None, [], []\n'
      '    ss = nested_ss(df, w, grain); ann = df.groupby("year").v.agg(["mean", "median", "count"]); thr = minweeks if grain == "week" else minday')
A3 = '    v = pd.to_numeric(df[a.value if a.value in df.columns else "heavy"], errors="coerce") / df["weekdays_n"].astype(float)'
B3 = ('    colv = a.value if a.value in df.columns else "heavy"; v = pd.to_numeric(df[colv], errors="coerce")\n'
      '    if colv not in RATE_COLS: v = v / df["weekdays_n"].astype(float)   # W2b: a rate column is not divided by weekdays')
A4 = 'HOLWK = ['
B4 = 'RATE_COLS = ("heavy_share",)   # W2b\nHOLWK = ['
def apply(s):
    if "F10h" in s: return None, "already at v0.3.1"
    for a in (A1, A2, A3, A4):
        if a not in s: return None, f"anchor missing: {a[:60]}..."
    s = s.replace(A1, B1, 1).replace(A2, B2, 1).replace(A3, B3, 1).replace(A4, B4, 1)
    s = s.replace("hh_scale_var_decomp.py v0.3 --", "hh_scale_var_decomp.py v0.3.1 (F10h NO_VARIATION for zero-variance series and zero-width intervals; W2b rate columns) -- v0.3 --", 1)
    return s, "patched -> hh_scale_var_decomp v0.3.1 (F10h, W2b)"
def fixture():
    stub = 'r"""hh_scale_var_decomp.py v0.3 -- x"""\nHOLWK = [("12-22", "01-02")]\n' + "            " + A1 + "\n" + A2 + "\n" + A3 + "\n"
    s, m = apply(stub); assert s and "NO_VARIATION" in s and "RATE_COLS" in s and "v0.3.1" in s, m
    s2, m2 = apply(s); assert s2 is None and "already" in m2
    import numpy as np
    q = [0.0, 0.0, 0.0]; p = 0.0; g = "NO_VARIATION" if q[2] - q[0] <= 1e-12 else "SUPPORTED_POS" if p >= 0.975 else "SUPPORTED_NEG" if p <= 0.025 else "UNRESOLVED"; assert g == "NO_VARIATION"
    q = [-45.3, -30.6, -18.0]; g = "NO_VARIATION" if q[2] - q[0] <= 1e-12 else "SUPPORTED_POS" if p >= 0.975 else "SUPPORTED_NEG" if p <= 0.025 else "UNRESOLVED"; assert g == "SUPPORTED_NEG"
    print("fixture passed: four anchors replaced, idempotent; zero-width interval -> NO_VARIATION, a real negative interval keeps SUPPORTED_NEG")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    s0 = open(P, encoding="utf-8").read(); s, m = apply(s0)
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_v03"); open(P, "w", encoding="utf-8", newline="").write(s); print(m)
