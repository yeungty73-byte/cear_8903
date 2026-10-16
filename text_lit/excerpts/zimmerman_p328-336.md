=== p.328 ===
Stream network data
Trout per 100m
N
10 km
FIGURE 12.3
Map of the Salt River network with color-coded trout density.
quasi-stationarity: residual variance decreased, but spatial correlation increased, as one moved upstream.
As noted in the previous subsection, the correlation among responses on a stream network may depend not only on stream distance but also on flow connectedness and/or distances to a common junction. Thus, in contrast to Euclidean geostatistics, one sample semivariogram is insufficient for exploring spatial dependence on a stream network. Instead, no less than three distinct sample semivariograms, each a modification of the Euclidean sample semivariogram, are needed. Collectively, this set of sample semivariograms is called the
Torgegram (Zimmerman & Ver Hoef, 2017). The remainder of this subsection describes the three components of the Torgegram. The R package SSN (Ver Hoef et al., 2014) provides functions for computation and plotting of the first and third of these components.
The first component of the Torgegram is the flow-unconnected stream-distance (FUSD) sample semivariogram, which is computed from only those site-pairs that are flowunconnected and, for such pairs, is a function of stream distance only. It is defined formally as
ˆγF USD(hk) =
2N(Uk)
X
(si,tj)∈Uk

Y (si) −Y (tj)
2
(k = 1, . . . , KU), where Uk = {(si, tj) : d(si, tj) ∈Hk, Ui ∩Uj = ∅}, {Hk : k = 1, . . . , K} is a partition of the stream distances into bins, hk is a representative distance within Uk, N(Uk) is the number of distinct site-pairs in Uk, and KU is the number of stream-distance bins for those site-pairs.
If responses at flow-unconnected sites are uncorrelated, then ˆγF USD(·) is unbiased (apart from a “blurring” effect due to binning similar but unequal total stream distances) for the

=== p.329 ===
Extensions flow-unconnected portion of the semivariogram, which in this case is “flat,” i.e., a constant function. Thus, in this case, a superior estimate of each γ(hk) is given by the weighted overall average
γF USD =
PKU k=1 N(Uk)ˆγF USD(hk)
PKU k=1 N(Uk)
.
On the other hand, if responses at flow-unconnected sites are correlated, then the flowunconnected portion of the semivariogram may be a function not of total stream distance but of the two stream distances from sites within a site-pair to their common junction. In that case ˆγF USD(·) may not be fully relevant, i.e., what it purports to estimate doesn’t exist.
The second component of the Torgegram, like the first, is computed using only those site-pairs that are flow-unconnected, but it is not a function of the stream distance between sites. Rather, it is a function of the two stream distances from each site in the pair to their common junction. This component is called the flow-unconnected distances-to-commonjunction (FUDJ) sample semivariogram. Let {Jk : k = 1, . . . , KJ } be the bins of a partition of the stream distances to common junction that occur among the flow-unconnected sitepairs, let N(Jk, Jl) be the number of such site-pairs for which one site’s distance to common junction lies in Jk and the other’s lies in Jl, and let jk be a representative distance within
Jk. Without loss of generality, assume that jk ≤jl. Then the FUDJ sample semivariogram is
ˆγF UDJ(jk, jl) =
2N(Jk, Jl)
X si∈Jk, tj∈Jl

Y (si) −Y (tj)
2
(k ≤l = 1, . . . , KJ ).
Regardless of whether responses at flow-unconnected sites are correlated or uncorrelated,
ˆγF UDJ(·, ·) is unbiased (apart from blurring) for the flow-unconnected portion of its semivariogram. This is its advantage over ˆγF USD(·), which (as noted previously) is not always fully relevant. However, because ˆγF UDJ(·, ·) is a function of two distances rather than one, it must be displayed in three dimensions (unless contour or gray-scale plotting is used). Hence it is a bit more cumbersome to plot and examine than ˆγF USD(·). Furthermore, due to a reduction in sample sizes within bins, it has greater uncertainty, as each ˆγF UDJ(jk, jl) is generally computed from only a subset of the site-pairs used to compute the corresponding
ˆγF USD(hk).
The third component, the flow-connected stream distance (FCSD) sample semivariogram, is based on stream distance only but differs from the FUSD semivariogram by being computed from site-pairs that are flow-connected rather than flow-unconnected. Thus it is defined as
ˆγF CSD(hk) =
2N(Ck)
X
(si,tj)∈Ck

