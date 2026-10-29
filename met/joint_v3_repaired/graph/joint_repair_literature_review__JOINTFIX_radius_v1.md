# joint_repair_literature_review.txt -- radius 1.394 (edge length 1/PMI), seeds ['posterior', 'latent', 'predictive', 'model'], 4 phrases in radius, 3 paragraphs of 9 (R4b), coverage 4/4

## p.1 para 6 -- hits: predictive; model; posterior

## Algorithmic verification
Source:Stan User's Guide,Simulation-Based Calibration Checking;src/stan-users-guide/simulation-based-calibration.qmd.
URL:https://github.com/stan-dev/docs/blob/HEAD/src/stan-users-guide/simulation-based-calibration.qmd
Retrieved Git blob:963dadc58ff2eacf9f78010af3bf55a94ef6d835.
Inspected in the preceding turn:simulate from the prior and likelihood,then assess the inference algorithm;distinguish sampler checks from empirical model adequacy.
Implemented now:conditional Gaussian posterior oracle,Matheron residual-moment tests,paired-state retention,transform round trips and predictive-mixture checks. These are component tests,NOT full sampler SBC. Primary targets cited by the guide include Talts and colleagues(2018) and Modrak and colleagues(2023);their full primary texts have not been examined in this turn.

## p.1 para 7 -- hits: latent; predictive; model; posterior

## Dynamic residual expansion
Source:Stan User's Guide,Time-Series Models;src/stan-users-guide/time-series.qmd.
URL:https://github.com/stan-dev/docs/blob/HEAD/src/stan-users-guide/time-series.qmd
Retrieved Git blob:8d2d18b1ccfeb51a6ffc38e6b31260c4b96a216b.
Inspected:autoregression,conditional heteroscedasticity,latent stochastic volatility,and hidden Markov representations.
Consequence:register a separate shared-episode or time-varying residual-scale candidate only after the corrected M0 residual/predictive diagnostics. It is NOT implemented or claimed fitted here. Irregular observation days require calendar-time transitions;do not treat the next observed row as the next day. The posterior omega probabilities saved by M0 support that diagnosis. The cited Kim,Shephard and Chib(1998) work is a primary expansion target,not a newly verified air-pollution mechanism.

## p.1 para 8 -- hits: model

## Input construction repair
The existing hh_l1_classes.build multiplies daily mean kernels by daily counts and sums routes. The new explicit HM80 adapter uses already-computed means of hourly products and fits one route at a time. Both geometry variants use the same rows and split;the covariance uses the stored instrument locations in both. NO2 remains a site-assigned satellite-column series,and point covariance is not an areal observation model. The outcome is the HM80 daily site-minus-background series. These input changes mean the new fit is not a numerical reproduction of the legacy summed-route fit.

