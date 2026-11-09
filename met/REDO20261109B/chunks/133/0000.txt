## METHOD_NOTES GW -- 2026-10-22 (CEAR v1.0.33, turn 26) -- T1b, the selftest repair, the Status line at T2, what replaces the HOLC instrument for the four communities

T1b (no variation). When every unit on both sides of a contrast carries the same value the verdict is NO-VARIATION with the counts; the ORS-route run
printed SUPPORTED_NEG on 26 zeros, which T1 could not catch because both sides passed the floor. Implemented in patch_holc_routes_v031 with the
selftest repair (the v0.1 fixture has 6 HH units, under the floor of 8; the selftest sets the floor to 6 for the fixture and restores it) and polygon
names in the T2 ids. Anchor test and T1b fixture passed natively; the full selftest runs in the cmd block.
Leave-one-out as a check (new beside the BB): for a contrast with 8 units on a side, the posterior is reported with and without the unit of largest
leverage; a verdict that changes grade when one unit leaves is reported as carried by that unit (D16 here).
Status line (patch_siting_status_v2): two grains, two route sets, the leave-one-out, the four communities' position relative to the 1937 map; no
verdict claimed. Fixture passed on the turn-25 Status text.
Instrument for the communities (rule R3, appended): where a unit lies outside the 1937 survey, the HOLC grade is undefined and is not imputed; the
historical instrument for such units is the annexation date and the land-use designation at the time the connector was built, each from a dated
municipal or GDOT document recorded in the inventory before use. The wish list below asks for those documents.
D20: the dr:redline reference fell back to the secref because the TeX holds no derivation label for redlining (tex_labels_dr_t25.txt lists only
dr:grade); the redlining material sits in a table (tab:lanescope) and a figure, not a derivation box; the fallback stands and the next TeX pass may
add \label{dr:redline} to the redlining panel if one is written. Compile t25 clean except the microtype notice and the 3.0 pt page vbox.
