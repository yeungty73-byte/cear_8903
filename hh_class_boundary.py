# hh_class_boundary.py v0.1.1 (F10k iii: flagged quarters under --minwk weekdays are reported thin and left out of the jump table) -- v0.1 -- 2026-10-23 CEAR v1.0.34 (turn 4). Reads met/tada_class_share_v1.csv (site, quarter, FHWA class shares F4-F10 of trucks, trucks per weekday,
# class_jump flag) and writes two tables that test the F10j "class-mix" reading:
#   met/tada_class_ratio_<y1>_vs_<y0>_v1.csv  per site: weekday-weighted class counts in y1 over y0 (F5, F6, F8, F9, light F4-F7, heavy F8-F10, trucks), heavy fraction of trucks each year.
#   met/tada_class_jump_<q>_v1.csv            per flagged site at quarter q: change in per-weekday count by class against the previous quarter, with the largest gaining and losing class.
# Rule F10k (written before the run): a change in the heavy series is a classifier event, not a volume event, when (i) the mass moves between ADJACENT FHWA classes
# (F5<->F4, F8<->F6 or F8<->F9) with trucks per weekday near unchanged, and (ii) the quarter's jump flags cluster across stations; the heavy definition F8-F13 is then rerun as F9-F13 beside it.
# Usage: python hh_class_boundary.py [--csv met\tada_class_share_v1.csv] [--y0 2024 --y1 2025] [--q 2026Q1]      python hh_class_boundary.py --fixture
import argparse, os, sys, numpy as np, pandas as pd
CLS = ["F4", "F5", "F6", "F7", "F8", "F9", "F10"]; HEAVY = ["F8", "F9", "F10"]; LIGHT = ["F4", "F5", "F6", "F7"]
def load(p):
    C = pd.read_csv(p); C["year"] = C.q.str[:4].astype(int)
    for c in CLS: C[c + "_n"] = C[c] * C.truck_per_weekday
    C["heavy_n"] = C[[c + "_n" for c in HEAVY]].sum(axis=1); C["light_n"] = C[[c + "_n" for c in LIGHT]].sum(axis=1); return C
def ratios(C, y0, y1):
    rows = []
    for s, g in C.groupby("site"):
        a, b = g[g.year == y0], g[g.year == y1]
        if a.n_weekdays.sum() < 120 or b.n_weekdays.sum() < 120: continue   # two quarters of weekdays each side at least
        w = lambda d, c: np.average(d[c], weights=d.n_weekdays)
        r = dict(site=s, weekdays_y0=int(a.n_weekdays.sum()), weekdays_y1=int(b.n_weekdays.sum()), trucks_ratio=w(b, "truck_per_weekday") / w(a, "truck_per_weekday"))
        for c in ["F5_n", "F6_n", "F8_n", "F9_n", "light_n", "heavy_n"]: r[c.replace("_n", "") + "_ratio"] = w(b, c) / w(a, c) if w(a, c) > 0 else np.nan
        r["heavy_frac_y0"] = w(a, "heavy_n") / w(a, "truck_per_weekday"); r["heavy_frac_y1"] = w(b, "heavy_n") / w(b, "truck_per_weekday"); rows.append(r)
    return pd.DataFrame(rows).round(3)
def jumps(C, q, minwk=20):
    qs = sorted(C.q.unique()); i = qs.index(q); prev = qs[i - 1]; rows = []
    for s, g in C.groupby("site"):
        if not ((g.q == q).any() and (g.q == prev).any()): continue
        b = g[g.q == q].iloc[0]; a = g[g.q == prev].iloc[0]
        if not bool(b.class_jump_vs_prev_quarter): continue
        if int(b.n_weekdays) < minwk or int(a.n_weekdays) < minwk: print(f"[F10k] thin: {s} {prev}->{q} has {int(a.n_weekdays)}->{int(b.n_weekdays)} weekdays (< {minwk}); left out of the jump table"); continue
        d = {c: float(b[c + "_n"] - a[c + "_n"]) for c in CLS}
        gain, loss = max(d, key=d.get), min(d, key=d.get); adj = abs(int(gain[1:]) - int(loss[1:])) <= 2
        rows.append(dict(site=s, prev=prev, q=q, weekdays=int(b.n_weekdays), trucks_change=b.truck_per_weekday - a.truck_per_weekday, heavy_change=b.heavy_n - a.heavy_n, **{f"d_{c}": d[c] for c in CLS},
                         largest_gain=gain, largest_loss=loss, adjacent_pair=adj, touches_heavy=(gain in HEAVY) != (loss in HEAVY)))
    return pd.DataFrame(rows).round(1)
