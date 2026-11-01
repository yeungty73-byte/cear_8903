# chazal2021_R08_execution.txt -- radius 1.979 (edge length 1/PMI), seeds ['bootstrap', 'confidence', 'regression', 'stability'], 12 phrases in radius, 5 paragraphs of 253 (R4b), coverage 12/12

## p.20 para 1 -- hits: bottleneck; sets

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

## p.20 para 2 -- hits: confidence; stability; regression; level sets; stability results; bottleneck; results; sets; bottleneck distance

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

## p.22 para 1 -- hits: bootstrap; bottleneck; sets

P db 
dgm
p, 
dgm) > ^ηα | X1, . . . , Xn)   α.


(7)
Note that ^ηα can be easily estimated using Monte Carlo
procedures. It has been shown in the study by Chazal et al.
(2016b) that the bottleneck bootstrap is valid when computing
the sublevel sets of a density estimator.

## p.22 para 2 -- hits: confidence; bootstrap; stability; stability properties; betti numbers

Bootstrapping Persistent Betti Numbers
As already mentioned, confidence regions based on stability
properties
of
persistence
may
lead
to
very
conservative
confidence regions. Based on the concepts of stabilizing
statistics Penrose and Yukich (2001), asymptotic normality for
persistent Betti numbers has been shown recently by Krebs and
Polonik (2019) and Roycraft et al. (2020) under very mild
conditions on the filtration and the distribution of the sample
cloud. In addition, bootstrap procedures are also shown to be
valid in this framework. More precisely, a smoothed bootstrap
procedure together with a convenient rescaling of the point cloud
seems to be a promising approach for boostrapping TDA features
from point cloud data.

## p.22 para 3 -- hits: confidence

6.3 Statistic for a Family of Persistent
Diagrams or Other Representations
Up to now in this section, we were only considering statistics
based on one single observed persistence diagram. We now
consider
a
new
framework
where
several
persistence
diagrams (or other representations) are available, and we
are interested in providing the central tendency, confidence
regions, and hypothesis tests for topological descriptors built
on this family.

