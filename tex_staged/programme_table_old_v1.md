# Table 1 (tab:programme) as withdrawn by v7.100co

```tex
\begin{table*}[tp]\centering\small
\caption{Programme of inference: five links, each a Bayesian estimand. Rule for every test in this report: flat prior on the contrast, normal approximation to its block-bootstrap or CR1 sampling distribution; $\Pr(H_1\mid y)\ge0.95$ accepts $H_1$, $\le0.05$ rejects it, otherwise unresolved; $B_{10}=\frac{\Pr(H_1\mid y)}{\Pr(H_0\mid y)}$ at prior odds 1, graded on the Kass--Raftery scale; joint hypotheses take the Fr\'echet lower bound. \tabback{sec:purpose}{0\ Purpose}}\label{tab:programme}
\begin{tabular}{@{}p{0.16\textwidth}p{0.26\textwidth}p{0.21\textwidth}p{0.27\textwidth}@{}}
\hline
Link & Bayesian estimand & Evidence & Standing \\ \hline
L1 Routes $\leftrightarrow$ receptor air (wind sector, storm and fog removal, line-source dilution, non-separable space--time covariance) & $\Pr(T_1>0\wedge T_2>0\mid y)$ per cell; $\Pr(\tilde C_s>0\mid y)$ per tracer; dynamic model averaging over traffic regressors & Fig.~\ref{fig:dosecone}, Fig.~\ref{fig:weekend}, \tabref{tab:covfit}, \tabref{tab:coincidetest} & PM$_{2.5}$: no plume detectable at 0.6--3.4~km. NO$_2$: weekly freight cycle, $\Pr>0.9999$ at all three receptors. \\
L2 Traffic invariance at the connectors & $B_{10}$ of the multiregression dynamic model with against without a level shift at $\tau$ & Fig.~\ref{fig:mdmbf}, Fig.~\ref{fig:networkprofile}, \tabref{tab:openings} & On record; to be restated as $B_{10}$ with this rule. \\
L3 Route and appointment choice explaining L2 & Hierarchical multinomial logit of route choice on carrier gain $(\Delta t,\Delta\sigma)$, random effect by carrier & carrier-gain derivation panel; \tabref{tab:pending} & Formulated, not estimated: needs route-level truck speeds and gate times. \\
L4 HOLC grade $\to$ exposure $\to$ health in the four communities & BYM2 areal model with spatial+ deconfounding; posterior of the grade contrast & \tabref{tab:health}; perimeters by street & Descriptive only; awaiting street-level perimeters. \\
L5 Municipal measures with joint gain for carriers, drivers, residents & Measure $m$ admissible $:\Longleftrightarrow \Pr(\Delta U_g(m)>0\ \forall g\mid y)\ge0.95$ (Bayesian decision rule) & \tabref{tab:measures}, \tabref{tab:remedy} & No measure admissible while \stmtref{S4} is open; L1's NO$_2$ result points to timing measures (gate hours, appointments). \\ \hline
\end{tabular}
\end{table*}
```
