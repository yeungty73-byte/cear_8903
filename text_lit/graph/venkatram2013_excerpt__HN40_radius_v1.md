# venkatram2013_excerpt.txt -- radius 1.116 (edge length 1/PMI), seeds ['low wind', 'meander', 'effective velocity', 'sigma_v', 'friction velocity', 'monin-obukhov length', 'stable conditions', 'plume spread'], 8 phrases in radius, 6 paragraphs of 18 (R4b), coverage 8/8

## p.846 para 2 -- hits: plume spread

Historically, plume spread was based on the Prairie Grass study (Barad, 1958). The Idaho Falls (Finn et al., 2010) dataset indicates need for spread reformulation. Spread equations are reformulated from eddy diffusivity and mass conservation. New plume spread formulations are evaluated with new and historical datasets. Model results are improved with the new surface plume spread formulations.

## p.846 para 3 -- hits: monin-obukhov length; friction velocity; plume spread

Recent concerns about effects of automobile emissions on the health of people living close to roads have motivated an examination of models to estimate dispersion in the surface boundary layer. During the development of a new line source dispersion model, RLINE (Snyder et al., 2013), analysis of data from a tracer field study led to a re-examination of near-surface dispersion resulting in new formulations for horizontal and vertical plume spread. The equations for vertical spread use the solution of the two-dimensional diffusion equation, in which the eddy diffusivity, based on surface layer similarity, is a function of surface micrometeorological variables such as surface friction velocity and Monin-Obukhov length. The horizontal plume spread equations are based on Eckman's (1994) suggestion that plume spread is governed by horizontal turbulent velocity fluctuations and the vertical variation of the wind speed at mean plume height. One of the major conclusions of this study is that the plume spreads as well as the wind speed used to estimate concentrations in a dispersion model form a set of coupled variables.

## p.847 para 2 -- hits: sigma_v; monin-obukhov length; friction velocity

The vertical spread of a surface release is estimated from sigma_z = sqrt(2/pi) (u_* x / U) (1 + 0.7 x/L)^(-1/3) for L > 0 and sigma_z = sqrt(2/pi) (u_* x / U) (1 + 0.0006 (x/L)^2)^(1/2) for L < 0, where L is the Monin-Obukhov length, Q_0 is the surface kinematic heat flux, u_* is the surface friction velocity. The horizontal spread of the plume is a purely empirical equation that fits the data from Prairie Grass: sigma_y = sigma_v x / U (1 + 78 X)^(-0.3), where sigma_v is the standard deviation of the horizontal velocity fluctuations and z_i is the mixed layer height.

## p.847 para 3 -- hits: low wind; meander; plume spread

Under low wind speeds, horizontal meandering of the wind spreads the plume over large azimuth angles, which might lead to concentrations upwind relative to the vector averaged wind direction. We account for meandering by adopting the approach in AERMOD which assumes that when the mean wind speed is close to zero, the horizontal plume spread covers 360 degrees. Then, the concentration is taken to be a weighted average of concentrations of two possible states: a random spread state, and a plume state. In the random spread state, the release is allowed to spread radially in all horizontal directions.

## p.847 para 4 -- hits: effective velocity; meander; sigma_v

The plume is transported at an effective velocity given by U_e = (2 sigma_v^2 + U(z)^2)^(1/2), where U(z) is the wind speed evaluated at the mean plume height. Note that the effective velocity is non-zero even when the mean velocity is zero. The minimum value of the effective velocity is sqrt(2) sigma_v. The weight for the random component is f_r = 2 sigma_v^2 / U_e^2. This ensures that the weight for the random component goes to unity when the mean wind approaches zero. The success of this meandering correction depends on measurements of sigma_v, which presumably reflect meandering when the wind speed is close to zero.

## p.854 para 1 -- hits: stable conditions; sigma_v; meander; plume spread

For the horizontal dispersion formulation, we used the Prairie Grass data to determine the coefficients: c = 1.6 for all conditions and d = 2.5 for stable conditions and d = 1 for convective conditions. Overall, these new horizontal dispersion formulations produce geometric mean values near unity for all stabilities and nearly all of the estimated sigma_y values are within a factor of two of the observed values.
The constants that provide the best fit for the vertical spread are sigma_z = 0.57 (u_*/U_e) x (1 + 3 (u_*/U_e)(x/L)^(2/3))^(-1) for L > 0 and sigma_z = 0.57 (u_*/U_e) x (1 + 1.5 (u_*/U_e) x/|L|) for L < 0; and for the horizontal spread sigma_y = 1.6 (sigma_v/u_*) sigma_z (1 + 2.5 sigma_z/L) for L > 0 and sigma_y = 1.6 (sigma_v/u_*) sigma_z (1 + sigma_z/|L|)^(-1/2) for L < 0.
The new formulations for plume spreads yield concentration estimates that compare better with observed values at Prairie Grass than those based on the earlier equations. These biases are reduced substantially at Idaho Falls. However, concentrations are still underestimated particularly for the very stable cases. This underestimation is substantially reduced if RLINE is run without the meander algorithm, which suggests that the treatment of wind meander might require modification.