def flags_by_quarter(C): return C.groupby("q").agg(stations=("site", "nunique"), jumps=("class_jump_vs_prev_quarter", "sum")).assign(share=lambda d: (d.jumps / d.stations).round(2))
def main(a):
    C = load(a.csv); os.makedirs("met", exist_ok=True)
    R = ratios(C, a.y0, a.y1); R.to_csv(f"met/tada_class_ratio_{a.y1}_vs_{a.y0}_v1.csv", index=False); print(f"[F10k] class ratios {a.y1} over {a.y0}, {len(R)} sites with >= 120 weekdays each year"); print(R.to_string(index=False))
    F = flags_by_quarter(C); print("[F10k] jump flags by quarter (stations, flagged, share):"); print(F.to_string())
    J = jumps(C, a.q, a.minwk); J.to_csv(f"met/tada_class_jump_{a.q}_v1.csv", index=False); print(f"[F10k] flagged sites at {a.q}: {len(J)}; adjacent-pair moves {int(J.adjacent_pair.sum()) if len(J) else 0}; moves that cross the heavy boundary {int(J.touches_heavy.sum()) if len(J) else 0}"); print(J.to_string(index=False))
def fixture():
    import tempfile; d = tempfile.mkdtemp(); p = os.path.join(d, "c.csv"); rows = []
    for q, f5, f4, f8, f6, jump in [("2025Q3", .4, .01, .2, .1, False), ("2025Q4", .4, .01, .2, .1, False), ("2026Q1", .1, .31, .05, .25, True)]:
        rows.append(dict(site="s1", q=q, F4=f4, F5=f5, F6=f6, F7=0.0, F8=f8, F9=.2, F10=.0, truck_per_weekday=900.0 if q < "2026" else 1000.0, n_weekdays=65, class_jump_vs_prev_quarter=jump))
    for q in ["2024Q1", "2024Q2", "2025Q1", "2025Q2"]: rows.append(dict(site="s1", q=q, F4=.01, F5=.4, F6=.1, F7=0.0, F8=.2, F9=.2, F10=.0, truck_per_weekday=1000.0 if q < "2025" else 900.0, n_weekdays=65, class_jump_vs_prev_quarter=False))
    pd.DataFrame(rows).to_csv(p, index=False); C = load(p); R = ratios(C, 2024, 2025); J = jumps(C, "2026Q1")
    assert abs(R.trucks_ratio.iloc[0] - 0.9) < 1e-9 and abs(R.heavy_ratio.iloc[0] - 0.9) < 1e-9, R
    assert len(J) == 1 and J.largest_gain.iloc[0] == "F4" and J.largest_loss.iloc[0] == "F5" and bool(J.adjacent_pair.iloc[0]) and not bool(J.touches_heavy.iloc[0]), J
    print("fixture passed: year ratios weekday-weighted; the planted F5->F4 move is read as an adjacent pair that does not cross the heavy boundary")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--csv", default=os.path.join("met", "tada_class_share_v1.csv")); ap.add_argument("--y0", type=int, default=2024); ap.add_argument("--y1", type=int, default=2025); ap.add_argument("--q", default="2026Q1"); ap.add_argument("--minwk", type=int, default=20); ap.add_argument("--fixture", action="store_true")
    a = ap.parse_args(); fixture() if a.fixture else main(a)
