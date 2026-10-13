"""build_v790.py -- 2026-10-12 CEAR v1.0.18. TeX v7.89 -> v7.90 in place (input must be 357,989 chars, sha1 f1aa3c26fd9e).
tab:heavydose rows take the station descriptions of met/tada_station_coords_v1.csv and a wedge mark. Correction: THREE counted roads lie
inside the Garden City wedge of all four receptors (Brampton Rd, Grange Rd, Jimmy DeLoach Pkwy); Grange (0.99) and DeLoach (0.97) carry no
winter deficit, so `the one arterial inside every wedge' becomes `one of three, and the only one with a deficit' in the caption and in 8.2.1.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(t.encode()).hexdigest()[:12]; assert (len(t), h0) == (357989, "f1aa3c26fd9e"), ("input is not v7.89", len(t), h0)
def rep(old, new):
    global t; assert t.count(old) == 1, (t.count(old), old[:70]); t = t.replace(old, new)
ROWS = 'Louisville Rd E of I-516 & 233 & 355 [345, 367] & 293 [284, 305] & 1.52 & 1.26 & 0.85\\\\\nBrampton Rd E of Main St $\\blacktriangle$ & 289 & 218 [213, 223] & 268 [258, 277] & 0.75 & 0.93 & 0.79\\\\\nGrange Rd W of Jimmy DeLoach Pkwy $\\blacktriangle$ & 1966 & 2082 [2014, 2133] & 2427 [2324, 2556] & 1.06 & 1.23 & 0.99\\\\\nJimmy DeLoach Pkwy N of Grange Rd $\\blacktriangle$ & 6867 & 6882 [6762, 7018] & 7223 [7019, 7460] & 1.00 & 1.05 & 0.97\\\\\nI-516 W of SR 25 Conn & 2165 & 2456 [2435, 2477] & 2763 [2648, 2837] & 1.13 & 1.28 & 1.13\\\\\nI-516 W of SR 204 (camera) & 542 & 573 [534, 615] & 306 [293, 319] & 1.06 & 0.56 & 0.54\\\\\nSR 404 Spur to I-16 (camera) & 499 & 545 [530, 565] & 434 [411, 451] & 1.09 & 0.87 & 0.92\\\\\nUS 17, Liberty Co. & 366 & 348 [339, 359] & 305 [293, 318] & 0.95 & 0.83 & 0.77\\\\\nUS 17 W of I-95, Bryan Co. & 1660 & 1625 [1580, 1668] & 1595 [1558, 1630] & 0.98 & 0.96 & 0.90\\\\\nFord Ave W of SR 25, Bryan Co. & 448 & 411 [401, 419] & 417 [395, 448] & 0.92 & 0.93 & 0.99\\\\\nI-16 W of SR 30, Bryan Co. & 9353 & 9516 [9433, 9567] & 9322 [9280, 9361] & 1.02 & 1.00 & 0.95\\\\\nSR 204 W of I-95 & 559 & 647 [610, 683] & 667 [641, 693] & 1.16 & 1.19 & 1.01\\\\\nAbercorn St S of DeRenne Ave & 257 & 253 [244, 262] & 245 [239, 252] & 0.98 & 0.95 & 0.93\\\\\nHabersham St N of Stephenson Ave & 51 & 57 [55, 60] & 57 [54, 60] & 1.12 & 1.12 & 0.98\\\\\nSavannah Harbor Pkwy to US 17 SB & 39 & 37 [34, 40] & 32 [29, 35] & 0.95 & 0.82 & 0.94\\\\'
i = t.index(r"\label{tab:heavydose}"); j = t.rfind(r"\begin{table", 0, i); k = t.index(r"\end{table*}", i) + len(r"\end{table*}"); blk = t[j:k]
a = blk.index(r"\midrule") + len(r"\midrule") + 1; b = blk.index(r"\midrule \multicolumn{7}")
blk2 = blk[:a] + ROWS + "\n" + blk[b:]
blk2 = blk2.replace(r"Among the thirteen non-camera stations the winter ratio is below $0.85$ at two: US~17 in Liberty County and Brampton Road.}",
    r"$\blacktriangle$ marks the three counted roads inside the Garden City wedge of all four receptors (\repofile{met/tada_station_coords_v1.csv}). Among the thirteen non-camera stations the winter ratio is below $0.85$ at two, US~17 in Liberty County and Brampton Road; the other two wedge roads, Grange Road and Jimmy DeLoach Parkway, sit at $0.99$ and $0.97$.}")
assert blk2 != blk and blk2.count("blacktriangle") >= 4, "table block not as expected"; t = t.replace(blk, blk2)
rep(r"among thirteen non-camera stations only US~17 and Brampton Road fall below $0.85$ of the prior winter, Brampton Road is the one inside every Garden City wedge, and its count closes by July--October 2026, which is the no-step reading of \tabref{tab:tadawin}.}",
    r"among thirteen non-camera stations only US~17 and Brampton Road fall below $0.85$ of the prior winter; of the three counted roads inside every Garden City wedge, Brampton Road alone carries the deficit, and it closes by July--October 2026, which is the no-step reading of \tabref{tab:tadawin}.}")
rep(r"Across the thirteen non-camera stations the winter of 2025--26 holds two ratios below $0.85$, US~17 in Liberty County and Brampton Road, and the rest sit within a tenth of unity or above it; Brampton Road is the only counted arterial inside the Garden City wedge of all four receptors",
    r"Across the thirteen non-camera stations the winter of 2025--26 holds two ratios below $0.85$, US~17 in Liberty County and Brampton Road, and the rest sit within a tenth of unity or above it. Three counted roads lie inside the Garden City wedge of all four receptors, Brampton Road, Grange Road and Jimmy DeLoach Parkway, and only the first carries a deficit, so the deficit belongs to one arterial and not to the wedge")
i = t.find("% v7.89 (2026-10-12"); assert i > 0
t = t[:i] + "% v7.90 (2026-10-12, chat v1.0.18): tab:heavydose rows named from met/tada_station_coords_v1.csv with the all-four-wedge mark; correction -- three counted roads sit inside every Garden City wedge (Brampton, Grange, Jimmy DeLoach), only Brampton carries the winter deficit; caption and 8.2.1 reworded.\n" + t[i:]
assert t.count("{") == t.count("}")
open(P, "w", encoding="utf-8", newline="\n").write(t); print(len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
