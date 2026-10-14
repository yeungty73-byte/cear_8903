r"""patch_v7100p.py -- 2026-10-14 CEAR v1.0.22: hh_preliminary_analysis.tex v7.100o -> v7.100p. Reading notes AD (Zimmerman-Ver Hoef pp.25-26, 118)
and AE (Seinfeld-Pandis ch.19) into the body as one sentence each at three sites, folded onto the sentence they follow; the Figure 4 (fig:dlm)
caption brought from \takeaway to the \judgement contract (FIGURE_PROGRAMME_v4, first content item: the S11 reversal), paths moved to the
caption head where every other caption keeps them, no \frac. Content anchors only; refuses v7.100p.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert "% v7.100o" in t and "% v7.100p" not in t, f"input is not v7.100o ({len(t)} chars)"
A81 = "the refusal here, while the route share is unidentified, is the same rule applied at the same place in the model."
A83 = "which is the Kennedy--O'Hagan situation---a model-inadequacy term $\\delta(u_*,L)$ to be estimated, not averaged over \\cite{kennedyohagan2001}---and that estimation waits on the AERMET-grade inputs of \\tabref{tab:pending}."
A845 = "the record is a primary tracer of the stack"
for a in (A81, A83, A845): assert t.count(a) == 1, f"anchor not found once: {a[:50]!r} ({t.count(a)})"
S81 = ' In the twin the intervention is itself a change in how the trucks run---hydraulic covers for tarps after the 2001 analysis---tested as a year effect with the road-distance slope held \\cite[pp.~25--26, 118]{zimmerman2024}, which is the shape of the S4 question with the connector in place of the covers.'
S83 = " The twin's residual dependence after the distance term is anisotropic along the road axis \\cite[p.~118]{zimmerman2024}, and the kernel carries no sink: the dry-deposition velocity that would remove PM$_{2.5}$ at the receptor fence is smallest for $0.1$--$1\\,\\mu$m particles and under stable stratification \\cite[pp.~926--929]{seinfeld2016}, so the stability-class increment is a joint signature of trapping and of a switched-off sink."
S845 = ' The analyser reads its plume against a canopy sink---stomatal resistance $30$--$300$~s\\,m$^{-1}$ by day, closed at night \\cite[p.~937]{seinfeld2016}---so day/night contrasts at 1002 are not source contrasts alone.'
t = t.replace(A81, A81 + S81, 1).replace(A83, A83 + S83, 1)
i = t.find(A845); j = t.find(".", i) + 1; t = t[:j] + S845 + t[j:]
L = t.split("\n"); ic = [k for k, l in enumerate(L) if l.startswith('\\caption{Smoothed $\\delta_d$ by week after opening, three regional terms; shaded $\\pm1$~se for $\\xi=a_{\\mathsf{ty}}$.') and "\\label{fig:dlm}" in l]
assert len(ic) == 1, f"fig:dlm caption line not found once ({len(ic)})"
L[ic[0]] = '\\caption{Smoothed $\\delta_d$ by week after opening, three regional terms $\\xi\\in\\{0,a_{\\mathsf{ty}},a_{\\mathsf{loo}}\\}$; band $\\pm1$~se for $\\xi=a_{\\mathsf{ty}}$; the grey bar marks where a gate-count or connector-use series would replace calendar time by adoption share (\\repofile{hh_dlm_t_exact.py}; \\repofile{hh_dlm_t_exact_v1.csv}). \\judgement{$\\mathrm H_0$: $\\delta_d$ ramps over $\\ge2$ weeks, i.e.\\ $q^{1/2}>0$ in \\eqnref{eq:dlm}. Observed: under the Gaussian law og falls over four weeks and wv is flat once $\\xi\\neq0$; under $t_\\nu$, $\\nu\\in\\{3,4,6\\}$, both are flat (\\tabref{tab:tdlmexact}); the marginal likelihood is flat in $q$ at og and selects $\\nu=\\infty$ (\\tabref{tab:nusel}). $\\neg\\mathrm H_0$ on the selected law: the figure records the Gaussian reading on which \\stmtref{S11} rested, and \\modref{M4} is the ground on which it is withdrawn. Object: the time path of $\\delta_d$. Diagnostic: $q^{1/2}$, $\\hat\\nu$. Status: \\stmtref{S11} withdrawn; \\stmtref{S9} unchanged, the flat level lying within one se of the step.} \\tabback{sec:model}{7\\ Site Model, Regional Factor, Pooling}}\\label{fig:dlm}\\end{figure*}'
k = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100o"))
L.insert(k + 1, "% v7.100p (2026-10-14, chat v1.0.22): READING_NOTES AD (Zimmerman-Ver Hoef pp.25-26, 118) and AE (Seinfeld-Pandis ch.19) -- one period each at 8.1, 8.3, 8.4.5; Figure 4 caption to the \\judgement contract (S11 reversal stated as the figure's own judgement).")
s = "\n".join(L); assert s.count("{") == s.count("}") - (t.count("}") - t.count("{")), "brace balance changed"
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100o {h0} -> v7.100p {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; 3 periods, fig:dlm caption rewritten")