Y (si) −Y (tj)
2
(k = 1, . . . , KC), where Ck = {(si, tj) : d(si, tj) ∈Hk, Ui ∩Uj̸ = ∅}, hk is a representative distance within
Ck, N(Ck) is the number of distinct site-pairs in Ck, and KC is the number of streamdistance bins for those site-pairs. If Y (·) is pure tail-down, then ˆγF CSD(·) is unbiased (apart from blurring) for the flow-connected portion of its semivariogram. If, however, Y (·) is pure tail-up or a tail-up/tail-down mixture, ˆγF CSD(·) is not fully relevant because in those cases the flow-connected semivariogram is a function of not merely stream distance, but of stream distance and the spatial weights. Furthermore, the FCSD semivariogram does not account for differential flow volumes in the network, which causes it to be biased if the correlation depends on volume. The first of these issues may be circumvented by using

=== p.330 ===
Stream network data only those site-pairs that lie on the same stream segment to compute ˆγF CSD(·). And for the second issue, if the flow volumes or proxies such as watershed areas are known, it may be possible to modify the sample semivariogram to yield an unbiased estimator of an unweighted flow-connected semivariogram. Details on both of these modifications are provided by Zimmerman & Ver Hoef (2017).
Torgegram semivariances may be used to perform formal tests of the Lu-Zimmerman type for assessing whether the spatial dependence is tail-up, tail-down, isotropic, or none of these, as proposed by Zimmerman et al. (2024).
12.2.3
Parametric models for the mean structure
In contrast to the situation for global data, there is not a natural, specialized family of models for the mean structure of spatial network data. Polynomials of upstream distance
(and nonspatial explanatory variables, if any are observed) are commonly used. A “piecewise” polynomial model, in which the polynomials are grafted at junctions in such a way that immediately below a junction the mean is equal to the flow-weighted average of the means on the two segments immediately upstream of the junction, would appear to be a more sensible and flexible alternative, but such models do not appear to have ever been used.
12.2.4
Parametric models for the covariance structure
Although the spatial domain in a sufficiently small neighborhood around any point in a stream network except a junction is one-dimensional, valid covariance functions in R are not necessarily valid on a stream network, as demonstrated by Ver Hoef et al. (2006); additional relevant discussion was given by Curriero (2006). Cressie et al. (2006), Ver Hoef et al. (2006), and Ver Hoef & Peterson (2010) obtained valid geostatistical covariance models for stream network variables by adapting the auto-convolution approach described in Section 6.1 to the unique topology of stream networks. More specifically, they created a Gaussian process
{ϵ(si) : i = 1, . . . , m} on a stream network S with m segments via
ϵ(si) =
Z
S g(x −si; θ) dW(x),
(12.1) where si and tj are locations on S, g(·) is a moving average function on S, and {W(tj) : j =
1, . . . , m} is a Gaussian white noise process on S. They recommended in particular using only unilateral moving average functions, i.e. moving-average functions that are positive in only one direction (either upstream or downstream) and identically equal to zero in the other direction. Such functions contrast with the bilateral moving average functions typically used in Euclidean space, such as the one depicted in Figure 6.1. Consider first a model for which the moving-average function is positive only upstream, or tail-up. Figure
12.4A,B depict one such model along a stream network, evaluated respectively at flowconnected and flow-unconnected sites. Because of the “upstream” construction, the only positive contribution to the integral analogous to (6.5) occurs over that portion of S that lies upstream of the site that is furthest upstream. Thus, Figure 12.4B reveals that the correlation between observations at flow-unconnected sites is zero because the movingaverage functions emanating from such sites do not overlap. In contrast, Figure 12.4A shows that the correlation between observations at flow-connected sites may be positive because the moving average functions emanating from such sites may overlap to some degree. Note that the tail-up moving average function splits at confluences as one moves upstream, and it turns out that the variances of observations at flow-connected sites separated by one

=== p.331 ===
Extensions
















