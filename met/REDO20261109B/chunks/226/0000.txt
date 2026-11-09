## BE. Schulte & Venkatram (2018), disp83.part2: pp. 117, 121, 123, 125, 141 -- the street-canyon chapter -- CEAR v1.0.23, 2026-10-14, Fable
p. 117 (Urban canopy). "these models predict an exponential variation of the wind speed with height (MacDonald, 2000): U(z) = U_H e^{(z-H)/l}";
the street canyon as "a prototypical building block of the urban environment ... buildings all the same height and no gaps"; "Depending on
the aspect ratio ... and the rooftop wind speed and direction, a recirculating vortex flow can develop within the street (Oke, 1988)."
Earns (8.3, the open-road sentence, one clause already implicit): the canyon object requires uniform height and no gaps; the west-side
blocks have neither, so the fivefold Haeger-Eugensson penalty is not available to them even in principle.

p. 121. "Well-known street canyon dispersion models have been evaluated mostly with data collected in European cities, where medium density
urban streets tend to closely approximate the ideal street canyon. Dense urban cores within the United States have significant spatial and
building height variability, putting into question the applicability of the street canyon dispersion models". "there is little consensus
on the meteorological variables that are most relevant for application to near-road dispersion model parameterizations." The canonical
split: a "recirculating" contribution (vortex trapping, both sides) and a "direct" contribution (leeward side). Earns (8.3): the
no-consensus sentence is the published form of the (u_*, L) indictment -- the field itself has not settled which surface variables govern
near-road dispersion, so the kernel's misfit is a shared ignorance, not a local defect. One sentence, kernel paragraph, beside the
factor-of-two pedigree.

p. 123 (Gottinger Strasse). Emission factors "0.465 and 6.18 g/km of NOx for passenger cars and trucks" (EMFAC 2007): the truck factor is
13 times the car's; "We treat the rooftop concentration as the urban background, so that the difference between street and roof
concentrations is the local contribution". Eq. 5.4: C = sqrt(pi) q / (W sigma_ws) ln(1 + sigma_ws W/(h_0 U_s + sigma_ws w)); when sigma_ws w/(U_s h_0) >> 1,
C = sqrt(pi) q / (W sigma_ws) (5.5), "insensitive to the initial vertical plume spread". Earns (8.2 / tab:heavydose remark): the 13:1 NOx
factor is why a heavy-class count and not an all-vehicle count is the dose variable, and why a 2% share of heavy vehicles can be a fifth of
the roadway's NOx -- one sentence where the class 8--13 choice is stated. And: beyond the near field (sigma_ws w >> U_s h_0) the
concentration no longer depends on h_0, so the kernel's h_0 sensitivity is confined to the first tens of metres, which the receptors
(200 m and more) are outside. One clause, 8.3.

p. 125 (OSPM). sigma_z = h_0 + sigma_ws x/U_s (5.7); C_direct = sqrt(pi) q/(W sigma_ws) ln(1 + W sigma_ws/(h_0 U_s)) (5.8); C_recirc = q/(W sigma_wr)
for H >= W (5.9); U_s = U_t ln(h_0/z_0)/ln(H/z_0) (1 - 0.2 p sin Phi) (5.10). Earns nothing further; records the form the Toscano/Naples and
Haeger-Eugensson comparisons were made against.

p. 141: reference list (Vardoulakis 2003 canyon review; Soulhac 2011 SIRANE; Hanna 1989 bootstrap/jackknife confidence limits for model
evaluation; Smit 2010 emission-model validation meta-analysis). Earns: Hanna 1989 to REFERENCES_TO_GET -- the model-evaluation
confidence-limit paper is the frequentist ancestor of the interval discipline Section 8 applies, and it belongs in the error-model
reconciliation sentence beside Driscoll--Kraay.

Status in tab:adm: none changes. Owed: 8.3 (no-consensus sentence; h_0 range clause; canyon-definition clause), 8.2 (13:1 NOx factor
sentence). Queue next: Zimmerman & Ver Hoef stat85d / stat85d2 (targeted comb of 10-14), then the eight cohort keyness files for the next
--question strings.
