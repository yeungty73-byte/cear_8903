# Analysis plan — trucking, routing and air quality in the HH/CFEJ neighbourhoods

Status: draft for review by Tim, CEAR Hub and Harambee House / CFEJ. Written **before** the confirmatory analysis
so that choices are not tuned to the result. Anything run before this plan (e.g. `hh_prepost_v2.csv`) is exploratory.

## 1. Question and estimand

**Question.** After the Brampton Road Connector opened to port trucks (15 July 2026), did truck-related air pollution
change in Hudson Hill, West Savannah, Woodville and Ogeecheeton — and did truck routing change?

**Primary estimand.** For each area *a*, the change in PM2.5 attributable to the port direction, net of meteorology and
regional background:

τ_a = E[ y_a(t) − ŷ_a,met(t) | port-sector hours, post ] − E[ same | port-sector hours, pre ]
      − ( same contrast for non-port-sector hours )

where ŷ_a,met is a meteorologically normalised prediction (§5.1). Secondary: TEMPO NO2 (truck-exhaust tracer, daytime,
cloud-free), and truck volumes / speeds on SR 307, SR 21, SR 17 (Jimmy DeLoach Pkwy), I-516, SR 25/US 17 (HPMS,
NPMRDS, TADA if obtained). No causal claim is made from a single before/after window without §5–§7.

## 2. Data and known gaps (as of 2 Oct 2026)

| Source | Resolution | Coverage | Known issue |
|---|---|---|---|
| PurpleAir Ogeecheeton-02 / Hudson Hill #4 / Woodville #1 | hourly PM2.5 | Jun 2025 → | Hudson Hill offline Sep 2025–Jun 2026; Woodville from Aug 2025 |
| PurpleAir Tybee (background) | hourly | Jun 2025 → | sensor RH missing before Jan 2026 (filled from KSAV, flagged) |
| AQS L&A (1002) | daily PM2.5 (T640, 736→636), SO2 | 2011 → | reference monitor; ~0.85 km from Hudson Hill #4 |
| KSAV ASOS | hourly met | 2008 → | single airport site ~7 km W; no turbulence/flux data |
| TEMPO NO2 L3 V04 | hourly, ~2 km | 2023 → | daytime only, cloud/SZA screened; ~1.4× TROPOMI |
| TROPOMI NO2 | daily ~13:30 | 2019 → | processor 02.08.00 → 02.09.01 step to test |
| HPMS | annual by segment | 2011–2024 | no 2026 yet; truck AADT partial-extent (NHS) |
| 511GA | 5-min events + signs | 1 Oct 2026 → | post-opening only |
| **Missing** | | | West Savannah sensor; mixing height; truck counts after opening (NPMRDS/TADA pending); CEAR collocation coefficients |

## 3. Diagnostics already run (real data, `hh_hourly.csv`)

- **Autocorrelation.** Deseasonalised hourly PM2.5 anomalies: lag-1 ACF 0.69–0.89; PACF ≈ 0.89 then ≈ 0 (Ogeecheeton)
  → approximately AR(1) at hourly scale with a slow tail (ACF 0.27–0.38 at 24 h, ≈0.1 at 72 h, ≈0 by 168 h).
  Effective sample size for a mean ≈ n(1−ρ)/(1+ρ) ≈ 700 of 11,534 hours at Ogeecheeton.
  ⇒ The earlier day-block bootstrap understated uncertainty. Use blocks ≥ 3 days (data-driven, §6), HAC, or AR errors.
- **Spatial dependence.** Cross-site anomaly correlation 0.54–0.88 (Ogeecheeton–Woodville 0.88). Sites share a regional
  signal and are not independent replicates; the local signal is the residual after background (§5.3).
- **Collinearity.** Meteorological covariates (wind speed, RH, T, wind-direction sin/cos): VIF 1.03–1.37 — not a problem
  for the main covariates; interactions and lagged terms will be checked again.
- **Outliers / leverage.** ~1% of hours have |robust z| > 5; maxima 111.7 (Ogeecheeton) and 149.4 µg/m³ (Tybee).
  These are events (fireworks, smoke, dust, sensor faults) to be **classified, not deleted** (§7).
- **Measurement.** EPA-corrected PurpleAir reads ~2 µg/m³ below L&A (ratio 0.63–0.76, r 0.84–0.90).

## 4. Measurement model (environmental science standard)

1. EPA hourly A/B QC and US-wide correction (Barkjohn et al. 2021, 2022) as the primary series.
2. Local correction against L&A as sensitivity; **request CEAR's collocation data** (an earlier chat found PurpleAir units
   collocated at L&A for bias correction) — collocation, not nearby-site regression, is the defensible calibration.
3. Drift: monthly (PA − L&A) tracked; PurpleAir bias drifts with age and degrades faster in hot-humid climates
   (deSouza et al. 2023: ≈ −0.12 µg/m³ per year, flagged fraction rising ≈0.9%/yr).
4. Humidity: sensor RH gaps filled from KSAV via a fitted map, flagged; results re-run excluding imputed hours.

## 5. Models (meteorology + dispersion physics + statistics)

