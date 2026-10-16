=== p.319 ===
Analysis and Design of Spatial Experiments consider randomized unbalanced designs where treatment 1 is replicated 6 times at the expense of treatments 3 and 4, which are only replicated 3 times, generate
100,000 such designs at random, and compute the average contrast variance of each design. Finally, consider randomized unbalanced designs where treatment 1 is replicated 7 times and treatments 2, 3, and 4 are only replicated 3 times, generate 100,000 such designs at random, and compute the average contrast variance of each design.
(a) Find the best design for each case where treatment 1 is replicated 4, 5, 6, and 7 times. What patterns do you see?
(b) How many times should treatment 1 be replicated to get the best overall design, and how much better is it than a balanced design?

=== p.320 ===
Extensions
Throughout this book, we have presented spatial linear models, and statistical methodology associated with those models, for continuous-scale univariate spatial data in Euclidean domains. In this final chapter, we describe extensions of the models and methodology to five additional types of data: global data (data extending over much of the surface of the earth), data on stream networks, space-time data, multivariate spatial data, and discrete
(binary or count) spatial data. Objectives for the analysis of data of these additional types are very much like those for univariate spatial data in Euclidean domains: to characterize the spatial (and spatio-temporal) dependence of the variable(s) of interest, to estimate the effects of various explanatory variables on the variable(s), and to predict the variable(s) at unsampled locations (and times). The models and methodologies used to address these objectives, though they are similar to those used for univariate Euclidean data, have some unique and interesting features. However, our treatment of these topics is rather superficial compared to the rest of the book, and no examples or exercises are provided. Many of the topics we cover are active areas of research and will likely remain so in the foreseeable future.
12.1
Global data
Some important environmental, geophysical, and climate science datasets are global in extent, or nearly so. Examples include global land surface temperatures measured by thermometers at weather stations, global sea surface temperatures measured remotely by satellite on a grid of latitudes and longitudes, and “data” produced as output of various global climate models. Such data occur at spatial locations on the Earth’s surface, whose coordinates may be represented in a spherical coordinate system by (R, L, ℓ)=(radius, latitude, longitude), where the origin is at the Earth’s center, R is the average radius of the Earth
(≈6371 km), 0 ≤L ≤π, and −π < ℓ≤π. Although the coordinates may be projected in various ways to a planar region, any such projection distorts at least some of the distances between data locations and disrupts their longitudinal periodicity by moving some sites that are very close to one another on the sphere to opposite sides of the region. These distortions and disruptions may induce spurious anisotropy (since the distances corresponding to one degree of latitude and one degree of longitude are unequal except at the equator) and spurious nonstationarity (since the distance corresponding to one degree of longitude depends strongly on latitude, and some sites that are very close to each other on the sphere may be quite distant in the planar region). Thus, satisfactory spatial modeling of global data generally requires the use of a geostatistical (or areal) process indexed by points (or regions) on a sphere rather than in Euclidean space, with a well-defined distance metric on the sphere (in the geostatistical case).
DOI: 10.1201/9780429060878-12

