## METHOD_NOTES add ER -- 2026-10-18 13:55 CDT (14:55 EDT) (CEAR v1.0.30)  [private]
### Benchmark (other session's five-stratum CSV), recomputed natively
NO2 1.556242856 = 0.433794589 + 1.122448266; PM2.5 0.857878819 = 0.232861179 + 0.625017640; A-D renormalised: NO2 0.2132 = 0.1065 + 0.1067.
The CSV is the authority (its typed handoff differs at 3e-7); gate X2 tolerance 1e-6.
### Accepted from the other session
Within share 72%, 73%, mostly in N; E2 = reweighting robustness only; D1 = prespecified convention; E3 = assumed scenarios (multiplicative,
tract-shared, independent across tracts and, by default, pollutants; s in {0.05, 0.10, 0.20}; no prediction bias); scope sentence (CUA).
### Figure dialectic, second pass (TL 13:46: titles wasted on arithmetic)
Rule adopted: a panel title annotates the syntactic proof the panel instantiates, by the tag that proof carries in its derivation panel;
numbers live in the panel and the caption. fig_lane_split titles: (a) NO2: Identity K, (b) PM2.5: Identity K, (c) within kernel. The panel
dr:redline now tags its lines Identity K and Within kernel (kappa_s := m_B,s - m_W,s) and precedes the figure; the patch selftest checks
that every title tag is defined there. Legend moved below the axes (hh_figures_v3 convention); the hh_figures_v3-style layout QA withheld
the first render (title (c) off the canvas) and passed the second; pdfplumber: serif only, no collisions, nothing off page.
### Story audit (TL run, 13:46) -- for the next turns
89 of 91 floats lack Object, Rule or Status; 8 carry 'say'; fig:ladder scores -2 (say, CR1). Only fig:westside and fig:dosecone come near.
This is the queue for the caption pass, worst first.
### Delivery
Three turns of Downloads copies failed (commits 1e7ae9d, 39ddcbc, 2c172bf carry MISSING). This turn the files go to GitHub directly.
