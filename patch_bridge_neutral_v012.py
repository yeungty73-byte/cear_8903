"""patch_bridge_neutral_v012.py -- hh_bridge_neutral.py v0.1.1 -> v0.1.2 (2026-10-15). Assumption register row `neutral slice': the slope of excess on X
is fitted linear, while tab:bridge found y concave in X (y ~ log10 X). v0.1.2 prints, per site, the decile means of excess against the decile medians
of X inside the neutral slice, the slope over the lower five deciles and over the upper five, and their ratio; the summary gains dec_slope_lo,
dec_slope_hi, linearity (`linear' if the ratio lies in [0.5, 2], `concave' if < 0.5, `convex' if > 2). Pre-registered reading: `concave' means the
neutral-slice coefficient is a scale-dependent summary like the all-class one and the kernel's form, not only its inputs, is at issue on this slice.
Content-anchored; refuses to run twice."""
import sys
F = "hh_bridge_neutral.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.2" in t: sys.exit("already v0.1.2 -- nothing done")
A1 = '        b_all = np.polyfit(d[xcols[s]], d[exc[s]], 1)[0]; lo, hi = block_boot(d.set_index("day", drop=False), xcols[s], exc[s], B)\n'
A2 = '        summ.append(dict(site=s, n=len(d), umin=umin, z0=z0, slope=round(b_all, 3), lo=round(lo, 3), hi=round(hi, 3), excl0=bool(lo > 0 or hi < 0),\n'
A3 = 'hh_bridge_neutral.py v0.1.1 ('
for a in (A1, A2, A3): assert t.count(a) == 1, ("anchor", a[:40], t.count(a))
t = t.replace(A1, A1 + '        dq = d.assign(dec=pd.qcut(d[xcols[s]].rank(method="first"), 10, labels=False)).groupby("dec").agg(x=(xcols[s], "median"), y=(exc[s], "mean"))\n'
                       '        b_lo = np.polyfit(dq.x.iloc[:5], dq.y.iloc[:5], 1)[0] if dq.x.iloc[:5].std() > 0 else np.nan; b_hi = np.polyfit(dq.x.iloc[5:], dq.y.iloc[5:], 1)[0] if dq.x.iloc[5:].std() > 0 else np.nan\n'
                       '        lr = (b_hi / b_lo) if (b_lo == b_lo and b_lo != 0) else np.nan; lin = "linear" if (lr == lr and 0.5 <= lr <= 2) else ("concave" if (lr == lr and lr < 0.5) else ("convex" if lr == lr else "n/a"))\n'
                       '        print(f"  {s} neutral-slice deciles (X median -> mean excess): " + "; ".join(f"{x:.4f}->{y:+.2f}" for x, y in zip(dq.x, dq.y)) + f" | slope lower five {b_lo:.2f}, upper five {b_hi:.2f}, ratio {lr:.2f} -> {lin}")\n')
t = t.replace(A2, '        summ.append(dict(site=s, n=len(d), umin=umin, z0=z0, slope=round(b_all, 3), lo=round(lo, 3), hi=round(hi, 3), excl0=bool(lo > 0 or hi < 0), dec_slope_lo=round(b_lo, 3) if b_lo == b_lo else np.nan, dec_slope_hi=round(b_hi, 3) if b_hi == b_hi else np.nan, linearity=lin,\n')
t = t.replace(A3, 'hh_bridge_neutral.py v0.1.2 (decile linearity check on the neutral slice) (')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_bridge_neutral.py -> v0.1.2")
