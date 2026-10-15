## BU. Diurnal profiles of the whole network, read natively from met/drakewell_profile_v1.csv -- CEAR v1.0.24, 2026-10-15, Fable
Sixteen stations have all four windows. Shape distance (Jensen-Shannon on the 24-hour share vector): median post26-to-pre26 0.015,
post26-to-ctrl25 0.014, post26-to-summer24 0.021, against 0.015 between the two prior summers and 0.018 between pre26 and ctrl25; at 11 of
16 stations the post26 profile is nearer pre26 than ctrl25 is to summer24. Night share (20-06) changes against pre26 lie in [-2.3, +1.1] pp
and the two outside +/-1 pp are 519828 (Harbor Pkwy ramp, -2.3, whose whole profile is the least stable in the network, JS 0.046-0.078 to
every baseline) and 290178 (far field, +1.1). Brampton: dusk share +1.0 pp against pre26 and +2.7 pp against ctrl25, night -0.1 / -1.6 pp;
so the AN finding (dusk, not night; direction-specific there, all-vehicle here) is reproduced on the summed channels and about two-thirds
of the dusk rise sits between ctrl25 and pre26, before tau. Louisville: night -0.5 / -0.7 / -0.9 pp against the three baselines, dusk flat.
Approach pair: Grange and Jimmy DeLoach profiles within 0.2 pp of pre26 in every band -- the volume rose (BS) and the hour of travel did not.
Figure: fig_network_profile (16 panels, 7.2 in, the four hues of the palette, post26 heavy; night and dusk bands shaded) with a
judgement caption staged in tex_staged/fig_network_profile_v1.tex. Limits: window means only, no interval -- the per-station daily shares
are in the station files and a day-block bootstrap on them is the next tool (hh_network_profile.py), which also makes the figure
reproducible from the repo instead of from the sandbox. Status: nothing in tab:adm changes; the statement this licenses is negative
(no redistribution of the hour of travel at tau anywhere counted), which is the count-side counterpart of the receptor-side "weather of
post26 is ordinary".
