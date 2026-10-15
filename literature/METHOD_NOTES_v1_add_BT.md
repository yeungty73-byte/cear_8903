## BT. Second run of the network model (v0.1.2, heavy-share guard) and the umin=3 sensitivity -- CEAR v1.0.24, 2026-10-15, Fable
With the 2% heavy-share guard, 12 stations leave (the five shells; 519816, 519818, 510390 at 0%; 510138 at 0.8%; 519828 1.6%; 510334 and
510509 at 0.6-0.8% -- two arterials whose classifier evidently does not resolve class 8-13) and 11 are modelled. Against pre26 nothing
changes: mu = +0.026 [-0.007, 0.053], tau = 0.014. Against ctrl25 the between-station spread falls from 0.19 to 0.13 [0.08, 0.23] and mu to
+0.003 -- the -0.56 of 510138 had been a third of the dispersion; against summer24 tau = 0.14, mu = +0.04. The class table keeps its shape:
approach +0.10 / +0.03 / +0.14 (ctrl25 / pre26 / summer24), legacy +0.03 / +0.03 / +0.09, interstate/ramp -0.07 / +0.02 / -0.02, far field
-0.02 / +0.02 / -0.04. The BR reading stands with smaller numbers: flat at tau; the approach class is the one class above both prior
summers; the legacy class is above summer24 and level with ctrl25, which is the two-summer disagreement in class form. v7.100aq revises the
v7.100ap dlw to these numbers.
umin = 3 (bridge_neutral_umin3_stdout_v1.txt): hh 1.85 and wv 2.19 keep the "bridge" verdict; og rises to 29.6 and flips to "not u_*" --
but the ratio is made by the 3-5 m/s tercile alone (slope 0.12, r = 0.002 on 1,452 hours) against 3.6 and 2.6 in the two upper terciles. In
Turner D at 3-5 m/s the 10 m wind is least representative of the transport wind (the p. 733 point) and the neutral identity is least safe, so
the flip is the slice leaving the regime the test was built for rather than evidence against the bridge reading; the 8.3 sentence now says so.
The pooled neutral slope at wv is 4.1 [2.3, 6.0] at umin = 3 against 4.9 [2.0, 7.9] at 5 -- the one receptor coefficient is stable across the cut.
Open: 510334 and 510509 at <1% heavy share on arterials with 25-45 mph limits is implausible for streets carrying any delivery traffic;
their class-8-13 record needs the same classifier check as 510138 before any arterial statement is made.
