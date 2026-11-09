
## HM35 — Joint posterior contrasts and the E6 identity

Status: new addendum; not yet appended to the repository master notes.
Basis: GitHub main observed at 6dc23b38926c7d21e4ca30e84343b1a26a869414.

Rubin, D. B. (1981). The Bayesian bootstrap. The Annals of Statistics, 9, 130–134. Bibliographic identity corroborated by the Schervish project text. The original five-page OCR was inspected; it is substantially corrupt. The repository's cleaned transcription is a reading aid, not independently verified primary text. Its p.2 multinomial-proportion variance also appears to omit a factor n in the denominator. Do not quote its mathematical transcription as authority.

Native run: attached hh_reading_graph.py and hh_reading_radius.py on an explicitly labelled five-page selection of that aid, tag hm35a: 39 nodes; 133 PMI edges; radius 1.977. The initial radius selection covered 6 of 7 target phrases and omitted correlation. Expanding --cover to 1.0 selected 4 of 7 paragraphs and covered all 7. This is not a whole-book or whole-corpus run. Outputs and the exact selection accompany the bundle.

Passages examined: p.2 probability weights attached to observed observations; p.3 the bivariate correlation example; pp.4–5 finite observed support and sensitivity to model assumptions. Short phrases from the labelled aid: “the vector of probabilities to attach to the data values”; “xi is bivariate”; “sensitivity of inference to model assumptions”. These are locator text, not newly verified quotations for the manuscript.

Implementation consequence: a joint observation receives one weight, not independently chosen weights for its coordinates. For the CEAR extension, the observation unit is a calendar block containing the paired receptor and Tybee hours. This extension assumes block exchangeability; Rubin's iid illustration does not verify it for atmospheric time series. The new diagnostic uses common hours, shared weights, and 1-, 2-, 4-week sensitivity; it leaves the old estimates intact.

Corpus tooling: both attached graph and radius scripts exclude .partN.txt even when supplied explicitly. The prior Corburn part1 commands therefore fail in these versions. Use the inventoried whole Corburn text for the full-text run; do not relabel a selected part as a whole book. Seeded lift prioritizes retrieval; it does not establish expert endorsement, truth, or causal importance.

Acquisition: no new paper requested. Already available texts suffice for this repair. Current raw data and current manuscript bytes, not another bibliography, are the execution prerequisites.
