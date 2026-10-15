## AT. The Autumn-2025 panel leaves the page; the Section 8 wall-of-text audit as a tool (CEAR v1.0.23, 2026-10-14, Fable; main 4f6eb0a)
TL: "Autumn 2025, and a logistics hypothesis tested" is still out of page, severely; and in Section 8 every sentence inside the panels is to
be replaced by formal relations -- math and sentential logic in the SIGNPOST idiom -- with only the subject-domain key phrases kept in words.

### AT.1 Why no Overfull line found it
prelim_log.txt has no Overfull hbox. The derivation environment and each dl/dlw line are unbreakable boxes; when a panel's total set height
exceeds the column page, LaTeX floats the box off the bottom without an hbox warning (an Overfull vbox is reported only for fixed-height
boxes, and the derivation is not one). The cure is therefore not a width change but either (i) the panel split into two derivation
environments at a line boundary, or (ii) its lines shortened to relations, which (AT.2) the rule already demands. Both at once is the
intended outcome for the Autumn-2025 panel.

### AT.2 hh_tex_prose_audit.py v0.1
Two measures over Section 8 (bounded by its \section line and the next). (A) For every dl/dlw line and every prose paragraph: words outside
math, references and the domain lexicon ("prose_words"); characters inside $...$ plus the logical connectives ("math_chars"); the English
verbs, adverbs and adjectives the rule replaces (is/are/stays/moves/falls/shows/finds/leaves/remains..., therefore/so/because/while,
every/only/also/still/now, -ly adverbs); and the ratio prose_words/(1+math_chars). A dl/dlw line with prose_words >= 40 or ratio >= 2 is
flagged "formalise"; one above 1,400 set characters is flagged "long-box". (B) For every derivation: the estimated set length of its lines
in column-pages (4,900 characters per footnotesize column page), flagged "overflow risk" above 0.85. Outputs met/tex_prose_audit_v1.csv
(ranked) and met/tex_derivation_length_v1.csv. Selftest: a relation line passes (prose 0, math 67); a Reading paragraph is flagged (prose
132, verbs 52); four 1,800-character lines give 1.47 pages and the overflow flag.

### AT.3 The formalisation rule, as the rewrite will apply it
Kept in words: domain key phrases (port sector, heavy count, stability class, exceedance, kernel, receptor, window names, street and station
names, instrument names). Replaced: every finite verb and copula by a relation symbol (=, <, >, in, subset, ->, =>, <=>, |-), every causal or
concessive conjunction by a connective (wedge, vee, neg, therefore, because-as-premise-line), every quantifier word by its symbol (forall,
exists, n of N), every hedge by the posterior quantity that licenses it (Pr(.), BF, interval). Each dl line is one relation; each dlw line
is one relation with its sources in the second argument; the Reading paragraph that closes a panel is the one place prose remains, and
it is the periodic-sentence form TL has written out (v1.0.20), one subject, one verb, qualifications before the period.

### AT.4 The Bayesian window contrasts (hh_window_bayes.py, run on the 19 stations)
Legacy streets, posterior mean [95 percent credible], Pr(delta<0), log10 BF10: Brampton vs ctrl25 +40.4 [21.0, 59.6], 0.00, 3.45; vs pre26
+4.4 [-17.8, 26.3], 0.35, -0.99; vs summer24 -10.9 [-50.5, 28.9], 0.72, -0.94. Louisville vs ctrl25 -41.9 [-74.7, -9.7], 0.99, 0.57; vs pre26
+33.8 [1.5, 65.3], 0.02, 0.03; vs summer24 +65.8 [32.4, 98.8], 0.00, 3.20. Approach roads: Grange vs ctrl25 +375 [218, 529], BF 4.71, vs
summer24 +456 [284, 627], BF 5.69, vs pre26 +115 [-78, 305], BF -0.69; I-516 vs summer24 +563 [302, 824], BF 4.04, vs ctrl25 +242 [31, 449],
BF 0.34; Parkway: all three cross zero, BF -0.5 to -0.8. rho posterior means 0.09--0.35 on the legacy and approach heavy series (0.57 on
Brampton against summer24). Reading, in the form the TeX will take: for Brampton, BF10 > 1 against ctrl25 only, with ctrl25 the low-dose
summer on that street (tab:heavydose), so the step is a property of the baseline; for Louisville the three baselines return two signs and
one BF above 1 (summer24, positive) -- the counts rise against the earlier year and fall against the later one, and neither BF against the
2026 pre-window reaches 1; for Grange and I-516 BF10 of 4--6 against both prior years and under 1 against pre26 -- the approach roads were
already up before 15 July. That last clause is the one new statement: the approach-road rise predates the opening by the pre26 window's
own evidence, which the tab:tadawin takeaway ("rose at the opening") does not yet carry.

### AT.5 Open
(1) paste the Autumn-2025 derivation (its \begin{derivation} to \end{derivation} lines with numbers) and the audit's two printed tables; the
rewrite of that panel into relations, split in two, is the next patch; (2) met/hh_count_covdiagnostics_v2.csv whole; (3) tab:tadawin re-cite
from hh_window_bayes_v1 with the "predates the opening" clause.