### 5.1 Meteorological normalisation (primary)
Random-forest (or GBM) model of hourly PM2.5 on meteorology and time (wind speed/direction, T, RH, stability class,
hour, day-of-week, day-of-year, trend), fitted on pre-period data; normalised series by resampling meteorology
(Grange & Carslaw 2019, used to detect transport interventions incl. marine fuel rules at a port city). The
intervention signal is the post-period departure of the normalised series. Apply per site and to site − background.

### 5.2 Directional / source analysis
Bivariate polar plots, CPF and conditional bivariate probability function (wind direction × speed) per site and window;
**differential CBPF** (post − pre) to locate directions whose high-concentration probability changed. Source
directions: Garden City Terminal, Brampton Rd/Gate 3, SR 307, I-516, SR 21 (coordinates to be verified on a map).

### 5.3 Physics-informed covariates (Venkatram & Schulte 2018, ch. 3–4, 6)
Hourly-averaged near-road dispersion depends on wind speed, wind direction relative to the road, stability (Monin–Obukhov
length L, friction velocity u*), and mixing height z_i; line-source concentration falls ~1/x in neutral conditions and
faster when stable. Implemented now: Pasquill–Gifford class (Turner method) from KSAV. To add: u* and L from ASOS via
AERMET-style bulk formulas; z_i from TEMPO `pbl_height` or reanalysis; an "upwind-line-source exposure" term =
Σ_roads (truck volume × geometric weight(wind, distance)) so that the model's road term has physical units.

### 5.4 Inferential model
Hierarchical time-series regression on site-hour (or site-day) with:
- site random effects, regional background as a covariate or common latent factor;
- the §5.1/§5.3 terms; treatment = post × port-sector, with hour-of-day strata;
- AR(1) (or ARMA) errors at hourly scale plus day-level random effects for the slow tail;
- Bayesian estimation (weakly informative priors); robustness via Student-t or Dirichlet-process mixture residuals
  (no fixed likelihood shape); posterior predictive checks of ACF, extremes and cross-site correlation.
Frequentist cross-check: GLS/ARIMAX with Newey–West HAC SEs; penalised (ridge/lasso) variants for the high-dimensional
directional terms with selection stability reported.

### 5.5 Spatial
With 3–4 sites, spatial covariance cannot be estimated well; report site-specific effects with partial pooling. If CEAR
sensor locations add sites, use geostatistical (spatial linear model) covariance (Zimmerman & Ver Hoef 2024).

## 6. Inference under dependence
- Moving / stationary block bootstrap with block length chosen from the ACF (time to ACF < 0.1, or Politis–White),
  blocks of whole days ≥ 3 days; report sensitivity to block length (1, 3, 7, 14 days).
- Effective-sample-size reporting next to every interval.
- Placebo dates (pseudo-openings in 2025 and early 2026) and placebo sectors (wind from directions with no truck
  source) — the effect should be ~0 there.
- Multiple sites/series: report all; pre-specify the primary (PM2.5, Ogeecheeton + Woodville + Hudson Hill pooled).

## 7. Threats to validity and sensitivity analyses
- Meteorological regime shift between windows (port-sector share fell 36% → 16% at Woodville) — handled by §5.1/§5.4,
  shown explicitly.
- Concurrent changes: port volumes (GPA monthly), construction detours, fuel/engine fleet turnover, regional smoke/dust.
- Sensor coverage changes (Hudson Hill gap, Woodville start) — balanced-panel re-run.
- Events: re-run excluding classified events; never silent deletion.
- Single airport wind for 4 neighbourhoods; KSAV 10 m wind vs street-canyon flow.
- TEMPO daytime-only, cloud-screened sampling (clear-sky bias).

## 8. Cross-disciplinary review checklist (before anything leaves the team)
- **Meteorology:** stability/mixing inputs justified; sea-breeze regime (coastal) considered; wind representativeness.
- **Environmental science / measurement:** EPA QC and correction; collocation calibration; drift; completeness rules.
- **Transportation / planning:** truck volumes by corridor, routing evidence (NPMRDS/TADA/511GA), connector geometry;
  HPMS caveats (placeholder AADT, NHS-only truck coverage).
- **Statistics:** pre-specified estimand; dependence-aware inference; placebo and sensitivity analyses; code public.
- **Community (HH/CFEJ):** study questions and neighbourhood boundaries confirmed by HH; findings reviewed with HH
  before release; sensor data ownership respected; plain-language summary.

## 9. Reproducibility
All code in this repo; raw data reproducible from scripts (keys via environment variables); every figure/table generated
by a script; versions of satellite products and correction equations recorded with outputs.

## References (working)
Barkjohn KK et al. 2021 AMT 14:4617 (US-wide PurpleAir correction); Barkjohn KK et al. 2022 Sensors 22:9669 (QC, smoke);
deSouza P et al. 2023 (PurpleAir degradation); Grange SK & Carslaw DC 2019 Sci Total Environ 653:578 (met normalisation);
Carslaw DC & Ropkins K 2012 (openair; polar plots, CPF); Uria-Tellaetxe I & Carslaw DC 2014 (CBPF);
Venkatram A & Schulte N 2018 Urban Transportation and Air Pollution; Zimmerman DL & Ver Hoef JM 2024 Spatial Linear Models.
