# 2022 Fully nonseparable Gneiting covariance functions for multivariate space–time data.txt -- radius 2.136 (edge length 1/PMI), seeds ['covariance', 'temporal', 'variables'], 6 phrases in radius, 3 paragraphs of 140 (R4b), coverage 6/6

## p.15 para 3 -- hits: variables; temporal; prediction

For variables R and T, Spatial Interpolation is more accurate than Temporal Prediction. For variable H, the situation is reverse, in relation with the fact that the associated MSE is close to that of the trivial prediction. Usually, spatial correlations are higher than one-day-ahead temporal correlations, but for H the spatial correlation are much weaker than for R and T (see Fig. 4). In the
Spatial Interpolation setting, the two models can hardly be distinguished: the validation scores are often equal, and when they are not, they are extremely close.

## p.15 para 4 -- hits: variables; temporal; covariance; temporal covariance; full model; prediction

In the Temporal Prediction setting however, the FULL model clearly outperforms PIT for all variables and for all scores, in accordance with the fact that the FULL model is able to better fit the data in time thanks to the extra parameters in the temporal matrix-valued covariance function.

## p.15 para 5 -- hits: full model; prediction

In this setting, we also computed the standard deviations of the squared and absolute prediction errors for the FULL model (those of the PIT model are very close) and divided them by
√
11310, where 11310 = 13 × 10 × 29 × 3 is the total number of predictions. From this, we see that the
MSE score difference is larger than twice this value for variable R. In addition, the absolute error is smaller with FULL than with PIT for 6151 predictions out of 11310, which represents 54.4% of the predictions. As a matter of comparison, the centered 99% interval of a binomial random variable with probability of success 0.5 and sample size 11310 is [5518, 5792]. The improvement brought by the FULL model as compared to the PIT model can thus be considered as significant.

