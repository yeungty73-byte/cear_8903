## BQ. Validation status and restrictions after direct code/source inspection
CEAR v1.0.23; 2026-10-14. METHOD_NOTES append; not a literature-reading substitute.

### Bayesian computation: provisional, not signed off
Source inspected: GitHub hh_window_bayes.py, SHA dd5758c60c21b583c42203b0141c017f763088ee.
The rho-grid weights w in contrast() are normalized under H1. The reported BF is
then sum_rho w_H1(rho) * BF10(rho). That is not the integrated Bayes factor.
Required: BF10 = [sum_rho p(y|rho,H1)p(rho|H1) Delta_rho] /
                 [sum_rho p(y|rho,H0)p(rho|H0) Delta_rho].
For a shared rho prior, an equivalent expression is the H0-posterior-weighted
conditional BF, not the H1-posterior-weighted conditional BF.
A two-point numerical identity test this turn: p(y|rho,H0) proportional to (0.9,0.1),
conditional BF (1,9). Integrated BF=1.8; the current H1 weighting gives 5.0.
The helper's reference-posterior interval also uses H1 g-prior rho weights; it is
not independently refitted under a reference model. Its asserted equivalence to
the effective-n t approximation is not an identity.
Action: do not promote the present log10_bf10 values, or 'the rise predates tau',
as settled inference. Non-detection of a post/pre difference does not date a rise.
Raw descriptive contrasts are not invalidated by this integration defect.

### Time indexing and screening
hh_metric_screen.py drops missing observations before computing array-lag ACF.
Counts span discontinuous design windows; the lag is an observed-row lag, not
necessarily one business day. SO2 gaps likewise compress elapsed time. Calendar-
aligned, within-window diagnostics and paired support counts are still required.
The first |ACF|<0.1 is not an independence certificate or a block-length theorem.
Variance retained by aggregation describes information loss for a chosen statistic;
it does not universally authorize a week, forbid a month, or establish an exposure
estimand. A mean can remain a valid estimand for a skewed or partly below-MDL record,
provided measurement/censoring and uncertainty are modeled appropriately.

### FRS inference restricted
FRS lists registry-coded facilities, with coverage and coordinate limitations.
The counts 102 selected / 98 geocoded are not an emission inventory or a census of
operating freight sites. Off-wedge facility presence does not prove off-wedge dose;
a sector difference need not be a lower bound on total freight exposure. The patch
withdraws that inequality while retaining the descriptive registry counts.
Coordinates chosen by median across program records need QA before maps or any
community-level aggregate are finalized. Kait's community boundaries are pending.

### Graph / extraction status
The console shows the graph selftest passing. It does not prove vocabulary quality:
local stopword-filtered token concatenation can invent bigrams, and the twin/clique
rule drops legitimate nested families such as pool/allocation/pool allocation.
The met83h selection remains influenced by pedagogy terms. Do not relax more
assertions merely to accept a changed fixture; preserve seed phrases and test
same-graph PageRank, phrase boundaries and boilerplate independently.

### File and QA requests
SKILL.md was requested through Project Files and at GitHub root; no governing file
was returned (GitHub root path absent). Ask for the pinned SKILL.md, without inventing
its contents. The current compiled cear_8903_prelim.pdf and its matching prelim_log.txt
are needed for rendered-page/Table-38 QA; no compile or page-fit claim is made here.
Raw Drakewell files already have an established path; request only selected files
if native data reruns require attachment, not the whole folder again.
