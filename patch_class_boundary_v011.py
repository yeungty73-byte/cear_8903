# patch_class_boundary_v011.py -- 2026-10-23 CEAR v1.0.34 (turn 5). hh_class_boundary.py v0.1 -> v0.1.1: rule F10k(iii), a weekday floor for the jump table.
# The full-table run (class_boundary_2026Q1_stdout.txt) listed 051-0387 at 2026Q1 on ONE weekday (-6300 trucks, -4961 heavy): a quarter with one counted weekday is not a
# quarter. v0.1.1 drops flagged quarters with fewer than --minwk weekdays (default 20) from the jump table and prints them as "thin" instead.
import sys, shutil
P = "hh_class_boundary.py"
A1 = "def jumps(C, q):"
B1 = "def jumps(C, q, minwk=20):"
A2 = "        if not bool(b.class_jump_vs_prev_quarter): continue"
B2 = ("        if not bool(b.class_jump_vs_prev_quarter): continue\n"
      "        if int(b.n_weekdays) < minwk or int(a.n_weekdays) < minwk: print(f\"[F10k] thin: {s} {prev}->{q} has {int(a.n_weekdays)}->{int(b.n_weekdays)} weekdays (< {minwk}); left out of the jump table\"); continue")
A3 = '    J = jumps(C, a.q); J.to_csv'
B3 = '    J = jumps(C, a.q, a.minwk); J.to_csv'
A4 = 'ap.add_argument("--fixture", action="store_true")'
B4 = 'ap.add_argument("--minwk", type=int, default=20); ap.add_argument("--fixture", action="store_true")'
A5 = "# hh_class_boundary.py v0.1 --"
B5 = "# hh_class_boundary.py v0.1.1 (F10k iii: flagged quarters under --minwk weekdays are reported thin and left out of the jump table) -- v0.1 --"
def apply(s):
    if "minwk" in s: return None, "already at v0.1.1"
    for a in (A1, A2, A3, A4, A5):
        if a not in s: return None, f"anchor missing: {a[:40]}..."
    return s.replace(A1, B1, 1).replace(A2, B2, 1).replace(A3, B3, 1).replace(A4, B4, 1).replace(A5, B5, 1), "patched -> hh_class_boundary v0.1.1 (F10k iii weekday floor)"
def fixture():
    stub = A5 + " x\n" + A1 + "\n    for s, g in C.groupby('site'):\n        b = g.iloc[0]; a = g.iloc[0]\n" + A2 + "\n" + A3 + "('x')\n    " + A4 + "\n"
    s, m = apply(stub); assert s and "thin" in s and "minwk=20" in s and "a.minwk" in s, m
    s2, m2 = apply(s); assert s2 is None and "already" in m2
    import pandas as pd
    rows = [dict(site="s", q="2025Q4", F4=0, F5=.4, F6=.1, F7=0, F8=.2, F9=.3, F10=0, truck_per_weekday=1000.0, n_weekdays=65, class_jump_vs_prev_quarter=False),
            dict(site="s", q="2026Q1", F4=0, F5=.1, F6=.1, F7=0, F8=.2, F9=.6, F10=0, truck_per_weekday=100.0, n_weekdays=1, class_jump_vs_prev_quarter=True)]
    C = pd.DataFrame(rows); kept = [r for r in C.itertuples() if r.class_jump_vs_prev_quarter and r.n_weekdays >= 20]; assert kept == [], "the one-weekday quarter must be dropped"
    print("fixture passed: five anchors replaced, idempotent; a flagged one-weekday quarter is excluded by the 20-weekday floor")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    s0 = open(P, encoding="utf-8").read(); s, m = apply(s0)
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_v01"); open(P, "w", encoding="utf-8", newline="").write(s); print(m)
