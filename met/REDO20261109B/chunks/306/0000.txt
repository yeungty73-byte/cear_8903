## READING_NOTES add FB -- 2026-10-19 17:20 CDT (18:20 EDT) (CEAR v1.0.31)  [private]
### Lyddon, Walker and Holmes (2018): full-text run lyd86b (TL, 14 pages, commit 1c6a477) checked against lyd86a (pp. 1-8, native)
Lift ordering holds on the full text: effective sample size 5.35 (4.61 on 8 pp.), centering model 2.93 (3.04), pseudo-sample 2.55 (3.84),
posterior bootstrap 2.53 (4.41), misspecif 1.79 (2.08). The two seeds whose lift fell most, pseudo-sample and posterior bootstrap, are the
ones the supplement (pp. 9-14) uses constantly, so their global PageRank rose and the lift ratio fell; the ordering, not the magnitude,
is what the FA quotations rest on, and it is unchanged. One node is new: 'dirichlet' on pp. 3, 5, 7, 10, 11, 12 -- the supplement's
stick-breaking and Dirichlet-weight derivations -- which is where rule C2 (weights on week blocks with pseudo-days as their own blocks)
should be checked against their Section 2 before L1 v0.3 runs; queued as the radial expansion for the next reading turn. Zero nodes are
grep-eligible at maxdf 0.25 because a 14-page paper has no phrase under a quarter of its pages; for papers (as against books) the grep
gate is read at --maxdf 0.6, a rule to add to hh_reading_graph v0.5.5 rather than to the notes.
