
## READING_NOTES add ED -- 2026-10-18 12:03 CDT (13:03 EDT) (CEAR v1.0.29)  [private]

### Lane, Morello-Frosch, Marshall & Apte (2022), ES&T Letters 9:345-350 -- graph red86a, run natively (TL attached the PDF)
Text layer: page-marked excerpt of pp. 345-348 (text_lit/repo/literature/2022_lane_redlining_excerpt.txt; references omitted).
Seeds 'within grade; intraurban; population-weighted'; 50 nodes, 397 PMI edges, 36 grep-eligible.
Top lift: population-weighted 4.45, intraurban 4.39, population-weighted mean 1.81, city 1.41, higher 1.14, census 1.11, HOLC areas 1.08.
Strongest edges: spatially sharp--urban areas 2.08; levels higher--neighborhoods overall 2.08; population-weighted mean--population-weighted 1.79;
blocks--land-use regression 1.39; between grade--larger 1.39; railroads--sources 1.23.
--question "within grade;intraurban;population-weighted;higher;distributions;census;holc areas;gradients;redlining;intraurban disparities;levels".

Quotes (radius = the edge's sentence window):
- Q-ED1 (p.346, spatially sharp--urban areas): "Urban areas tend to exhibit spatially sharp NO2 gradients because primary traffic emissions are a
  major source of NO2. In contrast, PM2.5 varies more on a regional scale."
- Q-ED2 (p.347, population-weighted mean): "Our core results are expressed as population-weighted statistics ... we present adjusted statistics
  that hold constant for city-to-city differences ... the difference between census block levels and the corresponding urban PWM across all HOLC areas."
- Q-ED3 (p.347, levels higher--neighborhoods overall): "PWM NO2 levels are higher in D neighborhoods than overall in 80% of the 202 cities and lower
  in A neighborhoods than overall in 84% of cities."
- Q-ED4 (p.347, railroads--sources): "the portion of people living near railroads and primary roadways increases monotonically by HOLC grade";
  highways "were preferentially constructed through Black and brown communities."
- Q-ED5 (p.348, between grade--larger): "Most of the disparities we observe are within grade rather than between grade."

### Method consequences (implemented in hh_between_within_pw.py v0.2, beside v0.1)
1. Q-ED2 -> every group mean is population-weighted (block-group residents per km2); the Lane intraurban statistic I_g = PWM_g - PWM(mapped).
2. Q-ED3 -> the Savannah test is the city-level instance of Lane's 80% and 84% shares: is I_D > 0 and I_AB < 0 here?
3. Q-ED1 -> NO2, not PM2.5, is the between-group tracer (agrees with the class-robust NO2 bootstrap and the PM2.5 suppression flag);
   a 2-5 km satellite pixel blurs 'spatially sharp' gradients across 26 HOLC polygons, so a block-level surface is wanted beside TEMPO:
   CACES land-use regression NO2 (Kim et al. 2020) and Lane's extended data (figshare 10.6084/m9.figshare.19193243), which may already hold
   Savannah's PWM by grade.
4. Q-ED4 -> the adjusted form should add rail and industrial proximity (frs_freight_facilities_v1.csv, nei_so2_sources_v1.csv) beside the
   terminal and interstate distances; not yet implemented (next).
5. Q-ED5 -> the between-grade share of population-weighted variance is reported; Lane expects it to be the minority.

Wish list (APA):
- Kim, S.-Y., Bechle, M., Hankey, S., Sheppard, L., Szpiro, A. A., & Marshall, J. D. (2020). Concentrations of criteria pollutants in the
  contiguous U.S., 1979-2015: Role of prediction model parsimony in integrated empirical geographic regression. PLoS ONE, 15(2), e0228535.
- Lane, H. M., Morello-Frosch, R., Marshall, J. D., & Apte, J. S. (2022). Extended data files [Data set]. figshare. https://doi.org/10.6084/m9.figshare.19193243
- Demetillo, M. A. G., Harkins, C., McDonald, B. C., Chodrow, P. S., Sun, K., & Pusede, S. E. (2021). Space-based observational constraints on
  NO2 air pollution inequality from diesel traffic in major US cities. Geophysical Research Letters, 48(17), e2021GL094333.