FIGURE 12.4
Tail-up and tail-down models, in combination with flow-connected and flow-unconnected sites on a stream network: A) Tail-up model, flow-connected sites; B) tail-up model, flowunconnected sites; C) tail-down model, flow-connected sites; D) tail-down model, flowunconnected sites.

=== p.332 ===
Stream network data or more confluences will be heterogeneous unless the Gaussian process definition (12.1) is modified in a particular way (see Ver Hoef & Peterson, 2010, Section 2.2). This modification results in downweighting the moving-average function above each junction; common choices for the weights are based upon Shreve’s stream order or the proportion of the flow volume contributed by each immediately upstream tributary. Thus, the family of tail-up covariance functions is given by
CT U(si, tj; {πij}, σ2, θ) =
 πijσ2ρUW (|s −t|; θ) if si and tj are FC, if si and tj are FU.
(12.2)
Here, the πij’s are the specified weights, and ρUW (·), the unweighted flow-connected correlation function, is a valid correlation function on R. If, for example, flow volumes are used to construct the weights, then they are given by πij = Q k∈Bij
√ωk where Bij is the set of segments that lie between the ith and jth (including the jth but excluding the ith) and
ωk is the proportion of flow volume contributed by the kth segment to the junction at its terminus.
For moving-average functions that are positive only in the downstream direction, i.e., tail-down functions, there may be overlap regardless of whether sites are flow-connected or flow-unconnected; see Figure 12.4C,D. Furthermore, because the tail heading downstream does not have to split, there is no need for weighting as there is for tail-up functions. The class of tail-down covariance functions is given by
CT D(si, tj; σ2, θ)
=
σ2ρT D(si, tj; θ)
=
 σ2ρF C(|s −t|; θ) if si and tj are FC,
