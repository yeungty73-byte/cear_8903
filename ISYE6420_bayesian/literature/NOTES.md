# ISYE001 reading and acquisition record

Garcia, J. G., Hosseini, B., & Stockie, J. M. (2021). Simultaneous model calibration and source inversion in atmospheric dispersion models. Pure and Applied Geophysics, 178, 757-776. https://doi.org/10.1007/s00024-019-02348-4

Attached 20-page PDF; online 2019, volume 2021. Native full-text graph: 60 nodes, 512 PMI edges, all exported; radius 2.119; phrase coverage 6/7. The selector mostly found abstract/roadmap. Direct reading therefore covered sections 1-4.3 and the sampling/prior discussion on PDF pages 14-17. Section 4.5 remains pending.

Printed p.759 separates emissions from transfer parameters in w=A(theta)q. P.762 assumes Gaussian measurement error and independent prior blocks. Pp.765-766 retain Monin-Obukhov length despite low sensitivity because of its relation to roughness. Sensitivity is not identification. Pp.770-773 show weak information about the wind-profile exponent and source 3/4 posteriors close to their priors, whereas source 1/2 posteriors contract. Broader uncertainty is not a methodological failure.

Transfer: compare prior/posterior learning and parameter tradeoffs. Do not copy their custom sampler, thinning, positivity constraints, monthly deposition likelihood or independent errors into hourly PM2.5 without justification.

Received, do not reacquire: Klein, Lee and Mateu (2026), arXiv:2606.12164; Berrocal, Gelfand and Holland (2010), DOI 10.1214/10-AOAS351. Next read working-likelihood calibration and observation support respectively.

Wish list after inventory deduplication:
1. Vehtari, A., Gelman, A., Simpson, D., Carpenter, B., & Burkner, P.-C. (2021). Rank-normalization, folding, and localization: An improved R-hat for assessing convergence of MCMC (with discussion). Bayesian Analysis, 16(2), 667-718. https://doi.org/10.1214/20-BA1221 . Needed for tail diagnostics and MCSE. Metadata/abstract verified; full methods pending.
2. Talts, S., Betancourt, M., Simpson, D., Vehtari, A., & Gelman, A. (2018; revised 2020). Validating Bayesian inference algorithms with simulation-based calibration. arXiv:1804.06788. https://arxiv.org/abs/1804.06788 . Needed for implementation checks, not certification of the atmospheric model. Metadata/abstract verified; full methods pending.
