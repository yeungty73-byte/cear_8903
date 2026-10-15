## BX. fig:networkprofile v0.4 -- the two VQA faults repaired, the wash chosen by measurement, the figure gated and placed -- CEAR v1.0.24, 2026-10-15, Fable
Faults of v0.3 (TL, visual): (c)'s title ran into (b)'s x-axis label; nothing marked which side of the diagonal in (a) is the finding.
v0.4: the right column gets hspace 1.15 (was 0.95) and both x-labels sit at labelpad 1.5; the audit on the saved PDF reports no collision.
Shading: the side below the diagonal, JS_tau < JS(yr), is the side on which the opening moved a station's rhythm less than one ordinary
year does -- the desirable side for H_0 of the caption. hh_style v0.3.1 gains wash_choice(): the four palette washes (denim, sage, orchid,
rust) at alpha 0.35-0.80 are composited over white, the WCAG contrast of every marker hue in use is computed against the composite, and
the wash is the one with the highest minimum marker contrast subject to >= 3:1 (the 1.4.11 non-text floor) and >= 1.08 against the grid.
Result: sage #DCE9D3 at 0.35 (composite #F3F7F0); minimum contrast 3.12, set by the grey I-516 marker; navy 9.3, orchid 7.0, rust 6.3,
sage 5.6. Every denser wash fails on grey (0.50 -> 3.02 borderline, 0.65 -> 2.92), so the shading is light by measurement, not by taste.
Table in met/fig_network_profile_contrast_v1.csv. Notation: the subscript "yr" at 5.2 pt tripped the small-text rule and became JS(yr);
the gate's prose-wall rule now counts alphabetic words only (two panels' numeric tick rows had shared a baseline and read as a 16-word
wall). The tick-gap test of v0.2.1 had been dead since it was written -- its append was swallowed by a trailing comment -- and is live again.
Gate on the shipped PDF: fonts DejaVu Serif only, 0 small, 0 off-page, 0 collisions, 0 tight, 0 letter-spaced, 0 overlap, 0 walls.
Placed: v7.100ar, figure* after fig:nightgrid, forward reference in the 8.2 Network-shift dlw. Caption unchanged in substance from v3.
