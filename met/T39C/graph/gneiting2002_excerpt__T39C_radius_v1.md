# gneiting2002_excerpt.txt -- radius 2.137 (edge length 1/PMI), seeds ['covariance', 'stationarity', 'space-time interaction'], 4 phrases in radius, 3 paragraphs of 9 (R4b), coverage 4/4

## p.2 para 3 -- hits: stationarity; assumption

The assumption of stationarity in space and time needs to be assessed from case to case. Guttorp, Meiring, and Sampson dispute the assumption of temporal stationarity for the ozone-level data. Spatial nonstationarity can often be dealt with by the space deformation approach.

## p.2 para 4 -- hits: covariance

This points at a fundamental requirement for any covariance function: the double sum must be nonnegative. The property is called positive definiteness, and it is a necessary and sufficient condition for a covariance function.

## p.3 para 1 -- hits: covariance; space-time interaction; assumption

Functions of this type do not allow for space-time interaction. Let phi be any completely monotone function and let psi be any positive function with a completely monotone derivative. Then C(h;u) = sigma^2 psi(|u|^2)^(-d/2) phi(||h||^2 / psi(|u|^2)) is a valid space-time covariance function. The smoothness parameters alpha and gamma take values in (0,1], and sigma^2 is the variance of the spatiotemporal process.
We develop a correlation model which derives from a nugget effect and depends on a readily interpretable space-time interaction parameter beta in [0,1]. The case beta = 0 corresponds to a separable model, in which the spatial correlations at different temporal lags u are proportional to each other. As beta increases, space-time interaction strengthens, and the spatial correlations at nonzero temporal lags fall off less and less rapidly. The weighted least squares estimate 0.61 for the Irish wind data falls well into the nonseparable range.
The assumption of full symmetry is often violated when environmental, atmospheric, or oceanographic data are influenced by dynamic processes such as prevailing winds or ocean currents. In this type of situation, physically meaningful covariance models derive from the general idea of a Lagrangian reference frame, which can be thought of as being attached to and moving with the center of an air or water mass.

