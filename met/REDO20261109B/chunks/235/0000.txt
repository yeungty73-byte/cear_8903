## BY. Turner 1970, disp83b.part2 -- pp. 44, 45, 49, 53, 57, 62, 63 (Special Topics, Example Problems, symbols) -- CEAR v1.0.24, 2026-10-15, Fable
OCR is rough (the Workbook is a scan); quotations corrected where unambiguous. Four pages earn.
p. 44 (meteorological conditions of maximum ground-level concentration). "1. For ground-level sources maximum concentrations occur with
stable conditions." "4. For elevated sources maximum concentrations for time periods of about half an hour can occur with fumigation
conditions when an unstable layer increases vertically to mix downward a plume previously discharged within a stable layer ... For large
delta-H, the fumigation will occur some distance from the stack (perhaps 30 to 40 km)." "5. Under stable conditions the maximum
concentrations at ground-level from elevated sources are less than those occurring under unstable conditions and occur at greater
distances ... the difference ... is only a factor of 2 for effective heights of 25 meters and a factor of 5 for H of 75 m." Earns two.
(8.3) The two sources this report separates have opposite stability signatures by the oldest rule in the regulatory lineage: a road is a
ground-level source and peaks in E-G, a stack peaks in A-B and in fumigation -- which is exactly the sign pattern of tab:pgclass at og/wv
(E-G largest) against the midday maximum of the 1002 SO2 exceedances; the stability axis is therefore a source-type discriminant, not only
a dilution axis. (8.4.5) The factor-of-2-to-5 statement bounds how much a 75 m kraft stack's ground maximum can differ between stable and
unstable hours -- a day/night SO2 ratio larger than 5 at 1002 is not dispersion and must be emission or wet removal, which is the premise
the storm test (hh_so2_storm_test.py, METHOD_NOTES BZ) is built on. Two sentences owed.
p. 44-45 (receptor-oriented coordinates; line sources). Gifford 1959: concentration at the receptor from a source at (x, y, H) with the
x-axis upwind equals the source-oriented value -- the licence for summing several sources at one receptor, which tab:bridge does across
I-516 and Louisville. Eq. 5.18 for an infinite line source with the wind normal to it: sigma_y does not appear "since it is assumed that
lateral dispersion from one segment of the line is compensated by dispersion in the opposite direction from adjacent segments", and eq.
5.19 for oblique wind "should not be used where phi is less than 45 deg". Earns one (8.3, beside the Schulte p. 87 parallel-wind bound):
the 1970 rule refuses the line-source form inside 45 deg of parallel; the 2018 kernel bounds its error at under 25% as the angle goes to
90 deg; the I-516 bearing from the west-side receptors sits in the band the older rule excluded and the newer one regularises, so the
kernel's parallel-wind treatment is the one place where the lineage disagrees with itself. Owed.
p. 49 (Problem 1, Table 3-1 note). "Overcast conditions with a wind speed of 7 m/sec indicate that stability class D is most applicable" --
the Turner scheme's own definition of neutral is overcast-and-windy, the same words Stull p. 718 uses for where u_* = kM/ln(z/z_o) holds
(READING_NOTES BL); the neutral slice of hh_bridge_neutral is therefore the Turner class whose definition and the identity's domain coincide.
One clause for the 8.3 neutral sentence; owed.
p. 57 (Problem 23, the expressway). 8,000 vehicles/h at 40 mph -> 1.25 x 10^-1 vehicles per metre; q = vehicles/m x g/s per vehicle;
class D at 300 m, sigma_z = 12 m; eq. 5.18. This is the arithmetic of X_{s,t} in its 1970 form -- emission per metre is flow divided by
speed -- which is why hh_speed_window.py's 37 mph on Louisville enters the dose: at fixed flow a slower street holds more vehicles per
metre. One clause (8.2 or tab:bridge caption); owed. Problem 22's area-source virtual distance (sigma_y0 = s/4.3) is noted as the form a
terminal-yard source would take if GPA ever supplies yard activity; no sentence.
pp. 53, 62, 63 (fumigation problem 13; symbols) earn nothing new. tab:adm: none changes. Queue: Li, Hoi, Mok, Yuen 2023 (Bayesian sensor
text) once its terms file and extract exist; p. 196 of Mensink-Jorba (the parallel BW queue).
