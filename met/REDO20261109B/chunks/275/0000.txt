
## READING_NOTES add DW -- 2026-10-17 18:44 CDT (19:44 EDT) (CEAR v1.0.29)  [private]

### Gneiting (2002), full text layer, graph cov86b (TL run)
12 pages, 50 nodes, 545 PMI edges, 33 grep-eligible. Top lift: full symmetry 6.33 (pp. 3, 4, 10), separable model 3.73,
fully symmetric 1.49, wind 1.33, symmetric 1.23, temporal lags 1.12, spatial correlations 1.11.
Strongest edges: symmetric--fully symmetric 2.74; spatial correlations--temporal lags 2.60; full symmetry--fully symmetric 2.54;
separable model--spatial correlations 2.48; interaction--interaction parameter 2.45.
--question "space-time interaction;full symmetry;separable model;fully symmetric;wind;symmetric".
Grep next (pages 10-11, the discussion): findstr /n /c:"fully symmetric" /c:"Lagrangian" /c:"prevailing" on the text layer, to quote the
non-symmetric (advected) extension in Gneiting's own words before the hourly model is written.

### What the full-text run changes
- The excerpt run (DU) and the full run agree on the hub: full symmetry is the assumption the paper itself flags. The daily gate G6 passed
  (0.066), so the daily L1 model may keep the symmetric family; an hourly model may not (gaps 0.07-0.17) and needs the Lagrangian form.
- 'wind' enters the seed neighbourhood (lift 1.33): in Gneiting's application the transform and the seasonal removal precede the
  covariance fit (Q-DU5). In v0.2 the Yeo-Johnson power came out 0.988, so for NO2 the transform step is near-identity and the tail must
  be modelled in the likelihood instead (hh_l1_joint_v3, t nugget).
