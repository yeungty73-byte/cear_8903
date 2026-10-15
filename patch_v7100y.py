"""patch_v7100y.py -- CEAR TeX v7.100x -> v7.100y (2026-10-14, chat v1.0.23). Replaces the count-ceiling Note (one line, anchored on its opening)
with the corrected statement on block length; adds the changelog line. Refuses to run twice. Usage: python patch_v7100y.py [selftest]"""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
NEW = "\\dl{\\textsc{Note} (count ceiling). On the legacy heavy series the residual autocorrelation at one business day is $0.37$--$0.44$ and the first lag below $0.1$ is $8$--$16$ business days (Brampton $8$--$10$, Louisville $10$--$16$, Grange $9$--$10$, I-516 $4$--$10$); the week holds $0.38$--$0.54$ of the variance, the month $0.31$--$0.39$ and the year $0.15$--$0.25$; month-of-year explains $6$--$15$ percent and weekday $5$--$10$. $\\therefore$ the admissible unit is the week; the one-week-block intervals of \\tabref{tab:tadawin}, \\tabref{tab:heavydose} and Fig.~\\ref{fig:nightgrid} under-cover that dependence, and lengthening the block does not repair it, because a 79-day window yields three four-week blocks and a three-block resample narrows the interval by small-sample bias rather than widening it (fixture: one-week width $34$, four-week $17$, truth $38$). The interval of record for a window contrast is therefore the difference of means with AR(1) effective sample sizes and a $t$ critical value, the count-side form of the Driscoll--Kraay correction (coverage $0.94$ on the fixture), with the block rows kept as sensitivity; the camera site 510138's heavy series ($\\mathrm{acf}_{30}=0.51$, no independence lag inside 60 days) is a classifier trend and stays set aside.}{\\repofile{hh_metric_screen.py}; \\repofile{met/hh_metric_screen_counts_v1.csv}; \\repofile{hh_tada_window.py}}"
CHANGELOG = '% v7.100y (2026-10-14, chat v1.0.23): the v7.100x count-ceiling Note corrected -- longer blocks narrow, not widen, on 79-day windows (three-block resample bias; hh_tada_window.py fixture 34/17 vs truth 38), so the interval of record is the AR(1) effective-n t interval, blocks as sensitivity. READING_NOTES AQ.'
A = "\\dl{\\textsc{Note} (count ceiling)."
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); L = t.split("\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "lengthening the block does not repair it" in t: sys.exit("already present -- nothing done")
    i = [k for k, l in enumerate(L) if l.startswith(A)]; assert len(i) == 1, ("Note anchor", i)
    assert "two- and four-week rows" in L[i[0]], "the v7.100x Note text is not the one expected"
    ich = [k for k, l in enumerate(L) if l.startswith("% v7.100")]; assert ich
    L[i[0]] = NEW; L.insert(max(ich) + 1, CHANGELOG)
    s = "\n".join(L); open(F, "w", encoding="utf-8", newline="\n").write(s)
    print("after: ", len(s), hashlib.sha1(s.encode()).hexdigest()[:12], "| Note L%d replaced, changelog after L%d" % (i[0] + 1, max(ich) + 1))
def selftest():
    global F; F = "_fx_v7100y.tex"
    open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100x: z", "a", A + " ... are read beside their two- and four-week rows where those exist; ...}{src}", "b"])); main()
    L = open(F, encoding="utf-8").read().split("\n"); assert L[1] == CHANGELOG and L[3] == NEW, L; assert NEW.count("{") == NEW.count("}")
    import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
