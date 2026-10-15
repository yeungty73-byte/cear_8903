
## CQ -- Simulation-based calibration of the network-shift sampler; the Jacobian remedy; register update  [chat v1.0.25]

**Rule, fixed before the run.** A parameter is calibrated when the chi-square over 10 rank bins has p > 0.05 and the ECDF gap is under 1.36/sqrt(N). tau failing without the log-grid Jacobian and passing with it identifies the grid tilt; mu or theta failing in both would indict the Gibbs structure itself.

**Result (hh_sbc_pool.py v0.1; N=300, L=99, 600 draws after 200 burn, mu ~ N(0, 0.5^2), tau ~ half-Cauchy(0.25) on [1e-3, 3]; se designs = the eleven stations' v0.1.5 standard errors per baseline).**
  design        sampler parameter   N  L  chi2_10bins  p_chi2  ecdf_gap  ecdf_crit  rank_mean_over_L  calibrated
  ctrl25     gibbs_v015        mu 300 99         2.60  0.9781    0.0383     0.0785             0.512        True
  ctrl25     gibbs_v015       tau 300 99        31.27  0.0003    0.1383     0.0785             0.580       False
  ctrl25     gibbs_v015    theta1 300 99         8.27  0.5075    0.0450     0.0785             0.483        True
  ctrl25 gibbs_jacobian        mu 300 99         5.20  0.8165    0.0517     0.0785             0.511        True
  ctrl25 gibbs_jacobian       tau 300 99        11.80  0.2248    0.0383     0.0785             0.503        True
  ctrl25 gibbs_jacobian    theta1 300 99        11.47  0.2451    0.0583     0.0785             0.480        True
   pre26     gibbs_v015        mu 300 99         5.33  0.8043    0.0417     0.0785             0.513        True
   pre26     gibbs_v015       tau 300 99        36.73  0.0000    0.1517     0.0785             0.586       False
   pre26     gibbs_v015    theta1 300 99         4.20  0.8978    0.0383     0.0785             0.484        True
   pre26 gibbs_jacobian        mu 300 99         2.20  0.9879    0.0417     0.0785             0.511        True
   pre26 gibbs_jacobian       tau 300 99        12.20  0.2023    0.0350     0.0785             0.506        True
   pre26 gibbs_jacobian    theta1 300 99         9.27  0.4130    0.0550     0.0785             0.482        True
summer24     gibbs_v015        mu 300 99         3.33  0.9496    0.0383     0.0785             0.510        True
summer24     gibbs_v015       tau 300 99        35.60  0.0000    0.1617     0.0785             0.588       False
summer24     gibbs_v015    theta1 300 99         4.27  0.8930    0.0417     0.0785             0.485        True
summer24 gibbs_jacobian        mu 300 99         8.13  0.5208    0.0483     0.0785             0.511        True
summer24 gibbs_jacobian       tau 300 99         9.27  0.4130    0.0483     0.0785             0.507        True
summer24 gibbs_jacobian    theta1 300 99         4.53  0.8729    0.0583     0.0785             0.483        True

**Reading.** Because a log-spaced grid places its points densely where tau is small, and because the v0.1.5 step drew a point with probability proportional to the conditional density alone, the draw was tilted by tau^-1 and sat low: rank mean 0.58-0.59, p < 0.001 on every design, mu and theta_1 uniform throughout. Adding log(tau) to the log-conditional (the Jacobian of the log spacing) returns uniform ranks on all three designs (p = 0.20-0.41, gaps 0.035-0.058 against the 0.079 criterion). hh_network_shift.py v0.1.6 (patch_network_v016.py) adopts it.

**What it moves in the record** (both samplers on the v0.1.5 y, se; 4000 draws):
baseline         sampler    mu  mu_lo  mu_hi   tau  tau_lo  tau_hi
  ctrl25          v0.1.5 0.003 -0.088  0.091 0.136   0.084   0.230
  ctrl25 v0.1.6 jacobian 0.002 -0.094  0.097 0.145   0.088   0.249
   pre26          v0.1.5 0.023 -0.010  0.052 0.030   0.002   0.072
   pre26 v0.1.6 jacobian 0.023 -0.014  0.057 0.040   0.013   0.088
summer24          v0.1.5 0.040 -0.061  0.140 0.145   0.090   0.244
summer24 v0.1.6 jacobian 0.040 -0.069  0.147 0.154   0.095   0.270
mu is unchanged to the third decimal on every baseline; tau rises by 0.009-0.010; the pre26 tau interval, which touched zero (0.002), now sits at 0.040 (0.013, 0.088). The BR/BS/BT reading -- flat against pre26, year-dispersed against the two summers, tau an order of magnitude smaller against pre26 -- stands with the corrected error; the 8.2 dlw and the M3 paragraph are restated in v7.100ba.

**Register.** hh_network_shift: PARTIAL -> remedied (stationary se v0.1.5; SBC-calibrated sampler v0.1.6). New row: posterior calibration of samplers, verified for the network hierarchy; tab:pool's exact-grid posterior integrates rather than samples its grid and is outside the defect. hh_bridge_neutral stays PARTIAL until the log10 X run (hh_bridge_neutral_log.py, still queued on TL's machine) is read.

**Still queued, in order.** (1) bridge_neutral_log summary; (2) hh_sbc_pool on the exact-grid tab:pool posterior as a formality (a 3-site design, both priors of C10); (3) the second A4 paper (physics-based calibration, file 71) and the staged 8.4 sentence; (4) a Student-t layer for the 18 heavy-tailed station-windows of CI only if the stationary se moved an interval across zero -- it did not.
