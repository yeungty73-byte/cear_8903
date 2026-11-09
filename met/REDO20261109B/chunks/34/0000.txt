
## DB -- Thesis dialectic, round 1: foundations, the alliance goal, the daily-unit constraint, assumptions and remedies  [chat v1.0.25]

### 1. The chain from evidence to the alliance, as it stands on 2026-10-16
Goal G (eq:jointgain, Definition 2): measures that cut truck time on the corridors leave residents with less exposure and carriers with less cost.
| link | claim | status | rests on |
|---|---|---|---|
| F1 | a port-sector PM2.5 decrement at og and wv | established in sign and size; not dated to tau (placebo grid, two-year design halves it) | tab:model, tab:pool, tab:femrecon, fig:placebogrid |
| F2 | where the burden comes from | established descriptively: PM2.5 WSW-W and regional (S7); NO2 corridor-scale NNW (S10); SO2 the IP mill (identified, dated) | fig:rose, fig:field, tab:attrib |
| F3 | counted truck traffic reaches the receptors as a plume | REFUTED at the counted stations (og timing only, wv and hh none) | tab:coincide, tab:coincidetest |
| F4 | the connector moved heavy volume on the network | not in 12 weeks; spread about 4 per cent | 8.2 network dlw |
| F5 | carriers gain time and reliability | partly: crossing blockage bounded (<= 1.74 min); connector-side time not yet counted | S0 carrier panel |
Reading of the table: G needs F5 and a resident-side exposure link; the resident-side link the sensors could test (F3) failed, so the alliance case cannot at present claim that moving trucks moves PM2.5 at these four receptors. What survives: the carrier-side gain (F5), the geometry of the burden (F2), and a decrement whose cause is open (F1, S4).

### 2. Is the rest still justifiable under non-separability and the daily unit?
The constraint (tab:sep, tab:acf): space-time covariance is not separable (ratio 1.05-1.61) and hourly dependence lasts 48-61 h, so every interval must treat the day (or a multi-day block) as the resampling or clustering unit, and no claim may be made at the year scale from within-year contrasts.
- eq:site with CR1 by day and DK3: justified. The estimand is a mean contrast; consistency needs the mean model, not separability; DK3's three-day Bartlett lag spans the dependence.
- daily DLM, weekly network shift, monthly port trend: justified (unit at or above the day).
- pooling across sites (eq:11): NOT yet justified. It treats the three site estimates as independent; they share days 2-4 km apart. For equal weights the pooled se is understated by sqrt(1 + 2 rho): 1.22, 1.41, 1.58 at rho = 0.25, 0.5, 0.75. Remedy: joint day-block bootstrap of the three estimates, GLS pooling with the estimated covariance.
- hourly tests with one-day blocks (neutral slice, class increments, coincidence): PARTIAL. One-day blocks are shorter than the dependence, so intervals are too narrow. The nulls (D2, D3) cannot be manufactured by narrow intervals and stand; the exclusions (og Delta 0.16-1.09; wv beta 0.20-0.81) must be rechecked with 3- and 5-day blocks.
- `posterior' for bootstrap intervals: wording only; a block bootstrap is not a posterior without a likelihood (Rubin 1981 covers the exchangeable case).

### 3. Questions for TL (the dialectic needs your answers before the next TeX pass)
Q1. Where should the resident-side gain be measured: at the four receptors (1-6 km from the counted roads, beyond the 115-570 m near-road zone of Karner 2010), or at residences within 500 m of the truck routes, where the sensors cannot see? The second needs an exposure-weighted heavy-VMT accounting, modelled rather than tested.
Q2. Which pollutant carries the traffic argument for the coalition? PM2.5 mass has little near-road gradient (Karner 2010); NO2 and black carbon do. Do we pivot the traffic question to NO2 (TEMPO corridor result S10; any AQS NO2 near the corridor?) and keep PM2.5 for the regional and SO2 attribution?
Q3. tab:pool is the headline number of the reader guide (`one number'). Do we demote it to per-site estimates until the cross-site covariance remedy runs, or keep it with a stated understatement factor?
Q4. Parallel trends (A2, C5) are untestable in our design. Do we adopt the sensitivity bounds of Rambachan and Roth (2023) -- the post-period violation allowed up to M times the largest pre-period one -- as the formal remedy?
Q5. WSW-W is where the PM2.5 burden comes from at every site. What lies WSW-W of og, wv and hh within 1-2 km (rail yard, staging lots, industrial sources)? That direction, not the counted roads, is where a local source would have to be.