=== p.321 ===
Extensions
FIGURE 12.1
Two points on the surface of a sphere and two distances between them. The length of the solid red curve connecting the points is the great circle distance, and the length of the solid black line segment between them is the chordal distance.
Figure 12.1 displays a sphere representing the Earth, where s = (L, ℓ) and s′ = (L′, ℓ′) are two points on the surface of the Earth and we have assumed that the Earth’s average radius has been rescaled to equal 1.0. The shortest distance between s and s′ along the surface of the sphere is called the great-circle distance (or spherical or geodesic distance) and is given by gcd(s, s′) = arccos(sin L sin L′ + cos L cos L′ cos(ℓ′ −ℓ)).
A different distance metric, the chordal distance, is the Euclidean distance (in R3) between s and s′ and is related to the great-circle distance via chd(s, s′) = 2 sin(gcd(s, s′)/2). Both distances are depicted in Figure 12.1. Note that two points that are the same great-circle distance apart are also the same chordal distance apart, and vice versa.
12.1.1
Spatially structured dependence
Let S2 denote the surface of the unit sphere representing the Earth, and let {Y (s) : s ∈S2} be a Gaussian process on S2 with mean function µ(s) and covariance function C(s, s′).
Models for the mean and covariance structures of data taken on the sphere, like those for data taken on a Euclidean domain, must have some type of spatial structure if they are to be successfully estimated. The analog of Euclidean stationarity for a sphere is homogeneity
(sometimes also called spherical stationarity). A process on S2 is said to be homogeneous if its mean and covariance functions are invariant to all rotations of the sphere (Jones, 1963).
Thus, Y (·) is homogeneous if and only if its mean is constant and its covariance function is
(geodesically) isotropic, meaning that
C(s, s′) = ψ(gcd(s, s′)) for all s, s′ ∈S2 for some function ψ mapping [0, π] to R. The requirement that the covariance function depends only on great-circle distance may be replaced with the equivalent requirement that the covariance function depends only on chordal distance.
An assumption of homogeneity is unrealistic for most global data. In fact, the mean and covariance functions of many global datasets appear to depend strongly on latitude. A more realistic assumption is that of axial symmetry. A (Gaussian) process on the sphere is

=== p.322 ===
Global data axially symmetric if its mean and covariance function are invariant to rotations about the sphere’s rotational axis, i.e., if the mean is a function of latitude only and
C(s, s′) = K(L, L′, ℓ−ℓ′) for some function K mapping [0, π)2 × [−2π, 2π) to R (Jones, 1963), where the subtraction of longitudes is performed modulo 2π. Furthermore, an axially symmetric process is longitudinally reversible if its covariance function depends on the longitudinal lag ℓ−ℓ′ through only its magnitude, not its sign (Stein, 2007). This property is somewhat analogous to quadrant symmetry for a covariance function in Euclidean space (as it was defined in
Section 2.2.2).
Two additional properties of spatial dependence on the sphere are completely analogous to properties of Euclidean spatial dependence. These are separability and additivity of latitude and longitude, defined by the requirements that
C(L, L′, ℓ, ℓ′) = C1(L, L′)C2(ℓ, ℓ′) and
C(L, L′, ℓ, ℓ′) = C1(L, L′) + C2(ℓ, ℓ′), respectively, for some functions C1(·) mapping [0, π]2 to R and C2(·) mapping (−π, π]2 to
R.
As in Euclidean geostatistics, some of the aforementioned types of spatial structure may provide opportunities to reduce the computational burden of model-fitting and other inference procedures for global data. For example, Jun & Stein (2008) showed that axial symmetry, in conjunction with gridded data on the sphere, confers a block-circulant structure upon the covariance matrix that can be exploited using the Discrete Fourier Transform to greatly speed up computations associated with likelihood-based estimation. Also as in
Euclidean geostatistics, parallel definitions of spatially structured dependence may be given in terms of the semivariogram of the process rather than the covariance function; see Huang et al. (2011).
12.1.2
Exploratory spatial data analysis
The same tools used for ESDA of Euclidean data may be applied to global data, but with some differences due to the different topology of a sphere. For example, choropleth maps and bubble plots covering the entire Earth cannot be shown in a static two-dimensional plot.
They must either be shown separately, in static plots for each of two hemispheres (e.g., eastern and western, or northern and southern), or displayed dynamically as the sphere rotates about its axis. A number of plots may be constructed for the specific purpose of investigating whether axial symmetry or isotropy are plausible assumptions. Side-by-side boxplots of the response, with one boxplot for each of many latitude or longitude bands, can reveal systematic latitudinal or longitudinal trends in the response or its variance. Stein
(2007) constructed such a plot for global Total Ozone Mapping Spectrometer (TOMS) data, which showed a strong increase in ozone with increasing latitude in the northern hemisphere.
The same type of plot was also constructed for residuals of those data from a fitted mean function, which showed that the fitted mean effectively removed the trend. For a different
TOMS dataset, Jun & Stein (2008) plotted site-specific standard deviations (computed in this case from observations taken at multiple times) versus longitude, and also versus latitude, and found that they depended strongly on latitude but not so much on longitude.
Because the first two moments of global data are so often affected by latitude, a single sample semivariogram based on all of the data is of little use. Instead, several sample semivariograms should be computed, one for each of several latitudinal bands, with lags defined

