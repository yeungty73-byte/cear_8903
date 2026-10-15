## BL. Stull ch. 18 Atmospheric Boundary Layer (met83d.part1: pp. 158, 537, 714, 718, 719, 725, 733) -- the surface-layer pages behind the (u_*, L) indictment -- CEAR v1.0.23, 2026-10-14, Fable
Read from the first-comb extract on main (met83d was listed in U from its head; the chapter-18 pages were never read whole). p. 537 is the
thunderstorm chapter's bulk Richardson number (CAPE over 0.5 dM^2), selected on "richardson number"; it earns nothing for a surface-layer
report and is noted so the comb's "bulk richardson" seed is retired. p. 158 (ch. 5): Ri_c = 0.25, "laminar flow exists only if the layer of
air is stable both dynamically and statically"; earns nothing new.

p. 714 (18.x, mixed-layer growth). dz_i/dt = w_e + w_s; F_H(z_i) = -w_e dtheta; "During free convection ... the entrained kinematic heat flux is
approximately 20% of the surface heat flux ... A = 0.2 is called the Ball ratio"; worked: w_e = 0.02 m/s "when applied over 12 h of daylight
works out to z_i = 864 m". Earns (8.3, one clause beside the mixing-height remark): the mixed-layer depth the kernel's convective hours sit
under is set by the surface heat flux and the capping jump, neither of which KSAV reports, so the daytime z_i that bounds vertical dilution
is an unobserved input in the same class as L -- the hh_mixing_height.py estimate is a flux-ratio reconstruction, not a measurement.

p. 718 (Log profile, neutral). u_* = k M(z_R) / ln(z_R/z_o) (18.13); M(z) = (u_*/k) ln(z/z_o) (18.14a); "A perfectly logarithmic wind profile
would be expected only for neutral static stability (e.g., overcast and windy) over a uniform surface." "The drag coefficient decreases as
the air becomes more statically stable. For unstable air, roughness is less important". Earns (8.3, the roughness sentence): the AERSURFACE
z_o by sector enters the kernel through 18.13, a neutral-profile identity, so u_* is exact only on overcast, windy hours and is biased in the
two regimes the port signal lives in -- stable nights (profile log-linear, 18.15) and convective middays (profile radix, 18.17) -- which is
the mechanism behind the refit's stability-class misfit. One sentence.

p. 719 (Obukhov length; radix layer). L = -u_*^3 / (k (|g|/T_v) F_Hsfc) (18.16): "the height in the stable surface layer below which shear
production of turbulence exceeds buoyant consumption"; worked L = 41.3 m at u_* = 0.3, F_H = -0.05; at z = 50 m the stable profile gives
11.3 m/s against 5.9 neutral -- a factor of 1.9 in wind at 50 m from stability alone. Radix layer: "For statically unstable ABLs with vigorous
convective thermals ... wind speed becomes uniform with height a short distance above the ground" (18.17, zeta_* with w_*). Earns (8.3,
the Turner sentence's neighbour): L is a cube of u_* over a heat flux, so a 25 percent error in u_* is a doubling of L, and the stable-hour
transport wind at plume height differs from the neutral extrapolation by a factor near two in the worked case -- the size of the
stability-class misfit tab:refit records is the size this page predicts. One sentence; the 1.9 is the number.

p. 725 (TKE budget). S = u_*^2 dM/dz ~ a M^3, a = 2e-4 m^-1 at 10 m; B = (|g|/T_v) F_Hsfc; epsilon = TKE^{3/2}/L_eps, L_eps ~ 50 m; R_f = B/S;
"eq. (18.31b) for S is not accurate for statically stable conditions"; worked night TKE 1.14 m^2 s^-2 at M = 5, F_H = -0.02. Earns (8.4.2,
the one-minute panel): sigma_theta^2 and sigma_w^2 are the lateral and vertical shares of a TKE whose shear production goes as M^3 and whose
buoyant term changes sign at sunset, so the day/night ratio of sigma_theta the panel measures (2.7--5.3 within a speed class) is the
signature of B switching sign at fixed S, and a scheme in hourly inputs cannot carry it because B is a flux no hourly station reports. One
sentence.

p. 733 (summary). "At night in fair weather, there is a shallow stable boundary layer near the ground, with a nearly neutral residual layer
above. Turbulence is weak and sporadic. Winds often become calm near the surface, but can be very fast a few hundred meters above ground."
"K-theory, neglects the large eddies, but gives good answers for special regions such as the surface layer in the bottom 10% of the
atmospheric boundary layer." Earns (8.3): the calm-hour predicate (U < 1.5 m/s at KSAV) selects the hours in which the 10 m wind is least
representative of the transport wind above it -- the nocturnal jet case -- so the calm-hour exclusion removes the hours the kernel would most
misread, and the exclusion is a condition of the kernel, not only of the receptors. One clause.

Status in tab:adm: none changes. Owed: 8.3 x3 (roughness/neutral identity; L as cube of u_*, the 1.9; calm-hour predicate), 8.3 mixing-height
clause, 8.4.2 TKE sentence; all cite stull2015 with pages. Queue next: met83h parts (the chapter-vocabulary comb: pp. 125, 433, 665, 713 are
new; 749/750/757 read in BC) once TL's push lands them on main.
