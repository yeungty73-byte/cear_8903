
## READING_NOTES add EE -- 2026-10-18 12:28 CDT (13:28 EDT) (CEAR v1.0.29)  [private]

### Demetillo, Harkins, McDonald, Chodrow, Sun & Pusede (2021), GRL 48:e2021GL094333 -- graph die86a, run natively (TL attached the PDF)
Text layer: page-marked excerpt (text_lit/repo/literature/2021_demetillo_diesel_no2_excerpt.txt). Seeds 'weekday-weekend; diesel; disparities';
26 nodes, 134 PMI edges. Lift: diesel 2.42, weekday-weekend 2.07, disparities 2.05, satellite 1.10, space time 1.09, inequalities 1.04.
Edges: summer--summertime, winter--decreases, disparities--satellite, atmospheric--variable, inequalities--gradients.
--question "weekday-weekend;diesel;disparities;satellite;space time;time;inequalities".
Quotes:
- Q-EE1 (p.3): "We define weekdays as Tuesdays to Fridays and weekends as Saturdays and Sundays ... We remove Mondays from our analysis" (carryover).
- Q-EE2 (p.2): results are discussed "seasonally, as the NO2 atmospheric lifetime is shorter in the summer, leading to greater co-location between
  NOx emission sources and NO2 columns."
- Q-EE3 (p.8): "a 62% reduction in summertime weekday on-road diesel emissions leads to a 37% decrease in disparities."
- Q-EE4 (p.6): weekend NO2 decreases are "larger in census tracts where residents are primarily people of color or have lower household incomes."
- Q-EE5 (p.7): "the coarser 0.04 degree columns give comparable weekday-weekend NO2 differences to the 0.01 degree product."
Method consequences (hh_diesel_disparity.py v0.1): Q-EE1 -> Tue-Fri vs Sat-Sun, Mondays dropped; Q-EE2 -> summer and winter apart;
Q-EE3 -> the estimand R = 1 - Delta_we / Delta_wd (diesel share of the HHEJ-city disparity); Q-EE5 -> the 0.02-degree TEMPO grid is fine for
weekday-weekend contrasts between neighbourhood groups, but not for 26 small HOLC polygons (graded on the Lane blocks instead).
Also read: Kim et al. (2020), the CACES surface behind the Lane block file; not graphed this turn.
