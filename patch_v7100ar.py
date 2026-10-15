r"""patch_v7100ar.py -- CEAR TeX v7.100aq -> v7.100ar (2026-10-15, chat v1.0.24). Inserts the fig:networkprofile figure* after the figure that
holds \label{fig:nightgrid}; adds the forward reference inside the 8.2 Network-shift dlw; changelog. Refuses to run twice. Usage: python patch_v7100ar.py [selftest]"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
CAP = "\\begin{figure*}[tp]\\centering\\includegraphics[width=\\textwidth]{fig_network_profile.pdf}\n\\caption{Weekday diurnal profiles at sixteen Drakewell stations (all-vehicle hourly shares; \\repofile{hh_network_profile_fig.py} v0.4 on \\repofile{met/drakewell_profile_v1.csv}). (a) Jensen--Shannon distance between the post- and pre-opening profiles, $\\mathrm{JS}_\\tau$, against the distance between the 2025 control and summer 2024, $\\mathrm{JS}(\\mathrm{yr})$; hue by station class; the shaded side is $\\mathrm{JS}_\\tau<\\mathrm{JS}(\\mathrm{yr})$, where the opening moved a station's rhythm by less than one ordinary year does (sage wash at $0.35$, every marker hue $\\ge3{:}1$ against it; \\repofile{met/fig_network_profile_contrast_v1.csv}). (b) Post-opening profiles grouped by peak hour---06--07 (Brampton Road, Jimmy DeLoach Parkway, the I-16 ramp to SR~204), 12 (Grange Road), 15--18 (every interstate, far-field and arterial station, and Louisville Road)---group mean over faint station curves; the peak hour is identical before and after the opening at all sixteen. (c) Night share (20--05) post- against pre-opening on the identity line. \\judgement{$H_0$: no station's profile moved at $\\tau$ by more than it moves between years. Statistic: $\\sqrt{\\mathrm{JSD}}$ in bits. Observed: fifteen of sixteen stations lie on the shaded side ($\\mathrm{JS}_\\tau$ $0.010$--$0.030$); the exception is 519828, Savannah Harbor Parkway to US~17 ($0.055$ across $\\tau$ against $0.068$ between years), whose 17:00 share rose from $0.091$ to $0.107$ and whose night share fell from $0.113$ to $0.090$---the one evening peak that sharpened after the opening, still inside its own year-to-year range. Night shares move by less than $0.012$ elsewhere; Brampton's $0.166\\to0.150$ against the 2025 control is $0.151\\to0.150$ against the spring. Conclusion: $H_0$ is retained at fifteen stations and not rejected at the sixteenth; the daily rhythm is a property of the road, not of the opening---Grange Road's midday peak is the terminal's gate day and Brampton's 06:00 spike ($11\\%$ of the day in one hour) predates $\\tau$ by two summers. All-vehicle shares; the heavy-class profile is not drawn (hourly class counts are allocated, not observed).} \\repofile{met/hh_network_profile_decomp_v1.csv}. \\tabback{sec:s82}{8.2\\ Network flow and freight dose}}\\label{fig:networkprofile}\n\\end{figure*}"
REF_A = '510129 stands on seven post weeks.}'
REF_N = '510129 stands on seven post weeks; Fig.~\\ref{fig:networkprofile} draws the sixteen diurnal profiles and their JS distances.}'
CH = "% v7.100ar (2026-10-15, chat v1.0.24): fig:networkprofile (hh_network_profile_fig.py v0.4: (c) title clear of (b)'s x-label; (a) JS_tau < JS(yr) side shaded with a contrast-checked sage wash) as figure* after fig:nightgrid; forward reference from the 8.2 Network-shift dlw."
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100ar (2026-10-15" in t: sys.exit("already present -- nothing done")
    assert "fig:networkprofile" not in t, "fig:networkprofile already in the TeX -- inspect before patching"
    assert t.count(REF_A) == 1, ("dlw anchor", t.count(REF_A)); t = t.replace(REF_A, REF_N); L = t.split("\n")
    il = [k for k, l in enumerate(L) if "\\label{fig:nightgrid}" in l]; assert len(il) == 1, ("nightgrid label", il)
    ie = next(k for k in range(il[0], len(L)) if L[k].lstrip().startswith("\\end{figure"))
    L[ie + 1: ie + 1] = CAP.split("\n")
    ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CH); t = "\n".join(L)
    open(F, "w", encoding="utf-8", newline="\n").write(t)
    print("after: ", len(t), hashlib.sha1(t.encode()).hexdigest()[:12], "| figure* inserted after L%d; dlw forward reference; changelog after L%d" % (ie + 1, ich + 1))
def selftest():
    global F; F = "_fx_v7100ar.tex"
    open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100aq: z", "\\begin{figure*}[tp]", "\\caption{x}\\label{fig:nightgrid}", "\\end{figure*}", "next", "\\dlw{\\textsc{Network shift} ... " + REF_A + "{s}", "end"]))
    main(); L = open(F, encoding="utf-8").read().split("\n")
    assert L[1] == CH and L[5] == CAP.split("\n")[0] and L[7] == "\\end{figure*}" and L[8] == "next" and REF_N in L[9], L
    assert CAP.count("{") == CAP.count("}") and CAP.count("$") % 2 == 0, "braces/math"
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
