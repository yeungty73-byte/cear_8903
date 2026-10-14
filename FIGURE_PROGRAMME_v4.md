# FIGURE_PROGRAMME_v4.md -- Figures 2-5 brought to the caption contract and the hh_style rc (CEAR v1.0.22, 2026-10-14)
Rule unchanged (v3 addendum): a figure carries its own analysis and judgement; caption = description, \judgement{H_0 ... statistic ... conclusion},
Object--Diagnostic--Status, return link; the body reasons from the judgement. Figures 2-5 come from hh_figures.py v3.8 (fig_rose, fig_field,
fig_dlm, fig_ladder), which predates hh_style.apply(): same palette, own rc, no pdf audit, and three prose walls (the rose note, the field
sub-titles, the ladder legend). patch_figures_v39.py does the stylometry; the content below is what each figure's judgement must now say,
read off the tables already in the TeX, so the figures stop foreshadowing results the text has since revised.

| fig | file | content now | content required (v4) | judgement line to write |
|---|---|---|---|---|
| 2 | fig_rose | roses by sector; note wall "Measured now." | roses unchanged; note becomes symbols: bars $\bar a_s(\theta)$, ring $1\,\mu$g m$^{-3}$, wedge $\mathrm{Port}_s=\{\theta:|\theta-\beta_{sP}|\le30^\circ\}$; speed panel adds the calm cut $u<1.5$ m s$^{-1}$ (Schulte--Venkatram p.87) | $\mathrm H_0$: $\max_\theta \bar a_s(\theta)\in\mathrm{Port}_s$. Observed $\arg\max_\theta=240$--$270^\circ$ at all four sites (tab:rose); $\neg\mathrm H_0$ everywhere; port increment $>0$ only for $u\le3$ (tab:speed). Status: supported, S7 and S13. |
| 3 | fig_field | TEMPO field, decay fit, near/far | unchanged data; sub-titles reduced to $\hat L$, $\mathrm{NF}$; placebo ring drawn at the eight points of Obs.4(iv) | $\mathrm H_0$: $\mathrm{NF}(P)>0$ and $\hat L\le25$ km. Observed $\hat L$ at the 200 km bound in every window, $\mathrm{NF}(P)=0.70-0.69$, placebos within 0.2 of 0; $\neg\mathrm H_0$. Status: supported, S10 (corridor, not point). |
| 4 | fig_dlm | smoothed $\delta_d$ by week ("how the change unfolded") | the ramp is withdrawn (S11, M4): panel must show the Gaussian flat path as the selected law with the $t_\nu$ paths as the robustness band, not the reverse; week axis keeps $\tau$ | $\mathrm H_0$: $\delta_d$ ramps over $\ge2$ weeks ($q^{1/2}>0$). Observed $q^{1/2}=0.003$ in all 18 og/wv cells, Gaussian law selected at og under both priors (tab:nusel); $\neg\mathrm H_0$. Status: S11 withdrawn; S9 unchanged (flat level within 1 se of the step). |
| 5 | fig_ladder | forest plot + statement ladder | statement rungs re-coloured to the 2026-10-01 statuses of tab:adm: S1,S2,S5,S7-S10,S13 supported; S12 suggested; S3,S4,S6 open; S11 withdrawn; og row restated on the two-year join ($-0.66\pm0.27$ ty, $-0.56$ loo; none covers zero) | $\mathrm H_0$: every advocated rung is supported under both error models. Observed: 8 rungs supported under CR1 and DK3, S4's interim support withdrawn (placebo grid), S11 withdrawn; $\mathrm H_0$ holds on the advocacy set as redefined. Status: the ladder is the figure form of tab:adm and identifies nothing new. |

Stylometry (all four): hh_style.apply() replaces the private rc; hh_style.audit() after save; every panel title is the symbol it plots; no sentence in a
figure that the caption's judgement will say; `/' only as arithmetic, \frac for formulation in the captions; the lightness rule (one hue in steps =
one thing at weights; grey = comparator) and the role rule (rust estimand/approach, navy structure/legacy, sage meteorology, orchid satellite, grey
pending) hold across all figures so the legend of Fig. 1 reads Fig. 18.
Order of work: patch_figures_v39 (stylometry, this turn) -> fig 4 content (the S11 reversal is the one that currently misleads) -> fig 5 statuses -> fig 2 note and calm cut -> fig 3 sub-titles. Each lands as its own anchored patch with the caption rewritten in the same commit.
