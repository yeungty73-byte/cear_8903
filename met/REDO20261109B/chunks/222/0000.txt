## BA. Seinfeld & Pandis, dispersion and deposition pages read whole from the frequency comb (text_lit/extracts/..._disp83c.part2.txt; pp. 772, 875, 921, 956, 977, 989, 1244) -- CEAR v1.0.23, 2026-10-14, Fable
Return to the reading programme of record: pages chosen by hh_reading_terms / hh_reading_graph, read from the extract on main, quoted and
page-anchored, each with the sentence it earns in the TeX. (Sections AN--AZ of this file are method and data notes written under the
wrong heading; hh_notes_split.py moves them to literature/METHOD_NOTES_v1.md and leaves a pointer here.)

p. 772 (16.4.3--16.4.4). "Use of the equations derived in this section requires estimation of the Monin--Obukhov length L ... The simplest
approach based on the Pasquill stability classes will be discussed in the next section." "The applicability of the velocity profiles
discussed in this section is limited to only the lowest 10--15% of the planetary boundary layer, in which wind direction does not change
significantly with height. Observations suggest that for unstable conditions the wind speed is rather uniform above this surface layer."
"The Monin--Obukhov length L is not a parameter that is routinely measured. ... Pasquill (1961) proposed a discrete atmospheric stability
classification scheme that was later modified by Turner (1969). The scheme relies on observations of near-surface (10 m) wind, solar
radiation, and cloudiness." Earns (8.3, stability paragraph; already in v7.100h as the Turner sentence): the one addition is the unstable
case -- above the surface layer the wind is "rather uniform" under convection, so the midday maximum at 1002 is transported by a wind the
10-m KSAV reading represents better than it does the stable night, which is the hour the kernel misfits (tab:refit). One sentence, 8.3.

p. 875 (18.8--18.9.1). "the statistical theory should be suitable for describing the spread of a plume in the crosswind direction
regardless of the height but for vertical spread only in the early stages of travel from a source considerably elevated above the ground."
"the theories we have discussed are based on predicting the ensemble mean concentration <c>, whereas a single experimental observation
constitutes only one sample from the hypothetically infinite ensemble" (the C6 window-mean sentence of note S stands). "This fact, although
strictly true only in the case of stationary, homogeneous turbulence, serves as the basis for a large class of atmospheric diffusion
formulas in common use." Earns (8.3, kernel paragraph), new: the RLINE kernel's sigma_y rests on the regime the statistical theory covers
(crosswind, any height); its sigma_z for a ground-level line source does not -- vertical spread from a ground source is the inhomogeneous
case the theory excludes, which is why RLINE's sigma_z is empirical (Venkatram 2013) and why the stability-class misfit sits in sigma_z,
not sigma_y. One sentence, beside the exponential-decay sentence.

p. 921: reference list of ch. 18 (Pasquill 1971, 1974; Nieuwstadt 1980 "Application of mixed layer similarity to the observed dispersion from
a ground level source"; Myrup & Ranzieri 1976, the Caltrans diffusivity scheme; Lin & Hildemann 1997, analytical ADE with dry deposition).
Earns: three entries for REFERENCES_TO_GET -- Nieuwstadt 1980 (ground-level source under mixed-layer similarity is the convective case the
kernel lacks), Myrup & Ranzieri 1976 (a transportation agency's own diffusivity scheme), Lin & Hildemann 1997 (deposition in the ADE, the
sink the kernel omits). No TeX sentence.

p. 956 (20.1): the four-phase framework of wet removal (air, cloud droplets, aerosol, rain), eq. 20.1. Earns nothing for a dry summer
record; noted so the next comb does not re-select it.

p. 977 (20.4--20.5). "For less soluble gases like SO2, uptake is a complex function not only of species properties and cloud droplet
distribution, but also of other species that may participate in aqueous-phase reactions (e.g., H2O2) or control the cloud droplet pH
(e.g., NH3)." "nucleation scavenging ... often incorporating in cloud drops most of the aerosol mass. ... interstitial aerosol collection
by cloud droplets is a rather slow process". Earns (8.4.5): the SO2 record at 1002 is read on non-precipitating hours; on a raining hour
the tracer is partly in the droplet phase and the hourly SO2 is not the stack's emission, so the storm mask (28/17/0 h) is a condition of
the SO2 reading as well as of the PM one. One clause, where the mask is cited.

p. 989 (20.6.2--20.6.3), beyond note S. "Let us ... assume a dry deposition velocity of SO2 of 1 cm s-1 as a representative value" ; "on an
annual basis, dry deposition of sulfur exceeds wet deposition in near-source regions (corresponding to high SO2 concentrations) and is
comparable to wet deposition farther from source regions." "the aqueous-phase pathway is estimated to be responsible for more than half of
the ambient atmospheric sulfate concentrations ... gas-phase daytime SO2 oxidation rates are ~1--5% per hour, while a representative
in-cloud oxidation rate is ~10% per minute for 1 ppb of H2O2." "Pandis et al. (1992) estimated that more than half of the sulfate in a
typical aerosol air pollution episode was produced inside a fog layer the previous night." Earns (8.4.5, two sentences): (i) 1002 at
1.6 km is a near-source receptor in Schwartz's sense, where the sulfur leaves by dry deposition at ~1 cm/s rather than by rain, so the SO2
decline after 2025-09 is a decline in what arrives, not in what is removed; (ii) a fog-processed sulfate night is the one route by which the
mill's SO2 could have reached the PM2.5 record, and it is a nocturnal, humid, episodic route -- which the SO2 ceiling (hour-level,
episode-organised) is the right instrument to look for and the window mean is not.

p. 1244: index page; the back-matter filter passed it because its first line is "Index Term" (the v0.4.4 defect of note R, still open).

Status in tab:adm: none changes. Sentences owed to the TeX: four (8.3 x2, 8.4.5 x2) plus one clause; they go in with the next anchored
patch once the stability paragraph's current line is pasted (it has moved since v7.100h).
