## METHOD_NOTES GI -- 2026-10-20 (CEAR v1.0.32, turn 12) -- LF-1 decided on 276 days: 1002 is neither local nor background; the elasticity is the local share

Result (ais_pm_2023_v023_partial_stdout.txt, 276 joined days, 24-HR BLK AVG, BB over 41 weeks, adjacent-week rho -0.13).
Model C: b_logws median -0.292, 95 per cent interval [-0.428, -0.148]; Pr(b < -0.5) = 0.001; Pr(b > -0.2) = 0.108. Under the grading
rule both regime hypotheses are SUPPORTED_NEG as stated: the receptor is not a local-source receptor (-1 excluded) and not a pure
background receptor (0 excluded, Pr 0.89 that b < -0.2). The number itself has a physical reading. With C = B + L, B regional and
L = Q / (u sigma) the local, dilution-governed part,
    d log C / d log u = -(L / C)  (holding B and Q fixed),
so the posterior of -b_logws is the posterior of the local share of daily PM2.5 at 1002: 0.29 [0.15, 0.43]. About three tenths of the
daily mean is dilution-governed local mass (ships, trucks, industry, dust together); seven tenths is regional. That is the first
quantitative statement about 1002 in the project that comes from physics rather than from a site label, and it sets the ceiling for any
ship term at daily resolution: a hotelling effect can only live inside the 0.29.
Assumptions, checks, actions. (a) B independent of u on the daily scale -- not exactly true (regional PM is itself ventilated); the
elasticity then understates L/C, so 0.29 is a floor. Check: the same fit on an upwind or regional reference series (GF M3) should return
an elasticity near 0; if it returns -0.2, the local share at 1002 is the difference. (b) Q independent of u -- fine for ships and trucks,
not for wind-blown dust; action: the summer-dust months are flagged if their residuals drive the slope (a leave-one-month-out table next
patch). (c) Log-linear in log u -- the physics gives it; check: binned means of log C against log u in five bins, straight within the
bootstrap bands, printed next patch (LF demands the plot before the parametric claim; here the claim came first and the plot is owed).

Consequence for the design. The daily-mean model is retired for ship attribution and kept for the local-share statement. The ship test
moves to the hourly local increment (GF M2-M3): hours with wind from the berth sector against hours without, within day, with the
hotelling vessel-hours at the terminal as the dose. The 0.29 is what that test has to decompose.

Other terms on 276 days (Model A). Season now resolves: cos -0.108 SUPPORTED_NEG, sin +0.122 SUPPORTED (spring high, autumn low);
Saturday -0.19 and Sunday -0.16 SUPPORTED_NEG, Tuesday +0.13 SUPPORTED -- the weekend deficit on PM is about 17 per cent where the
hotelling exposure has none (GC), the truck signature. Ship terms UNRESOLVED as before; aux_pm Pr 0.85, the same direction as the
raw hotel term, no verdict.

Verifier W4 queued (GI reading). Graph v0.5.6 selftest passed (graph_selftest_v056_stdout.txt).

Still open and unchanged: fig 10 (DLM route); SO2 and traffic space-time diagnostics; six prose columns into SIGNPOST boxes; maneuver
mode; second harmonic (now with the season resolved, the harmonic is checked, not assumed); 2025 column map; class-split V6 at STOP 2;
autopush stash-before-pull; the binned log C vs log u plot (LF).
