
## READING_NOTES add DP -- 2026-10-17 (CEAR v1.0.28)

**Karner, Eisinger & Niemeier 2010, sentences pulled on the trap86b seeds 'reach background' and 'decay background' (99 sentences; text_lit/excerpts/karner2010_background.md).**
- p.1: "almost all pollutants decay to background by 115-570 m from the edge of road" (edge normalisation); 160-570 m under background normalisation.
- p.1: three groups: rapid (>= 50 % drop by 150 m; CO, some UFP), "consistent decay or change over the entire distance range (e.g., benzene, nitrogen dioxide)", and "no trend with distance (e.g., particulate matter mass concentrations)".
- p.4 Table 1 (background normalised): NO2 edge multiplier 2.9, background at 380 m; NOX 1.8, 570 m; PM10 1.3, 176 m.
- p.5 Table 2 (edge normalised): NO2 42 % decrease, levels at 550 m; PM2.5 22 % decrease, background not reached within data (986 m).
- p.8: "nighttime or presunrise conditions can lengthen, to perhaps two or three thousand meters, the distance at which near-road pollutant concentrations decay to background".
- p.8: background values are biased low across studies, which lengthens estimated distances to background.

**Consequences (implemented in patch_v7100cf, fig:weekend caption).**
- (K5) Daytime NO2 from one road is at background by 0.38-0.55 km; og sits at 3.4 km and the TEMPO pixel spans kilometres  =>  the freight-specific weekly NO2 cycle is network-scale truck activity, not one counted road's plume. This agrees with the TEMPO field result (tab:field: near equals far around the terminal).
- (K6) PM2.5 mass has no distance trend in the synthesis  =>  the PM2.5 NOT-DETECTED weekly contrast is the expected result, not a power failure alone.
- (K7) Pre-sunrise footprints of 2-3 km bring og inside reach only at night  =>  a night-only weekly contrast (hours 03-07) is the next pre-registered split.
