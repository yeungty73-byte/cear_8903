#!/usr/bin/env python
"""Evidence correction for hh_preliminary_analysis.tex. Exact line-prefix anchors, reports all counts, refuses ambiguity.
Preserves figure files and the user's float placement. Selftest is a fixture check, not compilation.
"""
from pathlib import Path
import sys
REPLACEMENTS = {'\\dl{\\textsc{Oath} 3. Non-separability': '\\dl{\\textsc{Oath} 3. Write the covariance as $\\Sigma$ and any fixed linear aggregation as $A$. Then $\\operatorname{Var}(Ay)=A\\Sigma A^\\top$, whether or not $\\Sigma$ is separable. Fixed site and time averages commute; different missingness weights or conditioning sets may change the estimand. Subtracting ty defines an excess but does not by itself remove cross-site dependence.}{covariance of a linear transformation}', '\\dl{\\textsc{Staircase.} Seven of ten satisfy': '\\dl{\\textsc{Staircase.} Month standardisation shifts a decile mean by as much as $0.423$ at og, $0.517$ at hh and $0.357$ at wv, exceeding the stated $0.15$ tolerance at every receptor. The original audit applied a second logarithm to the predictor and omitted missing quarters; its slope and annual-coverage outputs are invalid pending repair.}{\\repofile{met/hh_aggaudit_neutral_v1.csv}; \\repofile{hh_aggregation_audit.py}}', '\\dl{\\textsc{Status.} Refuted at the counted stations,': '\\dl{\\textsc{Status.} A transport-specific association has not been established under the tested observation and exposure models. Intervals containing zero do not establish equivalence or identify a shared clock as the cause. Month composition, common support and predictive calibration remain open; the sensors and route proxies are retained for triangulation.}{\\tabref{tab:coincidetest}; \\repofile{met/hh_aggaudit_neutral_v1.csv}\\dqed}', '\\dl{\\textsc{Note} (range, quantified).': '\\dl{\\textsc{Note} (range). Choi et al. fit an ultrafine-particle dilution curve within roughly 700~m; Table~4 separately reports PM$_{2.5}$ mass. Applying that curve to the PM$_{2.5}$ peak and extrapolating it to og is not a validated upper bound. Distance therefore motivates sensitivity checks; it does not exclude road influence.}{\\cite[Eq.~5, Table~4]{choi2012}; \\cite{hu2009}}', '\\dl{\\textsc{Status} (the judgement of Fig.~\\ref{fig:neutralslice},': '\\dl{\\textsc{Status} (Fig.~\\ref{fig:neutralslice}). The displayed contrasts are provisional. The seasonal-composition check fails at all three receptors, while the audit slope failed because $\\log_{10}(X+10^{-4})$ was logged twice. Refit on the supplied log predictor, enforce a common month distribution, and recompute joint intervals with calendar-day blocks before assigning indicator or dose-shaped labels.}{\\repofile{met/hh_aggaudit_neutral_v1.csv}; \\repofile{repair_aggregation_v012.py}\\dqed}'}
def apply(s):
    lines=s.splitlines(); reports=[]
    for old,new in REPLACEMENTS.items():
        hits=[i for i,line in enumerate(lines) if line.startswith(old)]
        if len(hits)>1:raise ValueError("ambiguous anchor "+old)
        if hits:lines[hits[0]]=new;reports.append((old,len(hits)))
        else:reports.append((old,0))
    for i,line in enumerate(lines):
        if line.startswith(r"\caption{Dose or indicator on the neutral slice.") and "SEASONAL AUDIT" not in line:
            note=r"\takeaway{SEASONAL AUDIT: the unadjusted decile curve fails the composition check at every receptor. The plotted intervals and labels are provisional until common-support standardisation and calendar-block inference are complete.} "
            pos=line.find(r"\tabback{")
            if pos<0:raise ValueError("neutral-slice caption has no final backlink; inspect before editing")
            lines[i]=line[:pos]+note+line[pos:]
    return "\n".join(lines)+"\n",reports
if sys.argv[1:]==["--selftest"]:
    fixture="\n".join(REPLACEMENTS)
    out,report=apply(fixture); assert all(n==1 for _,n in report); assert apply(out)[0]==out
    print("selftest: 5 evidence corrections; second pass unchanged")
else:
    p=Path("hh_preliminary_analysis.tex");s=p.read_text(encoding="utf-8");out,report=apply(s)
    for old,n in report:print("APPLIED" if n else "ABSENT_OR_ALREADY_REPAIRED",old)
    p.write_text(out,encoding="utf-8")
