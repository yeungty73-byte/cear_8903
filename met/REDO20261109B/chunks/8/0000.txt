## BS. The two runs read: the network does not move at tau, and the kernel's spread is the bridge -- CEAR v1.0.24, 2026-10-15, Fable
Network shift (hh_network_shift v0.1.1 on 27 stations; 15 modelled, pooled weekly rho = 0.14). Against pre26: mu = +0.017 [-0.007, 0.040],
tau = 0.013 [0.001, 0.051], every station shrunk to the common value (weights 0.06-0.31), no interval excludes zero. The connector's first
eleven weeks moved weekday heavy volume nowhere in the network relative to the eleven weeks before it -- approach roads included (Grange raw
+0.06 +/- 0.05, I-516 at W Bay +0.07 +/- 0.05 on seven post weeks). Against ctrl25: mu = -0.04, tau = 0.19 [0.13, 0.30]; up Brampton +0.16
[0.08, 0.23], Grange +0.17 [0.09, 0.24], I-516 +0.09 [0.01, 0.17]; down Louisville -0.12 [-0.23, -0.01], SR 404 Spur WB -0.31 [-0.44, -0.19],
US 17 Liberty -0.10. Against summer24: tau = 0.21; Louisville +0.22 [0.08, 0.36], I-516 +0.21, Grange +0.19; SR 404 Spur -0.23. By the BR rule:
between-year dispersion large, between-street dispersion at tau nil; Louisville's sign reverses between the two prior summers, so its ctrl25
contrast is the year (tab:tadawin's reading stands); the one relation that holds against both prior summers is the approach pair up and the
SR 404 Spur (the legacy loop to I-16) down, and pre26 places both before 15 July -- the BF/BH finding (approach rise predates tau) now has a
network-wide form and a counterpart on the loop the trucks left. Caveats carried into the TeX: 510138 (I-516 at SR 204, camera) has an
all-record heavy share of 0.8% and reads -0.56 in both year comparisons -- a classifier record, not a traffic one, until checked; 519816,
519818, 510390 are zero-heavy (VOL-LL) and were never in the model; direction channels summed; 510129 on seven post weeks. Tool fixes: the
reducer cut ids to six digits (1030159, 1790018 lost their geometry) -> v0.1.1; v0.1.2 of the shift model excludes stations below 2% heavy
share before fitting, so the next run drops 510138 and the ctrl25/summer24 tau will fall accordingly.
Neutral refit (hh_bridge_neutral v0.1.1, Turner D, ws >= 5, z0 = 0.3, kernel v0.2). Inside the slice sigma_w runs 0.77-1.16 m/s across the
terciles; the tercile slope ratios are 1.5 (og, 2,468 h), 1.3 (hh, 984 h), 2.1 (wv, 2,319 h) against all-class ratios of 1995, 96 and 338 ->
verdict "bridge" at all three sites under the BQ rule: the three-decade spread of tab:refit is the KSAV->Turner->Golder bridge, not the
traffic term. The neutral-slice slope itself is weak (Pearson r 0.02-0.11) and excludes zero only at wv, 4.9 [2.0, 7.9] ug/m3 per unit X;
og 3.4 [-2.2, 12.1], hh 0.6 [-18, 20]. So the inputs are indicted and the kernel's form is not -- and the coefficient the present inputs
license exists at one receptor. The umin=3 sensitivity (bridge_neutral_umin3_stdout_v1.txt) is on main and not yet read. Both results are in
the TeX as v7.100ap (8.3 sentence; 8.2 Network-shift dlw). tab:adm: no status changes; S4 remains open on evidence.