=== p.323 ===
Extensions in terms of great circle distance. Stein (2007) displayed latitude-specific directional sample semivariograms for his TOMS data at five different latitudes, which revealed substantial latitudinal variation in the nature and strength of the spatial dependence and the implausibility of longitudinal reversibility. For those semivariograms, the first site in a site-pair was located within one of five one-degree latitude bands, while the second was within a spherically rectangular subregion of dimensions one degree latitude by one degree longitude, lagged no more than 9 degrees latitude and 20 degrees longitude from the first site.
The sample semivariances were smoothed and plotted as a contour plot in two dimensions after projecting the lags onto a plane. In a similar vein, Jun & Stein (2008) computed latitude-specific lag-one semivariances in several directions. The semivariances showed that the spatial dependence was neither homogeneous nor longitudinally reversible, but possibly axially symmetric.
A formal diagnostic test for isotropy on the sphere was proposed by Sahoo et al. (2019);
however, it requires spatiotemporal data rather than mere spatial data. Tests for axial symmetry or other spatially structured properties of the covariance structure of data on the sphere do not yet appear to be available.
12.1.3
Parametric models for the mean structure
Owing to the periodic nature of longitude, a polynomial mean function is generally not appropriate for data on S2. An exception occurs when all of the data locations lie within a thin longitudinal band, in which case the longitudes may perhaps be ignored and a polynomial in latitude only may be useful. The natural family of models for the mean function on a sphere is based on spherical harmonics. These are functions {Y m k (L, ℓ)} that are orthogonal (when integrated over S2) and complete (so that any continuous function on S2 may be approximated arbitrarily well by a linear combination of sufficiently many of them).
Specifically,
Y m k (L, ℓ) ∝
 P m k (cos L) cos(mℓ) for m = 0, 1, . . . , k,
