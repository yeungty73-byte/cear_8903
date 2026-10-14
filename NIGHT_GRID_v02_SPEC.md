# NIGHT_GRID_v02_SPEC.md -- what Fig. 17 (fig:nightgrid) owes before it is read as evidence (CEAR v1.0.22, 2026-10-14, answering TL's two questions)
## Q1. Space separability in Section 8
Status of record. The separability test (kappa_ss'(u) of tab:sep, Obs. 1), the Gneiting fit (Sensitivity B) and the Driscoll--Kraay bandwidth
live in Sections 5 and 7 and govern the *receptor* side of 8 through the delta_s errors. The *count* side of 8.2 carries no analogue: the network
MDM assumes "parameters independent across nodes given parents" (Queen--Smith), the power map treats each station's daily sd as marginal, and the
night grid bootstraps each street separately. None of these tests whether the count residuals are space--time separable or whether the two legacy
streets' intervals are independent -- and the MDM itself reports alpha_B 0.68 -> 0.90, so they are not.
What closes it (one script, inputs local): hh_count_septest.py -- on the Drakewell dailies, (i) the kappa ratio of tab:sep recomputed on
weekday heavy counts for the station pairs B--L, B--G, L--I at lags 1, 3, 7 days; (ii) the cross-semivariogram C_BL(h) vs C_LB(h) symmetry test
of Zimmerman & Ver Hoef p. 352 (note AH) -- asymmetry is a lead/lag between streets, which the MDM's arc direction could not decide; (iii) a joint
weekly-block bootstrap over both streets for every contrast now reported per street. Output: met/hh_count_septest_v1.csv and a one-line
Oath in the 8.2 panel: "count residuals are / are not separable; street contrasts are reported with a joint interval."
## Q2. Figure 17's aggregation
What it does: pools weekday hours within each 79-day window (ctrl25, post26), allocates the daily class 8--13 count to hours by the day's volume
share (a proxy, stated), and bootstraps weekly blocks per street and direction. What it does not justify: (a) why summer 2024 is absent when the
Drakewell record starts 2024-01-01 and tab:heavydose already uses it as the second pre-window -- a one-window baseline is the A2 problem of
Section 3 in another table; (b) stationarity of the hour-of-day profile within a window (a July profile and a September profile are pooled; the
sunrise/sunset transitions move by ~1.5 h across the window); (c) the day/night cut at 06:00 and 18:00, which AE-2 (Seinfeld p. 950) shows are the
transition hours in which neither the stability class nor the sink is defined -- the cut sits exactly on the hours the physics cannot classify;
(d) the two streets are bootstrapped separately although coupled at 0.68--0.90.
hh_night_grid.py v0.2, by edit: (1) add summer2024 as a third window and report post26 - summer2024 beside post26 - ctrl25; (2) four bins --
night 20--05, dawn 05--08, day 08--17, dusk 17--20 -- so the gate hours and the transitions are distinct; (3) a first-half/second-half split of each
window as the stationarity check, reported as a row; (4) joint weekly blocks over both streets and directions, one bootstrap; (5) the caption
rewritten to the judgement contract with the new H_0: night share unchanged across *both* pre-windows and the transitions reported apart. The proxy
caveat stays. Status it can change: none in tab:adm; it changes whether Fig. 17 may be cited for the night increment at all.
Order: hh_count_septest first (its joint-block routine is what v0.2 reuses), then hh_night_grid v0.2 and its caption patch.
