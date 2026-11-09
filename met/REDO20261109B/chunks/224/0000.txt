## BC. Stull, Practical Meteorology (2015), ch. 19 Pollutant Dispersion, pp. 742, 749, 750, 751 (met83d.part2; pp. 735 and 757 are exercise pages) -- CEAR v1.0.23, 2026-10-14, Fable
Closes the reading section U opened (pp. 742--751 were summarised there from the extract head; this is the full read, quoted). Bib: stull2015,
owed since U (the TeX key in use is stull1988).

p. 742 (Turbulence statistics). "M is the mean wind speed [usually averaged over time (~30 min) or horizontal distance (~15 km)], and M' is
the instantaneous deviation from the mean value." "the wind speed that affects the pollutant plume must be defined as an average speed over
the vertical thickness of the plume." Sample application: sigma_v = 1.61 > sigma_w = 1.0 "therefore Anisotropic in the y-z plane"; "In this
example is greater spread in the crosswind direction than in the vertical direction, hence dispersion looks like the 'statically stable' case
plotted in Fig. 19.2. By looking at the spread of a smoke plume, you can estimate the static stability." Earns (8.4.2, the one-minute wind
panel): the ratio sigma_v/sigma_w is itself a stability reading, so the lateral-turbulence variance the one-minute ASOS supplies is half of
a stability classification the kernel could use in place of Turner's class, the vertical half being the term no surface station gives.
One sentence.

p. 749 (Plume rise). Neutral: z_CL = z_s + [a l_m x + b l_b x^2]^{1/3}, a = 8.3, b = 4.2, "the plume centerline keeps rising as distance from the
stack increases. It ignores the capping inversion at the ABL top". l_m = W_o R_o / M, l_b = W_o R_o |g| dtheta / (M theta_a). Stable:
z_CLeq = z_s + 2.6 [l_b M / N_BV^2]^{1/3}. Worked stack: W_o 20 m/s, 200 C, 250 g/s SO2, z_s 75 m, R_o 2 m, M 5 m/s; l_m = 8 m, l_b = 3.87 m;
stable at 5 K/km: dz_CLeq = 216.7 m, z_CLeq = 291.75 m. "The actual plume centerline does not reach the equilibrium height instantly."
Earns (8.4.5, the mill as source): a kraft-mill recovery stack of this order rises two to three hundred metres above its top under stable
stratification and keeps rising under neutral, so its ground footprint at 1.6 km is the near field of an elevated release, consistent with
the midday-maximum diurnal of the exceedances (fumigation of an elevated plume) and inconsistent with a ground-level source; the sentence
cites the worked case as an order-of-magnitude analogue, not as the mill's own parameters, which the record lacks. One sentence.

p. 750 (Gaussian concentration distribution). "For neutral and stable boundary layers (PG types C through F), the sizes of turbulent eddies
are relatively small compared to the depth of the boundary layer. This simplifies the problem by allowing turbulent dispersion to be modeled
analogous to molecular diffusion." Eq. 19.21 at z = 0: "The pattern of concentration at the ground is called a footprint." "The above two
equations assume that the ground is flat, and that pollutants that hit the ground are 'reflected' back into the air. Also, they do not work
for dispersion in statically unstable mixed layers." Procedure: sigma_v^2, sigma_w^2 from the ABL chapter; sigma_y, sigma_z from Taylor's
statistical theory (eqs. 19.13); z_CL from plume rise; then 19.20/19.21. Earns (8.3, stability paragraph, one sentence): the Gaussian
footprint is a C--F object by construction, with total reflection at the ground, so the A--B cells of tab:pgclass and the kernel's omitted
sink are two faces of one limitation -- the form neither disperses convectively nor deposits.

p. 751 (Unstable boundary layers). "During conditions of light winds over an underlying warmer surface (PG types A & B), the boundary layer
is statically unstable and in a state of free convection." "some of the emissions are by chance emitted into the updrafts of passing
thermals, and some into downdrafts. Thus, the smoke appears to loop up and down". "This description works only if variables are normalized
by free-convection scales." "non-local dispersion by large convective circulations in the unstable boundary layer works completely
differently than the small-eddy dispersion in neutral and stable ABLs." Earns (8.3, same sentence as p. 750 or its neighbour): the midday
maximum at 1002 and the A--B receptor hours are the w*-scaled regime, in which the kernel's Gaussian form is not an approximation but the
wrong model; the one-minute panel's sigma_w is the input that regime needs and the kernel does not take. One clause.

Exercise pages 735 and 757 earn nothing (problem sets; the comb selected them on 'standard deviation', 'plume centerline' density) -- noted
so the next terms build down-weights pages whose lines begin with 'A\d+' or 'E\d+'.

Status in tab:adm: none changes. Sentences owed: 8.4.2 (sigma_v/sigma_w as a stability reading), 8.4.5 (elevated-release footprint
analogue), 8.3 (Gaussian footprint as a C--F object; convective regime as the wrong model, one clause); bibitem stull2015. Queue next:
Zimmerman & Ver Hoef stat85d/stat85d2 (the targeted comb of 10-14 that AF read in part) and Schulte & Venkatram disp83 (never read whole).
