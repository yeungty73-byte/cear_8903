# chazal2021_response_R06.txt -- radius 2.172 (edge length 1/PMI), seeds ['sublevel', 'regression', 'stability', 'function'], 15 phrases in radius, 4 paragraphs of 253 (R4b), coverage 15/15

## p.20 para 1 -- hits: sets; distance; theorem

independently of the way it is embedded in M. This general
framework includes the more standard approach consisting
in estimating the support with respect to the Hausdorff
distance by restraining the values of ^X to the compact sets
included in M.
The finite set Xnd{X1, . . . , Xn} is a natural estimator of the
support Xμ. In several contexts discussed in the following, Xn
shows optimal rates of convergence to Xμ with respect to
the Hausdorff distance. For some constants a, b > 0, we say
that μ satisfies the (a, b)-standard assumption if for any x ∈Xμ
and any r > 0,
μ(B(x, r)) ≥min arb, 1

.
(6)
This assumption has been widely used in the literature of set
estimation under the Hausdorff distance (Cuevas and Rodríguez-
Casal, 2004; Singh et al., 2009). Under this assumption, it can be
easily derived that the rate of convergence of dgm(Filt(Xn)) to
dgm(Filt(Xμ)) for the bottleneck metric is upper bounded by
O(log n
n )1/b. More precisely, this rate upper bounds the minimax
rate of convergence over the set of probability measures on the
metric space (M, ρ) satisfying the (a, b)-standard assumption on M.
Theorem 10. Chazal et al. (2014) For some positive constants a
and b, let
Pd μ on M | Xμ is compact and ∀x ∈Xμ, ∀r > 0,

μ(B(x, r)) ≥min 1, arb

}.
Then, it holds
sup
μ∈P
E db dgm Filt Xμ



, dgm Filt Xn
(
)
(
)



 ≤C
log n
n

## p.20 para 2 -- hits: function; stability; regression; level sets; results; sets; defined; distance; persistence homology; theorem

1/b
where the constant C only depends on a and b.
Under additional technical assumptions, the corresponding
lower bound can be shown (up to a logarithmic term) (see Chazal
et al. (2014)). By applying stability results, similar consistency
results can be easily derived under alternative generative models
as soon as a consistent estimator of the support under the
Hausdorff metric is known. For instance, from the results of
the study by Genovese et al. (2012) about Hausdorff support
estimation under additive noise, it can be deduced that the
minimax
convergence
rates
for
the
persistence
diagram
estimation are faster than (log n)−1/2. Moreover, as soon as a
stability result is available for some given representation of
persistence, similar consistency results can be directly derived
from the consistency for persistence diagrams.
Estimation of the Persistent Homology of Functions
Theorem 7 opens the door to the estimation of the persistent
homology of functions defined on Rd, on a submanifold of Rd or,
more generally, on a metric space. The persistent homology
of regression functions has also been studied by Bubenik
et al. (2010). The alternative approach of Bobrowski et al.
(2014), which was based on the inclusion map between nested
pairs of estimated level sets, can be applied with kernel
density
and
regression
kernel
estimators
to
estimate
persistence homology of density functions and regression
FIGURE 13 | (A,B) Two persistence diagrams for two configurations of MBP. (C) MDS configuration for the matrix of bottleneck distances. (D) Persistence diagram
and confidence region for the persistence diagram of an MBP.
Frontiers in Artificial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
20
Chazal and Michel
An Introduction to TDA

## p.21 para 1 -- hits: sublevel; function; stability; level sets; sublevel sets; distance function; results; sets; filtration; point cloud; defined; distance

