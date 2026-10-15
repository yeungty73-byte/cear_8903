## BD. Schulte & Venkatram, Urban Transportation and Air Pollution (2018), disp83.part1: pp. 17, 87, 89, 95, 97, 103, 104, 108, 112, 117 -- CEAR v1.0.23, 2026-10-14, Fable
The book the kernel descends from (RLINE's authors), read whole from the frequency comb for the first time; earlier citations (p. 87 h_0, Ch. 3--4)
came from the terms table, not from the page. Bib key in use: schulte2018.

p. 17 (Introduction). Chapter 3 is "a prerequisite for understanding the formulation of plume spreads in models such as AERMOD ... and RLINE
(Snyder et al., 2013; Venkatram et al., 2013)"; Chapter 4 "deals with how the basic highway model can be modified to account for the impact of
roadside barriers, both solid and vegetative"; the authors "present the evaluation of these models with observations to (1) show that the
models provide estimates of real world concentrations and (2) provide the model user with the estimates of model uncertainty." Earns
nothing new; confirms the lineage sentence in 8.3.

p. 87 (Highway model). "this effect is included through an initial vertical plume spread, which is approximately taken to be the height of the
vehicles because vehicle wakes tend to mix pollutant emissions over this height": sigma_z,hwy^2 = h_0^2 + sigma_z^2 (eq. 4.8). "The initial
source size becomes important when the models are used to estimate concentrations very close to the road, where the standard plume spread
equations may be unrealistically small". Parallel-wind limit: the cos(theta) denominator is regularised; "this approach has an error of less
than 25% when theta approaches 90". "Under low wind speeds, horizontal meandering of the wind spreads the plume over large azimuth angles,
which leads to concentrations at receptors upwind relative to the vector averaged wind direction." Earns (8.3, the h_0 sentence already
cites this page): one clause -- the parallel-wind regularisation carries up to 25% error at theta -> 90, which is the geometry of the I-516
and SR 21 axes seen from the west-side receptors, so the kernel's own authors bound its error at exactly the bearings tab:bridge fits.

p. 89 (Evaluation). "Results from the highway model compare very well with ... a 1:150 scale wind tunnel model of a 6-lane divided highway
(Heist et al., 2009)" and "the Idaho Falls tracer study (Finn et al., 2010) ... a 54 m-long sulfur hexafluoride tracer line source release
positioned 1 m above ground level"; "the observations remain within a factor of two of the model estimates. Overall, there is very little bias
in the model and very good correlation." Earns (8.3): the kernel's pedigree is a factor-of-two agreement on a flat plain and a wind tunnel;
nothing in its validation set is a port arterial under a sea-breeze regime, so the factor of two is the floor of its uncertainty here, not
the ceiling. One sentence, kernel paragraph.

p. 95, 97 (Barriers). Recirculation zone "about 6 barrier heights" behind a single barrier, "4 barrier heights downwind of the upwind barrier
when there are barriers on both sides"; "the flow in the recirculation zone is directed toward the upwind barrier close to the highway
surface ... also observed in street canyons on the leeward side". Upwind-barrier model: emissions inside the recirculation zone "originate
from a line source located on the upwind barrier at half the height of the barrier". Earns (tab:remedy, the barrier row, one clause): a
sound wall between Louisville Road and the Ogeecheeton lots is modelled as a raised line source at half wall height with a six-height
recirculation zone, so the receptor side of such a wall is the lee of a canyon, and the wall's benefit is a function of wind direction, not a
constant.

p. 103--104 (Solid-vegetation barrier, Sacramento 2016). sigma_w downwind of the solid-vegetation barrier "25% smaller than ... downwind of the
solid barrier"; "The average concentration downwind of the solid-vegetation barrier was 13% lower than the corresponding value downwind of the
solid barrier. Although the vegetation enhanced the mitigation effect of the solid barrier, this was not the case for all of the observed
data." "Vegetation decreases downwind turbulence levels, which can lead to higher concentrations relative to those measured next to a road
without barriers." Summary: "sigma_z = h_0 + sigma_w x / U ... the product sigma_z U varies linearly in the absence of h_0." Earns (tab:remedy,
vegetation row -- the second source note W asked for beside Cesari): a vegetation barrier cuts 13% on average and raises concentrations
when it damps turbulence more than it lofts the plume, so the row's status is conditional on the measured sigma_w, which the one-minute
panel supplies at KSAV and no instrument supplies at the fence. One sentence. The summary form sigma_z = h_0 + sigma_w x/U is the kernel in
one line: its three inputs are h_0 (vehicle height), sigma_w (the term the record lacks) and U at the surface -- which is the (u_*, L)
indictment of 8.3 said in the authors' own variables. One clause, 8.3.

p. 108: reference list (Kalthoff 2005 vehicle-induced turbulence; Schulman 2000 PRIME; Steffens 2014 roadway configurations; Tong 2016
vegetation barrier designs; Venkatram & Horst 2006; Venkatram 2013 wind direction). Earns: Kalthoff 2005 and Steffens 2014 to
REFERENCES_TO_GET (vehicle-induced turbulence is the physical content of h_0).

p. 112 (Buildings). "AERMOD ... incorporates the effects of buildings at the neighborhood and city scale ... uses the city population to
estimate the enhanced positive heat flux and the increased boundary layer height"; "PRIME is designed for isolated point sources near single
buildings and thus is not applicable to estimating the impact of buildings on dispersion of roadway emissions at the street scale";
"Street canyons are streets with tall buildings on either side"; street-scale resolution "10--100 m". Earns (8.3, beside the Haeger-Eugensson
open-road sentence, one clause): the regulatory model's building treatment is a population-scaled night heat flux and a point-source
downwash scheme, neither of which is a street-scale object, so the open-road reading of the west side rests on the receptors' own geometry
and not on a model that could have represented a canyon had there been one.

p. 117: urban canopy layer modelled "using concepts similar to those of forest canopies" (truncated). Earns nothing.

Status in tab:adm: none changes. Owed: 8.3 (factor-of-two pedigree sentence; parallel-wind clause; sigma_z = h_0 + sigma_w x/U clause;
AERMOD-buildings clause), tab:remedy (barrier clause, vegetation sentence); all cite schulte2018 with pages. Next in the queue: disp83.part2
(pp. 117 onward, the canyon model), then Zimmerman & Ver Hoef stat85d.
