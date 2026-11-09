## AX. Readings audited as arguments, not expositions (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100ab = 1313ff4, 409,023 chars, a1bdf21cee29)
TL: every "Reading." paragraph is to be audited -- flat exposition, or a deconstruction -> reconstruction with a point to make and, as bonus,
something a later paragraph spends; the paragraphs are to be worked dialectically, unnesting what the panel lines already carry and keeping
the wrappers that pay off. Have the Readings been kept current with the READING_NOTES? Partly: AD/AE/AF/AG/AH entered 8.1, 8.3, 8.4.5 and
the wind audit in v7.100p--u (each one period), and this week's AN--AW entered as panel lines and captions; the Readings that predate the
rule (the weather/placebo Reading TL quotes, the Counted-road Reading) were not re-read against the notes. From this turn the Readings
are re-read whenever a note lands in their panel.

### AX.1 The weather/placebo Reading, worked
Flat form (TL's quote): six sentences, four of them "The X is/does Y." and a figure pointer as the last; connectives per sentence 0.33;
no kernel in the final position. Dialectic: what does the panel assert that the lines do not? Lines: weather ordinary; |m_s| <= 0.1; window
mean unchanged; 2026 port-sector hours < 2025 on every instrument; placebo dates of either sign; met-equivalence found ctrl25 odd. Kernel:
the design measures the comparison year, not the opening. Unnested: the one-minute wind sentence and the 3 -> 1 network sentence are not
limbs of that kernel; the first is the kernel of its own panel, the second is the reason the FEM check is one site -- kept, as a second
short period, with that reason stated. Payoff (bonus): the pre-opening window and summer 2024, which the count side now carries beside
ctrl25 (hh_window_bayes_v1), are the instruments that decide which year is odd, not a further test at tau -- this is where AT.4/AU.1's
"approach-road rise predates tau" is spent later. Rebuilt: one period of three because-clauses in front of the kernel and the so-that
payoff, then one period for the two unnested facts and the figure pointer.

### AX.2 The Counted-road Reading, worked
Twelve sentences, mostly declaratives, two of them the kernel's halves ("the coefficients are exonerated and the surface-layer inputs
indicted"; "whatever moved receptor PM2.5 after 15 July, it was not the change in heavy-vehicle volume"). Kernel chosen: the second,
because S4's status hangs on it. Limbs, in order: the kernel found its signal and its own error; the regulatory refit halves the kernel's
range and leaves the data's forty times wider; Bound II reaches |Delta_s| <= 0.07 against delta_s of 0.17--0.81; Louisville is 2--9 percent of
the dose; the shape test (flat-to-rising in U, flat in k); bearing collinearity. Payoff: the connector-side dose is the one term left; S4
keeps its status; the Zimmerman--Ver Hoef twin (p. 269; pp. 25--26, 118) is the same rule at the same place, with the connector in place
of the covers. Rebuilt as three periods (the first two over eighty words would otherwise fuse), the data caveat (854 hours; hh no pre26)
kept as the closing short period because a caveat is not a limb.

### AX.3 Tooling: hh_reading_dialectic.py v0.1
For every line beginning \lead{Reading.}: sentences; mean words; flat_share (sentences opening on a determiner or bare noun phrase, under
30 words, with no subordinator); connectives (because, since-not-followed-by-a-year, so, therefore, hence, while, although, whereas,
which is why, =>); payoff refs in the final sentence; pointer_tail (a final "Figures N draw ..." sentence). Flags: flat (flat_share >= 0.5
and connectives per sentence <= 0.4), no-kernel (final sentence with neither connective nor reference), pointer-tail. Selftest: TL's quoted
paragraph -> flat_share 0.67, flags flat;pointer-tail; the rebuilt one -> connectives 3+, a reference in the final sentence, no flag.
Output met/tex_reading_dialectic_v1.csv, ranked; the Readings it ranks worst are the next to be worked, each against the notes that
have landed in its panel since it was written.

### AX.4 Counted-road panel to relations (patch_v7100ac.py)
Kernel v0.1 (46 prose words), Refit sensitivity (54), Identifying restriction (40), Not-proportional (70) as relations; panel 4,412 -> about
4,130 set characters (0.84 page). Numbers unchanged.