P −m k
(cos L) sin(mℓ) for m = −k, −k + 1, . . . , −1, where P m k (·) is the mth associated Legendre function of degree k (Kupper, 1972). (See, e.g., http://en.citizendium.org/wiki/Spherical harmonics/Catalogs for a list of the spherical harmonics up to order 4, and see http://en.citizendium.org/wiki/Spherical harmonics for a picture of some of them.) The mean function in the spatial linear model is then
µ(L, ℓ) =
K
X k=0 k
X m=−k
βkmY m k (L, ℓ), which has (K + 1)2 regressors. Practitioners using this mean function have usually taken
K to be quite large, resulting in dozens of regressors: Jeong & Jun (2015) took K = 6,
Stein (2007) used 78 of the regressors available when K = 12, and Jun & Stein (2008) and
Jeong et al. (2017) used all available regressors when K = 12. To actually fit this mean function by ordinary least squares using R, the sphericalHarmonics function within the rcosmo package can be used to obtain the spherical harmonics at specified points from their three-dimensional Cartesian coordinates, after which those regressors may be supplied in standard fashion to the lm function.
12.1.4
Parametric models for the covariance structure
Recall that for a function to be a covariance function of a geostatistical process, it must be positive definite on the spatial domain of the process. It turns out that a function that is

=== p.324 ===
Global data
TABLE 12.1
Some parametric, geodesically isotropic correlation models on the sphere. Here (x)+ equals x if x > 0, and equals 0 otherwise.
Name
Functional form
Parameter space
Powered exponential
ρ(s; α, ξ) = exp[−( s
α)ξ]
α > 0, 0 < ξ ≤1
Mat´ern
ρ(s; α, ν) = 21−ν
Γ(ν) ( s
α)νKν( s
α)
α > 0, 0 < ν ≤1
Generalized Cauchy
ρ(s; α, τ, ξ) = (1 + ( s
α)ξ)−τ/ξ
α > 0, τ > 0, 0 < ξ ≤1
Dagum
ρ(s; α, τ, ξ) = 1 −[( s
α)ξ/(1 + s
α)ξ]τ/ξ
α > 0, 0 < ξ ≤1,
0 < τ < ξ
Poisson
ρ(s; λ) = exp[λ(cos s −1)]
λ > 0
Negative binomial
ρ(s; δ, τ) =

1−δ
1−δ cos s
τ
0 < δ < 1, τ > 0
Multiquadric
ρ(s; p, τ) =

(1−p)2
1+p2−2p cos s
τ
0 < p < 1, τ > 0
Sine power
ρ(s; ξ) = 1 −2−ξ(1 −cos s)ξ/2
0 < ξ ≤2
Spherical
ρ(s; α) = (1 + s
2α)(1 −s
α)2
+
α > 0
Askey
ρ(s; α, τ) = (1 −s
α)τ
+
α > 0, τ ≥2
C2-Wendland
ρ(s; α, τ) = (1 + τ s
α)(1 −s
α)τ
+
0 < α ≤π, τ ≥4
C4-Wendland
ρ(s; α, τ) = (1 + τ s
α + τ 2−1 s2
α2 )(1 −s
α)τ
+
0 < α ≤π, τ ≥6
Legendre-Mat´ern
ρ(s; α, ν) = P∞ k=0
(α2+k2)ν+1/2 Pk(cos s)
α > 0, ν > 0
Circular Mat´ern
ρ(s; α, ν) =
2π
P∞ k=−∞ cos s
(α2+k2)ν+1/2
α > 0, ν > 0 positive definite in R3 (using Euclidean distance) is not necessarily positive definite on S2
(using great circle distance). A real continuous function C(s) is a valid isotropic covariance function on S2 if and only if it is of the form
C(s) =
∞
X k=0 bkPk(cos s) for s ∈[0, π), where bk ≥0, P∞ k=0 bk < ∞, and Pk(·) are the Legendre polynomials (Schoenberg, 1942;
Gneiting, 2013). Using this characterization, it can be shown that some isotropic covariance functions in R3 are not valid on the sphere for any values of their parameters. For example, the wave, Gaussian, and (generalized) Cauchy models listed in Table 6.2 are not valid on
S2 (Huang et al., 2011). Some other isotropic covariance functions on R3 are valid on S2 only over a portion of the parameter space for which they are valid in R3. Examples of such functions include the powered exponential and Mat´ern covariance functions. However, some isotropic covariance functions in R3 are valid on S2 over their entire parameter space. For example, every compactly supported covariance function on R3 is valid on S2 (Gneiting,
2013). Thus, the spherical, cubic, and penta models from Table 6.1 are valid on the sphere.
Table 12.1 lists several parametric correlation functions on S2 and the parameter spaces over which they are valid, which are compiled from Huang et al. (2011) and Gneiting (2013), among other sources.
Recall that the Mat´ern covariance function has the flexibility to model data in a Euclidean space with a wide range of smoothnesses and is therefore very useful in that context.
The nonpositive definiteness of the Mat´ern covariance function on the sphere for all values of the smoothness parameter greater than 1
2, however, severely limits its usefulness for modeling global data. In fact, none of the models described so far in this section allow the underlying process to be mean-square differentiable. Numerous attempts have been made to construct covariance functions in S2 that are “Mat´ern-like” in the sense that they allow

=== p.325 ===
Extensions for a wide range of smoothnesses. Jeong & Jun (2015) obtained such a covariance function by integrating a process having Mat´ern covariance function with smoothness parameter less than or equal to 1
2 over small neighborhoods on the surface of the sphere. Guinness
& Fuentes (2016) introduced several Mat´ern-like covariance functions, of which two, the
Legendre-Mat´ern and circular Mat´ern, are listed in Table 12.1. Alegr´ıa et al. (2021) introduced another family of Mat´ern-like functions they called the F-family. In general, these last three types of functions, like the Mat´ern function itself, do not have closed form expressions, so in practice the infinite sums must be truncated, resulting in functions that are no longer guaranteed to be positive definite. However, similar to what occurs with the Mat´ern function in a Euclidean domain, when the smoothness parameters of the circular Mat´ern function and F-family are half-integers, closed-form expressions for the functions exist.
A completely different approach to the modeling of smooth global data, suggested first by Yadrenko (1983), is to regard the data locations as points in R3 and use a Mat´ern covariance function with chordal (Euclidean) distance, rather than great circle distance, as the function’s argument. Modeling the covariance using chordal distance may not be as reasonable scientifically as using great circle distance and may result in physically unrealistic distortions when the great circle distance is large, but it has the advantage of providing practitioners with a panoply of familiar covariance functions (not merely the Mat´ern) for which software for implementation is widely available.
This subsection has focused entirely on covariances of geostatistical, not areal, models for data on a sphere. This is because the response variable in most, if not all, global datasets to which a spatial linear model has been fitted is observed on very small areas that can effectively be regarded as points. However, if each datum was observed on a comparatively large subregion of the globe, the neighbor relationships among those subregions could be used to formulate spatial weights matrices for use within SAR, CAR, and SMA models in exactly the same fashion as in Euclidean domains. Interestingly, if the subregions comprised a complete partition of the sphere’s surface, there would be no edge effects, with the result that the marginal variances under those models might be more homogeneous than they are within a Euclidean context.
12.1.5
Inference and design
Once a suitable model has been formulated, parameter estimation and kriging may proceed on the sphere exactly as they do in a Euclidean space. The R packages GpGp and
RandomFields have functions for accomplishing this; the latter package, in particular, can estimate an impressive variety of covariance functions on the sphere.
As for design, the design criteria described previously for Euclidean geostatistics may be used within the global context as well, and lead to qualitatively similar designs: space-filling designs for good prediction with known covariance parameters, clustered designs for good estimation of covariance parameters, and hybrid designs for good prediction with unknown covariance parameters.
12.2
Stream network data
Rivers and streams are an important environmental resource. Accordingly, some environmental investigations involve the collection of data in or along a stream. The data could consist, for example, of water quality measurements (nitrate level, biological oxygen demand, etc.) taken at discrete points (essentially) on the stream, or counts of fish over

=== p.326 ===
Stream network data stream reaches. If the data locations are sufficient in geographic extent, they may lie along not merely a single main stream channel (which, though curved on the landscape, could be mapped to a one-dimensional spatial domain), but along a main channel and several of its tributaries (which cannot be so mapped). That is, the data locations lie on a stream network.
Although the network may be conceptualized as lying within two-dimensional space, it may not be sensible to use Euclidean two-dimensional spatial models for many stream variables, since such variables, whether they flow passively (nitrates) or swim under their own power
(fish), can only move within the network. In fact, two locations very close together in space could be quite far apart within the network. It seems that spatial linear modeling in this situation calls for a completely different class of models tailored specifically for data on a stream network.
A stream network may be viewed mathematically as a particular type of linear network
(or graph) with Euclidean edges (Anderes et al., 2020), for which nodes are defined by stream junctions and edges by stream segments between junctions. Furthermore, in this case the graph is directed, with directions of the edges defined by the direction of streamflow
(Ver Hoef et al., 2006). If we assume that the stream segments in the portion of the network of interest split only as one moves upstream, not downstream (e.g., the stream is not braided and there is no delta), then there will be a single most downstream point, the “outlet,” whose spatial coordinate may be set to 0. Any point in the network can be connected by a continuous curve through the network to the outlet, and the length of that curve is called the “upstream distance” of that point. To uniquely define individual points and keep track of their upstream distances, each point may be denoted by si ≡sRi, where Ri (i = 1, . . . , m) represents the ith segment (according to an arbitrary labeling system) on which the point lies, and s is its upstream distance. Note that two points on the network may be distinct, yet have the same upstream distance. The stream distance between points si and tj is the shortest distance between them through the network, and is denoted by d(si, tj).
For each si, let Ui denote the set of stream segments that lie upstream of si, including the ith segment. Points si and tj are said to be flow-unconnected (which we sometimes abbreviate as FU) if Ui ∩Uj = ∅, and are flow-connected (which we sometimes abbreviate as FC) otherwise. If locations si and tj are flow-connected, then d(si, tj) = |si−tj|; see Figure
12.2A. If, alternatively, si and tj are flow-unconnected, then d(si, tj) = (si −qij)+(tj −qij), where qij is the upstream distance of the “common junction” of segments i and j, i.e., the junction where flows from segments i and j first combine; see Figure 12.2B.
12.2.1
Spatially structured dependence
Due to the hierarchical branching structure and directional flow within a stream network, somewhat different types of structured spatial dependence than those described previously for data on Euclidean domains are relevant. Within a given stream segment, the network is one-dimensional and the concept of stationarity, i.e., constancy of variance and correlations that depend only on stream distance, makes sense. For observations on different segments, however, it is plausible that the correlations could depend on whether the segments are flowconnected or flow-unconnected. In fact, for such variables as point-source pollutants, which flow passively downstream, it is quite possible for observations on flow-connected segments to be strongly correlated while observations on flow-unconnected segments are completely uncorrelated. This type of structured dependence is called tail-up dependence, for reasons that will become clear in Section 12.2.4. If, in addition to the absence of correlation between flow-unconnected observations, the correlation between flow-connected observations is a function of stream distance only and the variance is constant throughout the network, we say that the tail-up dependence is quasi-stationary. If, alternatively, the correlation between observations at sites on flow-unconnected segments is a function of the two stream

=== p.327 ===
Extensions
Flow tj si
Stream distance = si −tj
A
Flow tj si qij
Stream distance = (si −qij) +(tj −qij)
B
FIGURE 12.2
A) Flow-connected sites, and B) flow-unconnected sites, on a stream network, and the definition of stream distance between sites of each type.
distances from those sites to their common junction, while that between flow-connected observations is a function of stream distance only, and again the variance is constant, we say that the dependence is tail-down. This type of dependence might be more realistic for such variables as counts of fish, since fish can move both upstream and downstream. A special case of tail-down dependence is isotropy, for which the dependence is a function of stream distance only, regardless of flow-connectedness.
12.2.2
Exploratory spatial data analysis
Many of the same ESDA tools used for data on Euclidean domains are easily adapted for use with stream network data. For example, a common tool for visualizing the data’s largescale variation is a map of the stream network with color-coded circles superimposed at each data location, the color representing an ordinal scale for the response. Figure 12.3 shows such a map for trout density data from the Salt River network in Wyoming, USA. Because upstream distance often affects the response, a simple two-dimensional scatterplot of the response versus upstream distance may also be helpful. Outliers may be detected using nearest-neighbor scatterplots, but due to the possibility of tail-up dependence, it may be prudent to construct such plots separately for flow-connected and flow-unconnected sites.
To investigate whether the residual variance is relatively constant over the network, the residuals from an ordinary least squares regression of the response on upstream distance, and possibly other explanatory variables of interest, may be plotted against upstream distance. A simple diagnostic for assessing the stationarity of the dependence is a series of three nearest-neighbor scatterplots based on data in the headwaters, near the outlet, and in-between. Together, these last two types of plots can determine whether quasi-stationarity is a plausible assumption for the data. Song & Zimmerman (2021) constructed such plots for the Salt River network trout density data and found substantial evidence against

