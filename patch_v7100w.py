"""patch_v7100w.py -- CEAR TeX v7.100v -> v7.100w (2026-10-14, chat v1.0.23). Content-anchored; no hash or length gate.
(1) Figure 17 caption rebuilt on hh_night_grid_v02 (met/*_v2.csv): judgement-contract form, three baselines, dusk shift, correlated intervals.
(2) The 8.2.1 sentence that reads Figure 17 rebuilt as one period around the new judgement.
(3) One two-argument dlw line (count-side separability Oath) inserted after the 'Multiprocess test, Louisville arc' dlw line in the 8.2 panel.
(4) Changelog line after the last '% v7.100' entry. Refuses to run twice. Writes LF; prints old/new length and sha1.
Usage: python patch_v7100w.py [selftest]
"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
NEWCAP = "\\caption{Weekday share of daily volume by clock bin on Brampton Road (510107) and Louisville Road (510649), both directions, in four 79-day windows: summer 2024, the 2025 control, pre-opening 2026 and post-opening 2026, on jointly complete days (51, 57, 56 and 57 of 57), with one-week calendar-block intervals, pointwise. \\judgement{$H_0$: the night share (20--05) is unchanged after 15 July 2026 against each of the three pre-windows. Statistic: post-opening minus baseline share, percentage points. Night: against the 2025 control, Brampton E $-1.86$ $[-2.66,-1.05]$, Louisville W $-0.73$ $[-1.72,-0.00]$; against summer 2024, Louisville E $-0.58$ $[-1.18,-0.08]$; the nine remaining night contrasts cross zero, all four against pre-2026 among them. Dusk (17--20): Brampton E $+3.09$, $+1.75$ and $+1.27$ against the control, summer 2024 and pre-2026, each excluding zero; Brampton W $+2.38$ and $+1.31$ against the first two. Second-half minus first-half rows are within their intervals in every post-opening bin; the pre-2026 window drifts on Louisville E (night $-1.08$, dusk $-2.47$, day $+1.79$). Conclusion: $H_0$ is retained on every channel against two of the three baselines and rejected on Brampton E against the 2025 control alone, which is the one window whose night share sits above the other three; the shift the counts record after the opening is an evening one on Brampton, not a night one, and the channels' bootstrap draws are correlated at 0.43--0.84, so the four intervals are nearer two tests than four. Not a night increment, not a connector effect; the heavy-class hourly allocation remains a proxy and is not drawn.} \\repofile{met/hh_night_grid_v2.csv}; \\repofile{met/hh_night_jointcorr_v2.csv}; \\repofile{met/hh_night_coverage_v2.csv}. \\tabback{sec:s82}{8.2\\ Network flow and freight dose}}\\label{fig:nightgrid}"
S821 = "Because the night share on both legacy streets stays inside the range of its three pre-windows once summer 2024 is restored as a baseline, and because the one contrast that does exclude zero against every baseline is Brampton's evening share (17--20) rather than its night share, the judgement of Fig.~\\ref{fig:nightgrid} leaves the legacy streets within the temporal scope of the coalition case while relocating the counted shift to the transition hours the stability classification cannot assign; and since the counters observe passing vehicles rather than waiting, payment or destination, the resident-side exposure question can be joined to the driver-side scheduling question only as a hypothesis to test, not as a shared loss already measured."
OATH = "\\dlw{Count-side separability, Brampton--Louisville, 2025 control. $\\rho_0$ 0.52 $[0.07,1.07]$; cross-covariance asymmetry $+0.16/+0.32/+0.20$ at lags 1/3/7 business days, excluding zero at lag 3 with one-week blocks and at lag 7 with four-week blocks only; $\\rho_{LB}(3)$ $-0.33$ $[-0.63,-0.08]$, Louisville's residual leading Brampton's, negatively; separability residuals within $\\pm0.15$ of zero, crossing it at lags 1 and 3. Oath: on the 2025 control the count residuals are consistent with space--time separability at lags 1--3; the lag-3 asymmetry is the first directional statement the counts yield and is conditional, exploratory and not causal; street contrasts in Fig.~\\ref{fig:nightgrid} carry correlated pointwise intervals (0.43--0.84) and a joint interval is owed. The remaining three windows and two pairs are read next.}{hh\\_count\\_septest.py v0.2.1; met/hh\\_count\\_covdiagnostics\\_v2.csv; met/hh\\_night\\_jointcorr\\_v2.csv}"
CHANGELOG = '% v7.100w (2026-10-14, chat v1.0.23): Figure 17 caption rebuilt on hh_night_grid_v02 (summer24 third baseline, four clock bins, drift rows, joint correlations; met/hh_night_grid_v2, hh_night_jointcorr_v2, hh_night_coverage_v2); 8.2.1 reading sentence as one period; count-side separability Oath dlw after the Louisville-arc multiprocess line (hh_count_septest v0.2.1, ctrl25 B--L). SO2 and count screening (hh_metric_screen.py v0.1) read in READING_NOTES AO; ceiling sentences wait on anchors.'
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); L = t.split("\n")
    print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "Count-side separability" in t: sys.exit("already present -- nothing done")
    ic = [i for i, l in enumerate(L) if l.startswith("\\caption{Weekday traffic outside the 06:00--18:00 daytime band.") and "\\label{fig:nightgrid}" in l]
    assert len(ic) == 1, ("caption anchor", ic)
    assert L[ic[0] - 1].rstrip().endswith("\\figfile{fig_night_grid}"), L[ic[0] - 1][-60:]
    i8 = [i for i, l in enumerate(L) if l.startswith("The judgement of Fig.~\\ref{fig:nightgrid} leaves the legacy streets")]
    assert len(i8) == 1, ("8.2.1 anchor", i8)
    im = [i for i, l in enumerate(L) if "Multiprocess test, Louisville arc" in l and l.lstrip().startswith("\\dlw")]
    assert len(im) == 1, ("multiprocess dlw anchor", im)
    ich = [i for i, l in enumerate(L) if l.startswith("% v7.100")]; assert ich, "changelog anchor"
    L[ic[0]] = NEWCAP; L[i8[0]] = S821
    for idx, line in sorted([(im[0] + 1, OATH), (max(ich) + 1, CHANGELOG)], reverse=True): L.insert(idx, line)
    s = "\n".join(L); open(F, "w", encoding="utf-8", newline="\n").write(s)
    print("after: ", len(s), hashlib.sha1(s.encode()).hexdigest()[:12], "| caption L%d, 8.2.1 L%d, dlw after L%d, changelog after L%d" % (ic[0] + 1, i8[0] + 1, im[0] + 1, max(ich) + 1))
def selftest():
    fx = ["% v7.100m (2026-10-14, chat v1.0.22): x", "% v7.100v (2026-10-14): y", "text",
          "The judgement of Fig.~\\ref{fig:nightgrid} leaves the legacy streets within the temporal scope.",
          "\\dlw{Multiprocess test, Louisville arc. stuff}{src}", "\\dlw{$\\beta_I$ line}{src}",
          "\\begin{figure*}[tp]\\centering\\figfile{fig_night_grid}",
          "\\caption{Weekday traffic outside the 06:00--18:00 daytime band. old \\judgement{old} \\repofile{x}. \\tabback{sec:s82}{8.2\\ Network flow and freight dose}}\\label{fig:nightgrid}", "end"]
    global F; F = "_fx_v7100w.tex"; open(F, "w", encoding="utf-8", newline="\n").write("\n".join(fx)); main()
    L = open(F, encoding="utf-8").read().split("\n")
    assert L[2] == CHANGELOG and L[6].startswith("\\dlw{Count-side") and L[-2] == NEWCAP and L[4] == S821, L
    for x in (NEWCAP, OATH, S821): assert x.count("{") == x.count("}"), "braces"
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
