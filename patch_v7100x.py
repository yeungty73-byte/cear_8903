"""patch_v7100x.py -- CEAR TeX v7.100w -> v7.100x (2026-10-14, chat v1.0.23). Content-anchored; refuses to run twice.
(1) dl Note (count ceiling) inserted after the 8.2 panel line beginning '\\dl{\\textsc{Note.} The window contrasts of $H_{rt}$'.
(2) dl Gauge (SO2 ceiling) inserted after the 8.4 panel line beginning '\\dl{\\textsc{Gauge} (SO$_2$). The monthly floor'.
(3) Changelog line after the last '% v7.100' entry.  Usage: python patch_v7100x.py [selftest]
"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
NOTE = "\\dl{\\textsc{Note} (count ceiling). On the legacy heavy series the residual autocorrelation at one business day is $0.37$--$0.44$ and the first lag below $0.1$ is $8$--$16$ business days (Brampton $8$--$10$, Louisville $10$--$16$, Grange $9$--$10$, I-516 $4$--$10$); the week holds $0.38$--$0.54$ of the variance, the month $0.31$--$0.39$ and the year $0.15$--$0.25$; month-of-year explains $6$--$15$ percent and weekday $5$--$10$. $\\therefore$ the admissible unit is the week and the admissible block is two to four weeks, so the one-week-block intervals of \\tabref{tab:tadawin}, \\tabref{tab:heavydose} and Fig.~\\ref{fig:nightgrid} under-cover the dependence and are read beside their two- and four-week rows where those exist; the camera site 510138's heavy series ($\\mathrm{acf}_{30}=0.51$, no independence lag inside 60 days) is a classifier trend and stays set aside.}{\\repofile{hh_metric_screen.py}; \\repofile{met/hh_metric_screen_counts_v1.csv}}"
GAUGE = '\\dl{\\textsc{Gauge} (SO$_2$ ceiling). Of $22{,}383$ hours at 1002, $87.5$ percent lie at or below the $2$~ppb limit; skewness $9.8$, excess kurtosis $134$; the $2{,}788$ hours above the limit are themselves right-skewed on the log scale ($1.5$). Hour, month and weekday explain $2.5$, $3.2$ and $0.1$ percent of the variance; residual autocorrelation $0.72$ at one hour, first below $0.1$ at $32$~h; the day holds $0.33$ of the variance, the month $0.11$, the year $0.05$. $\\therefore$ the record is a censored episode series with no clock: its admissible statistics are exceedance frequency and exceedance magnitude at the hour, organised into episodes, with bootstrap blocks of two days or longer; a mean at any level is a floor with a tail on it, and the monthly $p_{99}$ and share$\\ge$MDL of \\tabref{tab:so2cp} and Fig.~\\ref{fig:porttrend}c are the two statistics this gauge permits.}{\\repofile{hh_metric_screen.py}; \\repofile{met/hh_metric_screen_so2_v1.csv}}'
CHANGELOG = '% v7.100x (2026-10-14, chat v1.0.23): two gauge lines from hh_metric_screen.py v0.1.1 -- count ceiling (week; blocks 2--4 weeks; 510138 heavy set aside as classifier trend) as a dl Note after the tab:tadawin Note in the 8.2 panel; SO2 ceiling (censored episode series, hour-level exceedance statistics, blocks >= 32 h) as a dl Gauge after the SO2 floor Gauge in the 8.4 panel. READING_NOTES AP.'
A1 = "\\dl{\\textsc{Note.} The window contrasts of $H_{rt}$"
A2 = "\\dl{\\textsc{Gauge} (SO$_2$). The monthly floor"
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); L = t.split("\n")
    print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "(count ceiling)" in t or "(SO$_2$ ceiling)" in t: sys.exit("already present -- nothing done")
    i1 = [i for i, l in enumerate(L) if l.startswith(A1)]; assert len(i1) == 1, ("count Note anchor", i1)
    i2 = [i for i, l in enumerate(L) if l.startswith(A2)]; assert len(i2) == 1, ("SO2 Gauge anchor", i2)
    ich = [i for i, l in enumerate(L) if l.startswith("% v7.100")]; assert ich, "changelog anchor"
    for idx, line in sorted([(i1[0] + 1, NOTE), (i2[0] + 1, GAUGE), (max(ich) + 1, CHANGELOG)], reverse=True): L.insert(idx, line)
    s = "\n".join(L); open(F, "w", encoding="utf-8", newline="\n").write(s)
    print("after: ", len(s), hashlib.sha1(s.encode()).hexdigest()[:12], "| Note after L%d, Gauge after L%d, changelog after L%d" % (i1[0] + 1, i2[0] + 1, max(ich) + 1))
def selftest():
    fx = ["% v7.100w (2026-10-14): y", "x", A1 + " and their intervals are in \\tabref{tab:tadawin}.}{\\repofile{a}}", "y",
          A2 + " $p_{05}$ is the zero estimate.}{\\repofile{b}}", "z"]
    global F; F = "_fx_v7100x.tex"; open(F, "w", encoding="utf-8", newline="\n").write("\n".join(fx)); main()
    L = open(F, encoding="utf-8").read().split("\n"); assert L[1] == CHANGELOG and L[4] == NOTE and L[7] == GAUGE, L
    for x in (NOTE, GAUGE): assert x.count("{") == x.count("}"), "braces"
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
