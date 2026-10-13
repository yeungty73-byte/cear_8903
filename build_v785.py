"""build_v785.py -- 2026-10-12 CEAR v1.0.18. TeX v7.84 -> v7.85 in place, every edit asserted; prints the hash line.
What changed and why: hh_so2_method_audit.py on the full AQS sampleData (method_code, detection_limit, poc, 2024-01..2026-08) found method
060 and MDL 2.0 ppb at both SO2 analysers with no change in any field; the monthly floor shows 1002 re-zeroed in 2025-02 and 0021 in
2025-06. Neither coincides with the 2025-10 end of the >= 10 ppb hours, so the hedge written into v7.84 (`instrument event not excluded')
is closed: the stop returns to the emission side. tab:so2method is added; the 8.4 Note line, tab:so2nwr takeaway, the `Bearing by kernel
regression' remark, tab:attrib row 3 and the tab:localstatus4 row are reworded accordingly. The 0021 `step in the lay-berth month' of
the regime table was an artefact of the regime boundaries (quiet_post spans the June re-zero); the monthly series dates it.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(t.encode()).hexdigest()[:12]; assert (len(t), h0) == (332430, "e3875da4b5dc"), ("input is not v7.84", len(t), h0)
def rep(old, new):
    global t; assert t.count(old) == 1, (t.count(old), old[:70]); t = t.replace(old, new)

rep(r"\dl{\textsc{Note.} The second SO$_2$ monitor, 0021, steps down with 1002 in the lay-berth month (\tabref{tab:so2nwr}, lower block). $\therefore$ the 2025-10 stop $\nvdash$ emission side until the method and detection-limit fields of both analysers are read (\repofile{hh_so2_method_audit.py}).}{\repofile{met/so2\_episode\_0021\_v1.csv}}",
    r"\dl{\textsc{Note.} Method, detection limit and POC are unchanged at both SO$_2$ analysers from 2024-01 to 2026-08; the floor of 1002 is re-zeroed in 2025-02 and that of 0021 in 2025-06 (\tabref{tab:so2method}). $\therefore$ the 2025-10 stop $\vdash$ the emission side; no instrument event shares its month.}{\repofile{met/so2\_method\_audit\_v1.csv}}")

rep(r"the two uncertainty formulas agree within a factor of $1.3$; monitor 0021 steps down in the same month, so the stop is dated and not yet placed on the emission side.} \tabback{sec:s84}{\S8.4}}\label{tab:so2nwr}",
    r"the two uncertainty formulas agree within a factor of $1.3$; the fall of monitor 0021 is a re-zero dated 2025-06 (\tabref{tab:so2method}), so the stop is dated and stands on the emission side.} \tabback{sec:s84}{\S8.4}}\label{tab:so2nwr}")

rep(r"\begin{figure}[H]\centering\figfile{fig_so2_nwr}",
    r"""\begin{table}[H]\centering\footnotesize\caption{Instrument audit of the two SO$_2$ analysers on the full AQS sample record (\repofile{hh_so2_method_audit.py}; \repofile{hh_aqs_so2_full_pull.py}; \repofile{met/so2_method_audit_v1.csv}): method code, detection limit and POC by site across 2024-01..2026-08, the months in which any of them changes, and the re-zero months read from the monthly floor $p_{05}$. \takeaway{No field changes at either analyser in the span; each floor is re-zeroed once, 1002 in 2025-02 and 0021 in 2025-06, eight and four months before the 2025-10 end of the $\ge10$~ppb hours; the step the regime table placed in the lay-berth month was the June re-zero straddling a regime boundary. $\therefore$ the stop is not an instrument event.} \tabback{sec:s84}{\S8.4}}\label{tab:so2method}
\stripes\begin{tabular}{@{}lccccl@{}}\toprule \headrow site & POC & method & MDL, ppb & field changes & re-zero (floor $p_{05}$ before $\to$ after)\\\midrule
1002 Savannah--L\&A & 3 & 060 & 2.0 & none & 2025-02 ($1.9\to0.0$)\\
0021 & 1 & 060 & 2.0 & none & 2025-06 ($1.4\to-0.1$); one-month dip 2024-10 ($0.8\to0.0\to0.4$)\\\bottomrule\end{tabular}\end{table}
\begin{figure}[H]\centering\figfile{fig_so2_nwr}""")

rep(r"Status: bearing $\vdash$ one source; its date $\nvdash$ the emission side while 0021 steps down with it.} \tabback{sec:s84}{\S8.4}}\label{fig:so2nwr}",
    r"Status: bearing $\vdash$ one source; the date of its stop $\vdash$ the emission side (\tabref{tab:so2method}).} \tabback{sec:s84}{\S8.4}}\label{fig:so2nwr}")

rep(r"The peak's amplitude falls twelve-fold into the floor period while the remainder of the rose falls two-fold, and the county's second monitor falls ten-fold in the same month (\tabref{tab:so2nwr}, lower block). \takeaway{The bearing is settled; the date of the stop is shared with an instrument event at the other monitor, and the method and detection-limit fields of both analysers decide which side the date belongs to (\repofile{hh_so2_method_audit.py}).} \tabback{sec:s85}{\S8.5}\end{rem}",
    r"The peak's amplitude falls twelve-fold into the floor period while the remainder of the rose falls two-fold; the county's second monitor falls in the same season, and \tabref{tab:so2method} dates that fall to a re-zero four months earlier. \takeaway{The bearing and the date are settled on the instrument side; what remains is the name, and the inventory supplies it (\repofile{hh_so2_point_sources.py}).} \tabback{sec:s85}{\S8.5}\end{rem}")

rep(r"monitor 0021 steps down in the same month; GCT-sector PM$_{2.5}$ onset 2025-12-01 on every grid; the source is unnamed & not separated; dated; instrument event not excluded\\",
    r"no method, MDL or POC change at either analyser and no re-zero in that month (\tabref{tab:so2method}); GCT-sector PM$_{2.5}$ onset 2025-12-01 on every grid; the source is unnamed & not separated; dated; instrument event excluded\\")

rep(r"0021 steps down the same month, so the date awaits the analyser method audit",
    r"method 060, MDL 2.0 and POC constant at both analysers and the re-zeros fall in 2025-02 and 2025-06 (\tabref{tab:so2method}), so the date stands")

rep(r"data cut 2026-10-01 \(\cdot\) prelim v7.84\par", r"data cut 2026-10-01 \(\cdot\) prelim v7.85\par")
i = t.find("% v7.84 (2026-10-12"); assert i > 0
t = t[:i] + "% v7.85 (2026-10-12, chat v1.0.18): instrument audit closes the v7.84 hedge -- method 060, MDL 2.0, POC constant at 1002 and 0021 over 2024-01..2026-08; re-zeros 2025-02 (1002) and 2025-06 (0021); the 2025-10 stop stands on the emission side. tab:so2method added; 8.4 Note, tab:so2nwr takeaway, fig:so2nwr judgement, `Bearing by kernel regression' remark, tab:attrib row 3, tab:localstatus4 row reworded.\n" + t[i:]
assert t.count("{") == t.count("}")
open(P, "w", encoding="utf-8", newline="\n").write(t)
print(len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