functions. Another direction of research on this topic
concerns various versions of robust TDA. One solution is
to study the persistent homology of the upper-level sets of
density estimators (Fasy et al., 2014b). A different approach,
more closely related to the distance function, but robust to
noise, consists in studying the persistent homology of the
sublevel sets of the distance to measure defined in Section 4.4
(Chazal et al., 2017).
6.2 Statistic of Persistent Homology
Computed on a Point Cloud
For many applications, in particular when the support of the
point cloud is not drawn on or close to a geometric shape,
persistence diagrams can be quite complex to analyze. In
particular,
many
topological
features
are
closed
to
the
diagonal. Since they correspond to topological structures that
die very soon after they appear in the filtration, these points are
generally considered as noise (see Figure 13 for an illustration).
Confidence regions of persistence diagrams are rigorous answers
to the problem of distinguishing between the signal and the noise
in these representations.
The stability results given in Section 5.7 motivate the use of
the bottleneck distance to define confidence regions. However,
alternative distances in the spirit of Wasserstein distances can be
proposed too. When estimating a persistence diagram dgm with
an estimator 
dgm, we typically look for some value ηα such that
P db 
dgm, dgm) ≥ηα) ≤α,


for α ∈(0, 1). Let Bα be the closed ball of radius α for
the bottleneck distance, centered at 
dgm in the space of
persistence diagrams. Following Fasy et al. (2014b), we can
visualize the signatures of the points belonging to this ball in
various ways. One first option is to center a box of a side length of
2α at each point of the persistence diagram 
dgm. An alternative
solution is to visualize the confidence set by adding a band at
(vertical) distance ηα/2 from the diagonal (the bottleneck distance
being defined for the l∞norm) (see Figure 13 for an illustration).
The points outside the band are then considered as significant
topological features (see Fasy et al. (2014b) for more details).
Several methods have been proposed in the study by Fasy et al.
(2014b) to estimate ηα in different frameworks. These methods
mainly rely on stability results for persistence diagrams;
confidence sets for diagrams can be derived from confidence
sets in the sample space.
Subsampling Approach
This method is based on a confidence region for the support K of
the distribution of the sample in the Hausdorff distance. Let ~Xb be
a subsample of size b drawn from the sample ~Xn, where b   o(n/
logn). Let qb(1 −α) be the quantile of the distribution of
Haus( ~Xb, Xn). Take ^ηαd2^qb(1 −α), where ^qb is an estimation
qb(1 −α) using a standard Monte Carlo procedure. Under a (a, b)
standard assumption and for an n large enough, Fasy et al.
(2014b) showed that
P db dgm(Filt(K)), dgm Filt Xn
(
)
(
)

	 > ^ηα)

≤PHaus K, Xn
(
) > ^ηα ≤α + O b
n

## p.21 para 2 -- hits: function; stability; results; sets; filtration; defined

1/4
.
Bottleneck Bootstrap
The stability results often lead to conservative confidence sets. An
alternative strategy is the bottleneck bootstrap introduced in the study
by Chazal et al. (2016b). We consider the general setting where a
persistence diagram 
dgm is defined from the observation (X1, ... , Xn)
in a metric space. This persistence diagram corresponds to the
estimation of an underlying persistence diagram dgm, which can be
related,forinstance,tothesupportofthemeasure,ortothesublevelsets
of a function related to this distribution (for instance, a density function
when the Xi’s are in Rd). Let (X*
1, ... , X*
n) be a sample from the
empirical measure defined from the observations (X1, ... , Xn). Let also

dgm
* be the persistence diagram derived from this sample. We can then
take for ηα the quantity ^ηα defined by
FIGURE 14 | (A) First three landscapes for zero-homology of the alpha shape filtration defined for a time series of acceleration of Walker A. (B) Variable importances
of the landscape coefficients for the classification of walkers. The first 3,000 coefficients correspond to the three landscapes of dimension 0 and the last 3,000
coefficients to the three landscapes of dimension 1. There are 1,000 coefficients per landscape. Note that the first landscape of dimension 0 is always the same using the
Rips complex (a trivial landscape), and consequently, the corresponding coefficients have a zero-importance value.
Frontiers in Artificial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
21
Chazal and Michel
An Introduction to TDA

