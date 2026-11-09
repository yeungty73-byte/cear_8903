
## DC -- Coincidence in the dispersion sense, the block-length contrast, triangulation, and the 8.4.5 rewrite  [chat v1.0.25, 2026-10-16]

### 1. What the cone test measured, and what TL means by coincidence
The cone test (tab:coincidetest) asks whether receptor PM2.5 follows counted traffic *in the same hour* when the wind points from the station. TL's coincidence is the dispersion relation: a parcel crosses the road, travels with the wind for a time that depends on distance and speed, and may turn with the circulation before it reaches the receptor. The right comparison pairs the receptor's hour t with the traffic of the hour its air crossed the road. hh_transport_coincidence.py v0.1 does that by a back-trajectory through the hourly wind field (5-minute steps, 3 h horizon, arrival within r0 = 300 m of the road or its station point), and keeps the cone result beside it -- the contrast rule: old method and new method side by side, and the new one kept only if it does not regress coherence or assumption compliance.
Tests fixed before the run: T1 arrival slope > 0; T2 arrived minus never-arrived > 0; T3 arrival minus the traffic three hours after the air passed > 0; T4 arrival minus fixed lag 0 (reported). DISPERSION = T1, T2, T3. Selftest: a synthetic delayed plume returns DISPERSION (55% of hours arrive, median travel 15 min); a shared clock with autocorrelated traffic returns TIMING-ONLY.
Expected for the real record, written now: at 1-6 km and 2-5 m/s, travel is 5-50 min, so most arrivals fall inside the receptor's own hour; the gain over the cone test is the never-arrived control (T2) and the turning wind, not a longer lag.

### 2. Block-length contrast (TL run, k = 1, 3, 5 days)
Verdicts are unchanged from k = 1 to k = 3. At k = 5 one cell moves: wv-510649 goes from NONE to TIMING-ONLY (D1 lower bound +0.002, knife-edge). The D2 nulls hold at every k. At og-510649 the D3 difference becomes -0.067 [-0.134, -0.000] at k = 5: traffic three hours later predicts the present hour *better* than traffic now, which a plume cannot do and a shared clock does. The k = 3 result is the one the TeX should carry (block length >= the 48-61 h dependence); patch next turn, after the transport run.

### 3. Triangulation, high resolution informing low (TL's principle; directives)
- Wind: the 1002 on-site anemometer (61103 and 61104, 2014--) is the high-resolution, near-receptor wind; KSAV is the airport wind. The earlier alignment of the two (the `aligned wind' of tab:model) is the template: back-trajectories should run on the aligned wind, KSAV filling gaps. TL: which column of hh_hourly_v2.csv carries the aligned wind? Pass it as --wdcol and --wscol.
- Heavy traffic: hourly heavy counts are allocated (daily class x hourly all-vehicle share). Stations with hourly classification (the C and W tiers of the Drakewell inventory) can calibrate the allocation at the others: fit the hourly heavy share as a function of hour, weekday and all-vehicle volume where it is observed, apply it where it is not, and carry the calibration error into the bootstrap.
- PM2.5: the T640 at 1002 already calibrates the PurpleAir units (8.4.1); the same pairing gives each sensor an hourly error model rather than a fixed correction.
- NO2: TEMPO (hourly, about 2 km) and any AQS NO2 analyser can be paired the same way, which is the route to the traffic tracer PM2.5 mass is not (Karner 2010).

### 4. Answers recorded from TL (2026-10-16)
Q1, Q2, Q5: align measurements to the transport of each pollutant and location; low-resolution proxies are triangulated by high-resolution ones, not discarded. Q3: the reader guide's `one number' is updated as the analytics change (done in v7.100bl). Q4: yes -- every method the literature supports that can be tried will be tried, as a contrast with the method it would replace.

### 5. 8.4.5 rewrite (v7.100bl), what the axiomatisation exposed
- The old paragraph said `the bearing and the date are identified on the instrument side', which contradicts its own goal bar and the dating paragraph (emission side). The sentence is removed; the dating panel's offset-invariance Oath and the two Staircases carry the conclusion.
- Two quantities the prose asserted are now computed: conversion over the 1.6 km travel, 1 - exp(-k t_d) <= 0.008 at k = 5% per hour and t_d = 9 min; deposition v_d t_d / h ~ 0.05 at v_d = 1 cm/s and h = 100 m. Together: a conserved primary tracer to within about 6%.
- Verify on the next pass: the `midday maximum of the exceedances' line cites met/so2_episode_class_v1.csv; if that file is by wind class and not by hour, the evidence column should name the hourly table instead.

### 6. Bounded parallel trends (v7.100bl, tab:honestdid)
Relative-magnitudes bound in the form of Rambachan and Roth (2023), with the placebo-date interactions standing for the pre-period departures (m = 0.54): breakdown M* = 0.24 under the one-year design, 0 under the two-year design. This is the paper's restriction written from memory of its published form; verify the definition against the paper once retrieved (wish list item 10) and replace the placebo stand-in by the event-study pre-period coefficients if hh_model_ym.py can emit them.