σ2ρF U(s −qij, t −qij; θ) if si and tj are FU, where ρF C(·) is a valid correlation function on R and ρF U(·) is related to ρF C(·) through its functional dependence on the same moving average function. Thus, the flow-connected portion of a tail-down covariance function is a function of only the stream distance between locations, but the flow-unconnected portion is generally a function of the two stream distances to the common junction.
Table 12.2 lists several tail-up and tail-down correlation models. (It suffices to give correlation, rather than covariance, models because all of the covariance models are variance stationary.) The tail-down exponential model, which is obtained using a unilaterally downstream exponential moving-average function, is noteworthy because it is the only tail-down auto-convolution model that is isotropic (Tang & Zimmerman, 2024). An alternative to the tail-up and tail-down models are two-tailed models, for which the moving average function is bilateral, but not necessarily symmetric about 0. Although they are flexible, two-tailed models are often computationally challenging to fit, so Ver Hoef & Peterson (2010) recommended the use of a mixed linear model with tail-up and tail-down components as a more practical alternative. A model of this last type takes the error at site si to be given by
ϵ(si) = ϵtu(si) + ϵtd(si) + ϵ0(si),
(12.3) where ϵtu(·), ϵtd(·), and ϵ0(·) are (Gaussian) random processes that are uncorrelated with each other and have pure tail-up, pure tail-down, and pure nugget effect covariance functions, respectively. Observations with errors that follow this model have a covariance matrix given by
Σ(θ) = Σ(σ2 tu, σ2 td, σ2
0, ρT tu, ρT td)T = σ2 tuRtu(ρtu) + σ2 tdRtd(ρtd) + σ2
0I,
(12.4) where Rtu(ρtu) is a matrix of autocorrelations among the tail-up components; Rtd(ρtd) is a matrix of autocorrelations among the tail-down components; σ2 tu, σ2 td, and σ2
0 (the nugget

=== p.333 ===
Extensions
TABLE 12.2
Some parametric, quasi-stationary tail-up and tail-down, and isotropic completely monotone, correlation models on stream networks. For the tail-up models, only the unweighted flow-connected portion is displayed; the complete model is given by substitution in (12.2). Throughout, α is a positive correlation decay parameter, and s ≥t without loss of generality.
Name
Functional form
Tail-up linear-with-sill
ρUW (si, tj; α) =
 1 −s−t
α

I (s −t ≤α)
Tail-up spherical
ρUW (si, tj; α) =

1 −3(s−t)
2α
+ (s−t)3
α3

I (s −t ≤α)
Tail-up exponential
ρUW (si, tj; α) = exp(−(s −t)/α)
Tail-up Mariah
ρUW (si, tj; α) =
 1 if s = t, log(1+(s−t)/α)
(s−t)/α if s > t
Tail-down linear-with-sill
ρT D(si, tj; α) =
(  1 −s−t
α

I (s −t ≤α) if FC,

1 −s−qij
α

I (s −qij ≤α) if FU
Tail-down spherical
ρT D(si, tj; α) =












1 −3(s−t)
2α
+ (s−t)3
2α3

I (s −t ≤α) if FC,

1 −3(t−qij)
2α
+ s−qij
2α
 
1 −s−qij
α
2
× I (s −qij ≤α) if FU
Tail-down exponential
ρT D(si, tj; α) = exp(−(s −t)/α)
Tail-down Mariah
ρT D(si, tj; α) =












 if FC and s = t, log(1+(s−t)/α)
(s−t)/α if FC and s > t,
1+(s−qij)/α if FU and s = t, log(1+(s−qij)/α)−log(1+(t−qij)/α)
(s−t)/α if FU and s > t
Isotropic Mat´ern
ρI(si, tj : α, ν) = 21−ν
Γ(ν) (d(si, tj)/α)νKν(d(si, tj)/α),
0 < ν ≤1
Isotropic power exponential
ρI(si, tj; α, ξ) = exp[−(d(si, tj)/α)ξ],
0 < ξ ≤1
Isotropic generalized Cauchy ρI(si, tj; α, ξ, τ) = [1 + (d(si, tj)/α)ξ]−τ/ξ,
0 < ξ ≤1, τ > 0
Isotropic Dagum
ρI(si, tj; α, ξ, τ) = h
1 −

(d(si,tj)/α)ξ
1+(d(si,tj)/α)ξ
iτ/ξ ,
0 < ξ ≤1, 0 < τ ≤1 effect) are variance components; and ρtu and ρtd are vectors of correlation parameters.
An additional error component may be added to (12.3) to account for Euclidean spatial dependence, if any, such as might occur if the response is a water chemistry variable that is affected substantially by the underlying bedrock formations through which the stream flows (Ver Hoef et al., 2019). In that case a corresponding additional variance component and autocorrelation matrix would appear in the covariance matrix given by (12.4).
Another class of valid covariance models on stream networks is the isotropic (in streamdistance) completely monotone class, which may be written as
CI(si, tj; σ2, θ) = σ2ρI(d(si, tj); θ),
(12.5) where ρI(·) belongs to a certain subset of stationary correlation functions on R. Anderes,
Møller, and Rasmussen (2020) established that many isotropic correlation models used in

=== p.334 ===
Stream network data
Euclidean geostatistics are positive definite on a subclass of linear networks with Euclidean edges (which includes braidless stream networks) after restricting the parameter space to that for which the models are completely monotone. (A function f mapping (0, ∞) to [0, ∞) is completely monotone if (−1)kf (k)(x) ≥0 for x > 0 and k = 1, 2, . . ..) For example, a Mat´ern correlation function with smoothness parameter less than or equal to
2 is completely monotone and thus may be used to construct, via (12.5), an isotropic stream-network covariance model. The Mat´ern correlation model and three other isotropic completely monotone correlation models are listed in Table 12.2.
Song & Zimmerman (2021) developed two classes of nonstationary covariance models, called elastic models and spatially varying moving-average models, for geostatistical data on a stream network. An elastic model may be obtained from any positive definite quasistationary model by replacing upstream distances s, t, and qij with sψ, tψ, and qψ ij, where
ψ ∈R and it is assumed that s ≥1, t ≥1, and qij ≥1. The “stretch parameter” ψ deforms the network nonlinearly, so that sites close to the outlet are stretched farther apart relative to sites farther upstream if ψ < 1, and vice versa if ψ > 1. Spatially varying moving-average models are obtained by adapting the auto-convolution approach described in Section 6.4, using a moving-average function whose shape is site-specific.
To date, little attention has been given to the formulation of covariance structures for areal data on stream networks, such as counts of fish over stream reaches. One reference is Liu (2018), who proposed an ICAR model for areal stream network data using precision matrices based on three types of neighbor relationships. Taking a similar approach with a
SAR, CAR, or SMA model, it could be assumed that the spatial weights matrix is of form
C = ρ1W1 + ρ2W2 + ρ3W3, where W1, W2, and W3 are binary adjacency matrices for, respectively, reaches on the same stream segment, reaches on distinct flow-connected segments, and reaches on flowunconnected segments (which are adjacent if and only if they share the same junction). In this formulation, ρ3 = 0 corresponds to a spatial-weights version of pure tail-up dependence, while ρ1 = ρ2 = ρ3 is a spatial-weights version of isotropy.
12.2.5
Inference
Likelihood-based parameter estimation, prediction, and smoothing may be performed in essentially the same way on stream networks as they were on Euclidean domains. The R package SSN (Ver Hoef et al., 2014) provides functions for ML and REML estimation of parameters of various tail-up and tail-down models, including those listed in Table 12.2, and for kriging on stream networks.
The approach to spatial modeling on stream networks we have described thus far is based on mean models that take upstream distance, and covariance models that take stream distance and flow connectedness/unconnectedness, respectively, as their arguments. Prediction associated with this modeling approach has been called network kriging (Okabe & Sugihara, 2012), in reference to its exclusive use of distances within the network. Two alternative approaches that have also been used for prediction on networks are based on mean and covariance models for a geostatistical process on a two-dimensional region containing the watershed of the network. The first of these takes the geostatistical process on that region to be isotropic, with Euclidean distance between sites or catchment area centroids as the argument of the covariance function. This approach, called Euclidean kriging, takes no account of flow direction or flow connectedness within the network. The second alternative conceptualizes stream flow as the integral of the process over catchment areas, with covariances computed by integrating the covariance function of the aforementioned geostatistical

=== p.335 ===
Extensions process over catchments. This approach accounts for the shape of catchments and their nestedness (hence accounting for flow direction and flow-connectedness). Spatial prediction within this last approach is a stream-network version of block kriging from block-level data, and is known as top-kriging (topological kriging). Skoien et al. (2006) and Laaha et al.
(2012) argued that top-kriging will generally outperform Euclidean kriging, as the latter tends to give too much weight according to distance in geographic space and too little weight according to stream topology. Laaha et al. (2012) argued further that top-kriging is also preferable to network kriging, which in their view gives too much weight according to stream topology and too little according to geographic distance. To the authors’ knowledge, no comprehensive empirical comparisons of these methods have been published.
12.2.6
Sampling design
The same broad categories of sampling design methodologies (model-based, probabilitybased, and space-filling) described in Chapter 10 for data on Euclidean domains may be applied to the stream network context, but there are some important differences as a result of the unique topology of stream networks (Dobbie et al., 2008) and the distinct characteristics of tail-up and tail-down models for spatial dependence on streams. These differences may affect the relevance and utility of various sampling designs. For example, for stratified random sampling, Liebetrau (1979) proposed taking stream segments as the sampling units and stratifying not on geography but on stream order (number of upstream tributaries), drainage area, or mean annual flow. A space-filling approach was proposed by Dixon et al.
(1999), with the wrinkle that the maximum subcatchment area (defined as the drainage area of a sampling site minus the drainage area of any other sampling sites farther upstream), rather than maximum intersite distance, was minimized. Som et al. (2014) and Falk et al.
(2014) investigated model-based sampling design for stream networks from frequentist and
(pseudo-)Bayesian perspectives, respectively. Som et al. (2014) found in particular that: (1) for estimating the covariance parameters of tail-up models, the best designs have clusters of sites on flow-unconnected segments; (2) for estimating the covariance parameters of taildown models, the best designs tend to have triadic clusters at stream junctions (one site just downstream of the junction and one on each tributary just above the junction); and (3) for all other inference objectives, the best designs usually have a site on the outlet segment and sites on many headwater segments, with the remaining sites evenly dispersed throughout the remainder of the network. Cost considerations may preclude the use of a design with too many headwater segments, however, as those segments are usually the least accessible.
The findings of Falk et al. (2014) were similar.
12.3
Space-time data
Another domain to which geostatistics and areal data analysis may be extended is the spacetime, or spatio-temporal, domain. In fact, more often than not, data collected over space are also collected over time. Examples include wet sulfate deposition totals measured monthly at U.S. National Weather Service stations or ambient carbon monoxide levels measured hourly at air pollution monitors located throughout a large metropolitan area. Such data can be denoted as Y (S1, t1), Y (S2, t2), . . . , Y (Sn, tn) where S1, . . . , Sn are the data locations
(points or subregions) in Rd for d = 1, 2, or 3 and t1, . . . , tn are the measurement times. The response variable at some of the data locations may be observed at multiple measurement times, or vice versa. Often, the observations are denser in time than they are in space. An

=== p.336 ===
Space-time data especially convenient case occurs when the measurement times are common across locations.
In this case, the data are said to be rectangular and may be re-expressed as
Y (S1, t1), Y (S1, t2), . . . , Y (S1, tnT ),
Y (S2, t1), Y (S2, t2), . . . , Y (S2, tnT ),
...
Y (SnS, t1), Y (SnS, t2), . . . , Y (SnS, tnT ), where nS is the number of data locations and nT is the number of measurement times. Note that the overall sample size, n, is equal to nS × nT in this case. Fitting space-time models is generally easier when the data are rectangular than otherwise. Rectangular data may be regularly spaced in either space or time (or both), but need not be. If they are regular in time, then the data may be viewed as a collection of spatially correlated time series.
12.3.1
Modeling spatio-temporal dependence
For modeling geostatistical spatio-temporal data (observations taken at sites that are essentially points in Euclidean space and time), a Gaussian spatial process may be extended to a Gaussian spatio-temporal process {Y (s, t) : s ∈A ⊂Rd, t ∈T
⊂R}, which is completely characterized by its mean function µ(s, t) = E(Y (s, t)) and covariance function
C((s, t), (s′, t′)) = Cov(Y (s, t), Y (s′, t′)). Just like its spatial counterpart, the covariance function of a spatio-temporal process must be positive definite, i.e., n
X i=1 n
X j=1 aiajC((si, ti), (sj, tj)) ≥0 for all n, all real numbers a1, . . . , an, and all space-time locations (s1, t1), . . . , (sn, tn) ∈
Rd × R. (Similarly, the space-time semivariogram must be conditionally negative definite.)
And once again, some assumptions on the geometric structure of the covariance function are often made to facilitate modeling. One of these is full symmetry, which specifies that C((s, t), (s′, t′)) = C((s, t′), (s′, t)) for all s, s′, t, t′. Others are versions of stationarity and isotropy appropriate for space-time models. A space-time covariance function
C((s, t), (s′, t′)) is said to be spatially stationary if C((s, t), (s′, t′)) = C(s −s′, t, t′) for all s, s′, t, t′, temporally stationary if C((s, t), (s′, t′)) = C(s, s′, t −t′) for all s, s′, t, t′, or stationary if it is both spatially and temporally stationary. Similarly, the function is said to be spatially isotropic if C((s, t), (s′, t′)) = C(∥s−s′∥, t, t′) for all s, s′, t, t′ and temporally symmetric if C((s, t), (s′, t′)) = C(s, s′, |t−t′|) for all s, s′, t, t′. The function may be both spatially isotropic and temporally symmetric, in which case it is also fully symmetric
(the converse is not true). “Fully isotropic” covariance functions, which depend on locations only through p
∥s −s′∥2 + |t −t′|2 are not meaningful in space-time, owing to the different physical scales of time and space. And finally, a stationary space-time covariance function
C(s −s′, t −t′)) is compactly supported if C(s −s′, t −t′) = 0 whenever ∥s −s′∥and
|t −t′| are sufficiently large.
Clearly, any covariance function that is valid in d + 1 spatial dimensions can serve as a spatio-temporal covariance function in A×T . However, as noted above, the units describing spatial position and lag differ from those describing temporal position and lag, so that a function that depends on locations only through a distance metric that weights each dimension equally, such as p
∥s −s′∥2 + |t −t′|2, is inappropriate. Metric spatio-temporal covariance functions deal with this by introducing a parameter that accounts for the different physical scale of time from that of space. Specifically, let C∗(h, u) be a (d + 1)-dimensional