### 4. Analytics directives (in order)
A1. hh_traffic_coincidence v0.2 with --block-days 1, 3, 5 (patch_coincidence_v02.py); report the verdict table for each.
A2. Same block switch for hh_bridge_neutral_sector.py; recheck og Delta and wv beta.
A3. hh_pool_joint.py: joint day-block bootstrap of (delta_og, delta_wv, delta_hh) under eq:site; estimate rho; GLS-pool; compare with tab:pool.
A4. Line-source cone test at wv (DA) with OSM vertices of I-516 and Louisville Road within 3 km.
A5. Near-road population within 100, 300, 500 m of the counted truck routes (ACS block groups in open_data/census) as the denominator for Q1.

### 5. Edit directives (next patches, after A1-A3)
E1. Counted-road derivation lines 10-13 and its Finding: `bounds on e X, a timing covariate', not a road contribution.
E2. tab:adm: a new statement for the refuted foundation (`counted heavy traffic does not coincide with receptor PM2.5 in a plume's geometry'), status refuted, evidence tab:coincidetest.
E3. Wording audit: `posterior' only where a likelihood is written; `bootstrap 95%' elsewhere.
E4. met/assumption_register_v2.csv replaces v1 in the TeX's distributional contract (7.5).
E5. After A3: tab:pool and the reader-guide `one number' line.

### 6. Wish list (APA; Gemini and TL to fetch -- verify bibliographic details on retrieval)
1. Rubin, D. B. (1981). The Bayesian bootstrap. The Annals of Statistics, 9(1), 130-134.
2. Gneiting, T. (2002). Nonseparable, stationary covariance functions for space-time data. Journal of the American Statistical Association, 97(458), 590-600.
3. Mitchell, M. W., Genton, M. G., & Gumpertz, M. L. (2005). Testing for separability of space-time covariances. Environmetrics, 16(8), 819-831.
4. Genton, M. G. (2007). Separable approximations of space-time covariance matrices. Environmetrics, 18(7), 681-695.
5. Cressie, N., & Wikle, C. K. (2011). Statistics for spatio-temporal data. Wiley.
6. Banerjee, S., Carlin, B. P., & Gelfand, A. E. (2014). Hierarchical modeling and analysis for spatial data (2nd ed.). CRC Press.
7. Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., & Rubin, D. B. (2013). Bayesian data analysis (3rd ed.). CRC Press.
8. Shumway, R. H., & Stoffer, D. S. (2017). Time series analysis and its applications (4th ed.). Springer.
9. Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2011). Robust inference with multiway clustering. Journal of Business & Economic Statistics, 29(2), 238-249.
10. Rambachan, A., & Roth, J. (2023). A more credible approach to parallel trends. The Review of Economic Studies, 90(5), 2555-2591.
11. Hall, P., Horowitz, J. L., & Jing, B.-Y. (1995). On blocking rules for the bootstrap with dependent data. Biometrika, 82(3), 561-574.
12. Lahiri, S. N., Furukawa, K., & Lee, Y.-D. (2007). A nonparametric plug-in rule for selecting optimal block lengths for block bootstrap methods. Statistical Methodology, 4(3), 292-321.
13. Carslaw, D. C., & Ropkins, K. (2012). openair -- An R package for air quality data analysis. Environmental Modelling & Software, 27-28, 52-61.
14. Carslaw, D. C., Beevers, S. D., Ropkins, K., & Bell, M. C. (2006). Detecting and quantifying aircraft and other on-airport contributions to ambient nitrogen oxides in the vicinity of a large international airport. Atmospheric Environment, 40(28), 5424-5434.
15. Uria-Tellaetxe, I., & Carslaw, D. C. (2014). Conditional bivariate probability function for source identification. Environmental Modelling & Software, 59, 1-9.
16. Train, K. E. (2009). Discrete choice methods with simulation (2nd ed.). Cambridge University Press.
Priority for the open items: 10 (A2/C5), 9 and 6 (A3 pooling), 11-12 (block length), 14-15 (directional source tests, the published form of tab:coincidetest).
