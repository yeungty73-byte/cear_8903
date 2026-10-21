## READING_NOTES GO -- 2026-10-21 (CEAR v1.0.33, turn 18) -- Karner, Eisinger & Niemeier (2010), ES&T 44(14):5334-5344, read through hh_reading_graph (kar86a) and hh_reading_radius

Status of the text: an EXCERPT (text_lit/repo/karner2010_nearroad_excerpt.txt, 9 journal pages: abstract, methods, results, Tables 1, 2, 5,
limitations, future research) transcribed natively from the Dropbox PDF text extraction; the full pdf2txt run is in the cmd block and the graph
is to be re-run on it (same tag, --maxdf 0.25). Graph (native, this turn): 77 nodes, 420 PMI edges; seeds edge-of-road, background normalization,
distance to background, wind direction, PM2.5; lift of PM2.5 10.1 (the seed sits in its own neighbourhood: 'disagreement between tests', 'does not
vary by distance'); top edges distance-to-background--reach-background (3.33), kruskal-wallis--anova (3.21), nighttime--near-road pollutant (3.21).
Radius 1.298 (median edge x 2) returned 7 paragraphs covering 10 of 11 radius phrases (graph/karner2010_nearroad_excerpt__kar86a_radius_v1.md).
Q1 p.5334: 41 studies, 780 distance-concentration pairs, 263 measurement sets; edge normalization: nearly all pollutants reach background by
   115-570 m; background normalization 160-570 m; three decay classes: rapid (>= 50 per cent by 150 m: CO, UF1), gradual (benzene, NO2),
   none (PM mass). Foundation sentence for the traffic -> residence link: a receptor 3-5 km from the terminal gates is outside every daytime
   gradient in the synthesis, so a truck signal at 1002 or in the four communities is a corridor signal (Louisville Rd, GA 21, I-516), not a
   gate-proximity signal; the community perimeters from Kait decide which blocks sit inside the 150 m, 300 m and 570 m bands.
Q2 p.5335: only wind-from-road observations were pooled; parallel-wind sets excluded -- the same design decision as our port-sector predicate
   at 1002; the GI-GM wind-speed models should be conditioned on sector before the log-wind slope is interpreted.
Q3 p.5335-5336: normalising to traffic volume or meteorology fails across studies for want of common temporal resolution; loess alpha 0.70-0.75
   set by eye; ANOVA checked by Kruskal-Wallis because near-road concentrations are right-skewed with many low values -- the distribution
   diagnostic we never ran on SO2 and the traffic counts (now F10c in hh_scale_var_decomp).
Q4 p.5339-5340: PM2.5 does not vary with distance in the background-normalised ANOVA, yet Kruskal-Wallis rejects and the edge-normalised curve
   declines 22 per cent to 986 m without levelling: PM2.5 is the weakest, longest gradient, which is why a daily PM2.5 model at 3-5 km cannot
   resolve a ship or truck term (GM) and why NO2 (TEMPO, TROPOMI; 42 per cent decline, levelling at 550 m) is the better community-scale tracer.
Q5 p.5342: nighttime or presunrise conditions lengthen the decay distance to two or three thousand metres (Hu et al. 2009, in literature/);
   ultrafine number at night can exceed daytime despite less traffic. This is the physical premise behind fig_night_grid and the stability
   slices: the residential exposure window is the stable night, not the daytime traffic peak -- caption fig_night_grid against this sentence.
Q6 p.5342: concentrations averaged over longer periods vary less than short-interval ones; a background not averaged over the same period as the
   near-road value biases the gradient -- the averaging-period mismatch fig 10 commits when it sets annual bars beside daily claims.
Reading queue: Hu et al. 2009 (pre-sunrise wide-area impact, 1.18 MB, extractable), Zhou & Levy 2007 (spatial extent meta-analysis, to acquire),
Baldauf et al. 2008 (noise barriers; the GA 21 sound walls), Zhu et al. 2002 (already in literature/).
