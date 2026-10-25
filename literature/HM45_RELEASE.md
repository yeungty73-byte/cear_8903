# HM45 release record

Native unit and synthetic end-to-end tests passed: 222 result rows including six SO2 rows, stratum standardization, paired site-reference subtraction, dry-baseline uncertainty, no-common-support handling, strict flags, idempotent master-note appends, CRLF preservation, source backup and a self-contained manuscript amendment. These are synthetic results, not Savannah estimates.

The complete hm45_weather.py runner is supplied in the accompanying HM45 weather-repair bundle. This commit does NOT contain that runner; copy the supplied runner into the repository root before executing hm45_run.cmd, and include it in the later results commit. The source, graph products, fixture logs and SHA256 manifest are delivered with the bundle.

Estimator: joint exponential weights over 7-, 14- and 28-day calendar blocks. Both condition and dry means are re-estimated, using fixed empirical condition-stratum proportions on common support. Site and Tybee use shared weights. PM output distinguishes absolute site changes, absolute Tybee changes and paired differences under EPA and local correction. Observed-RH sensitivity requires matching sensor-derived PM provenance. SO2 uses a single POC, blank qualifiers and the standardized risk difference for exceeding 2 ppb; it is not the previous pooled log-odds estimand. No parametric likelihood or physical-source verdict is introduced. Block exchangeability, empirical support, missingness and fixed correction coefficients remain assumptions.

Reading: original attached hh_reading_graph.py and hh_reading_radius.py executed on two selected paragraphs, pp.2-3, from the Barkjohn2021 repository excerpt (blob 835c647e9e47fac7cc6848bb7807ad98d1c2d3d8): 20 nodes, 16 edges, radius 2.587, two paragraphs covering four radius phrases. Not full-paper reading. Rubin1981 cleaned reading aid (blob bc97041204354c3bd853fa0410cd6600d70b2197) was inspected but not treated as a verified original transcription.

The workflow runs tests, processes actual inputs, applies the self-contained manuscript amendment, appends both master notes, runs hygiene before each of two pdflatex passes, and extracts warnings. Each failed stage stops the workflow. It does not publish or mirror automatically.

Savannah execution, manuscript compilation, warning review,visual QA, results publication and Dropbox mirroring remain pending. The source head checked before preparation was 601c4949d87443c87ac24e96f5481f6d18cc9f3c. No claim of completion is made for these pending tasks.
