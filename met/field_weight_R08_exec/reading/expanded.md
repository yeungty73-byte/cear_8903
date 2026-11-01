## PDF p.19

Theorem 7 (Stability of persistence). Let V and W be two
q-tame persistence modules. If V and W are δ-interleaved for some
δ ≥0, then
db(dgm(V), dgm(W)) ≤δ.
Although purely algebraic and rather abstract, this result is
an efﬁcient tool to easily establish concrete stability results in
TDA. For example, we can easily recover the ﬁrst persistence
stability result that appeared in the literature (Cohen-Steiner
et al., 2005).
Theorem 8. Let f , g: M →R be two real-valued functions
deﬁned on a topological space M that are q-tame, that is, such
that the sublevel set ﬁltrations of f and g induce q-tame modules at
the homology level. Then for any integer k,
db dgmk( f ), dgmk( g)

	 ≤∥f −g∥∞ sup
x∈M
| f (x) −g(x)|
where dgmk(f) (resp. dgmk(g)) is the persistence diagram of
the
persistence
module
(Hk( f −1(−∞, r))|r ∈R)
(resp.
(Hk(g−1(−∞, r))|r ∈R)) where the linear maps are the one
induced by the canonical inclusion maps between sublevel sets.
Proof. Denoting δ  ∥f −g∥∞, we have that for any r ∈R,
f −1(−∞, r)4g−1(−∞, r + δ)
and
g−1(−∞, r)4f −1(−∞, r + δ).
This interleaving between the sublevel sets of f induces a
δ-interleaving between the persistence modules at the homology
level, and the result follows from the direct application of Theorem 7.
Theorem 7 also implies a stability result for the persistence
diagrams of ﬁltrations built on the top of data.
Theorem 9. Let X and Y be two compact metric spaces and let
Filt(X) and Filt(Y) be the Vietoris–Rips of Čech ﬁltrations built on
the top of X and Y. Then
db(dgm(Filt(X)), dgm(Filt(Y))) ≤2dGH(X, Y)
where dgm(Filt(X)) and dgm(Filt(Y)) denote the persistence
diagram of the ﬁltrations Filt(X) and Filt(X).
As we already noticed in Example 3 of Section 5.2, the
persistence diagrams can be interpreted as multiscale topological
features of X and Y. In addition, Theorem 9 tells us that these
features are robust with respect to perturbations of the data in the
Gromov–Hausdorff metric. They can be used as discriminative features
for classiﬁcation or other tasks (see, for example, Chazal et al. (2009b) for
an application to nonrigid 3D shape classiﬁcation).
We now give similar results for the alternative persistence
homology representations introduced before. From the deﬁnition
of the persistence landscape, we immediately observe that λ(k, ·) is
one-Lipschitz, and thus, stability properties similar to those for
persistence diagrams are satisﬁed for the landscapes.
Proposition 1 (stability of persistence landscapes; Bubenik
(2015)). Let dgm and dgm’ be two persistence diagrams (without
their essential parts). For any t ∈R and any k ∈N, we have the
following:
(i) λ(k, t) ≥λ(k + 1, t) ≥0.
(ii) |λ(k, t) −λ′(k, t)| ≤db(dgm, dgm′)).
A large class of linear representations is continuous with
respect
to
the
Wasserstein
metric
Ws
in
the
space
of
persistence diagrams and with respect to the Banach norm of
the linear representation of persistence. Generally speaking, it is
not always possible to upper bound the modulus of continuity of
the linear representation operator. However, in the case where s 
1, it is even possible to show a stability result if the weight function
takes small values for points close to the diagonal (see Divol and
Lacombe (2020), Hofer et al. (2019b)).
Stability Versus Discriminative Capacity of
Persistence Representations
The results of the study by Divol and Lacombe (2020) showed
that continuity and stability are only possible with weigh
functions taking small values for points close to the diagonal.
However, in general, there is no speciﬁc reason to consider that
points close to the diagonal are less important than others, given a
learning task. In a machine learning perspective, it is also relevant
to design linear representation with general weigh functions,
although it would be more difﬁcult to prove the consistency of
the corresponding methods without at least the continuity of the
representation. Stability is thus important but maybe too strong a
requirement for many problems in data sciences. Designing linear
representation that is sensitive to speciﬁc parts of persistence
diagrams rather than globally stable may reveal a good strategy in
practice.
6 STATISTICAL ASPECTS OF PERSISTENT
HOMOLOGY
Persistence homology by itself does not take into account the
random nature of data and the intrinsic variability of the
topological quantity they infer. We now present a statistical
approach to persistent homology, in the sense that data are
considered to be generated from an unknown distribution. We
start with several consistency results for persistent homology
inference.
6.1 Consistency Results for Persistent
Homology
Assume that we observe n points (X1, . . . , Xn) in a metric space
(M, ρ) drawn i. i. d. from an unknown probability measure μ
whose
support
is
a
compact
set
denoted
Xμ.
The
Gromov–Hausdorff distance allows us to compare Xμ with
compact metric spaces not necessarily embedded in M. In the
following, an estimator ^X of Xμ is a function of X1 . . . , Xn that
takes values in the set of compact metric spaces.
Let Filt(Xμ) and Filt( ^X) be two ﬁltrations deﬁned on Xμ and ^X.
Starting from Theorem 9; a natural strategy for estimating the
persistent homology of Filt(Xμ) consists in estimating the support
Xμ. Note that in some cases, the space M can be unknown and the
observations X1 . . . , Xn are then only known through their
pairwise distances ρ(Xi, Xj), i, j  1, . . . , n. The use of the
Gromov–Hausdorff distance allows us to consider this set of
observations as an abstract metric space of cardinality n,
Frontiers in Artiﬁcial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
19
Chazal and Michel
An Introduction to TDA


## PDF p.20

independently of the way it is embedded in M. This general
framework includes the more standard approach consisting
in estimating the support with respect to the Hausdorff
distance by restraining the values of ^X to the compact sets
included in M.
The ﬁnite set Xnd{X1, . . . , Xn} is a natural estimator of the
support Xμ. In several contexts discussed in the following, Xn
shows optimal rates of convergence to Xμ with respect to
the Hausdorff distance. For some constants a, b > 0, we say
that μ satisﬁes the (a, b)-standard assumption if for any x ∈Xμ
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
homology of functions deﬁned on Rd, on a submanifold of Rd or,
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
FIGURE 13 | (A,B) Two persistence diagrams for two conﬁgurations of MBP. (C) MDS conﬁguration for the matrix of bottleneck distances. (D) Persistence diagram
and conﬁdence region for the persistence diagram of an MBP.
Frontiers in Artiﬁcial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
20
Chazal and Michel
An Introduction to TDA


## PDF p.21

functions. Another direction of research on this topic
concerns various versions of robust TDA. One solution is
to study the persistent homology of the upper-level sets of
density estimators (Fasy et al., 2014b). A different approach,
more closely related to the distance function, but robust to
noise, consists in studying the persistent homology of the
sublevel sets of the distance to measure deﬁned in Section 4.4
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
die very soon after they appear in the ﬁltration, these points are
generally considered as noise (see Figure 13 for an illustration).
Conﬁdence regions of persistence diagrams are rigorous answers
to the problem of distinguishing between the signal and the noise
in these representations.
The stability results given in Section 5.7 motivate the use of
the bottleneck distance to deﬁne conﬁdence regions. However,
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
various ways. One ﬁrst option is to center a box of a side length of
2α at each point of the persistence diagram 
dgm. An alternative
solution is to visualize the conﬁdence set by adding a band at
(vertical) distance ηα/2 from the diagonal (the bottleneck distance
being deﬁned for the ℓ∞norm) (see Figure 13 for an illustration).
The points outside the band are then considered as signiﬁcant
topological features (see Fasy et al. (2014b) for more details).
Several methods have been proposed in the study by Fasy et al.
(2014b) to estimate ηα in different frameworks. These methods
mainly rely on stability results for persistence diagrams;
conﬁdence sets for diagrams can be derived from conﬁdence
sets in the sample space.
Subsampling Approach
This method is based on a conﬁdence region for the support K of
the distribution of the sample in the Hausdorff distance. Let ~Xb be
a subsample of size b drawn from the sample ~Xn, where b  o(n/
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
 
1/4
.
Bottleneck Bootstrap
The stability results often lead to conservative conﬁdence sets. An
alternative strategy is the bottleneck bootstrap introduced in the study
by Chazal et al. (2016b). We consider the general setting where a
persistence diagram 
dgm is deﬁned from the observation (X1, ... , Xn)
in a metric space. This persistence diagram corresponds to the
estimation of an underlying persistence diagram dgm, which can be
related,forinstance,tothesupportofthemeasure,ortothesublevelsets
of a function related to this distribution (for instance, a density function
when the Xi’s are in Rd). Let (X*
1, ... , X*
n) be a sample from the
empirical measure deﬁned from the observations (X1, ... , Xn). Let also

dgm
* be the persistence diagram derived from this sample. We can then
take for ηα the quantity ^ηα deﬁned by
FIGURE 14 | (A) First three landscapes for zero-homology of the alpha shape ﬁltration deﬁned for a time series of acceleration of Walker A. (B) Variable importances
of the landscape coefﬁcients for the classiﬁcation of walkers. The ﬁrst 3,000 coefﬁcients correspond to the three landscapes of dimension 0 and the last 3,000
coefﬁcients to the three landscapes of dimension 1. There are 1,000 coefﬁcients per landscape. Note that the ﬁrst landscape of dimension 0 is always the same using the
Rips complex (a trivial landscape), and consequently, the corresponding coefﬁcients have a zero-importance value.
Frontiers in Artiﬁcial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
21
Chazal and Michel
An Introduction to TDA


## PDF p.22

P db 
dgm
p, 
dgm) > ^ηα | X1, . . . , Xn)  α.


(7)
Note that ^ηα can be easily estimated using Monte Carlo
procedures. It has been shown in the study by Chazal et al.
(2016b) that the bottleneck bootstrap is valid when computing
the sublevel sets of a density estimator.
Bootstrapping Persistent Betti Numbers
As already mentioned, conﬁdence regions based on stability
properties
of
persistence
may
lead
to
very
conservative
conﬁdence regions. Based on the concepts of stabilizing
statistics Penrose and Yukich (2001), asymptotic normality for
persistent Betti numbers has been shown recently by Krebs and
Polonik (2019) and Roycraft et al. (2020) under very mild
conditions on the ﬁltration and the distribution of the sample
cloud. In addition, bootstrap procedures are also shown to be
valid in this framework. More precisely, a smoothed bootstrap
procedure together with a convenient rescaling of the point cloud
seems to be a promising approach for boostrapping TDA features
from point cloud data.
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
are interested in providing the central tendency, conﬁdence
regions, and hypothesis tests for topological descriptors built
on this family.
6.3.1 Central Tendency for Persistent Homology
Mean and Expectations of Distributions of Diagrams
The space of persistence diagrams being a general metric space
but not a Hilbert space, the deﬁnition of a mean persistence
diagram is not obvious and unique. One ﬁrst natural approach to
deﬁning a central tendency in this context is to consider Fréchet
means of distributions of diagrams. Their existence has been
proven in the study by Mileyko et al. (2011), and they have also
been characterized in the study by Turner et al. (2014a). However,
they may not be unique, and they turn out to be difﬁcult to
compute in practice. To partly overcome these problems,
different approaches have been recently proposed based on
numerical optimal transport Lacombe et al. (2018) or linear
representations and kernel-based methods Divol and Chazal
(2020).
Topological Signatures From Subsamples
Central tendency properties of persistent homology can also be
used to compute topological signatures for very large data sets, as
an alternative approach to overcome the prohibitive cost of
persistence computations. Given a large point cloud, the idea
is to extract many subsamples, to compute the persistence
landscape for each subsample, and then to combine the
information.
For any positive integer m, let X  {x1, . . . , xm} be a sample of
m points drawn from a measure μ in a metric space M and which
support is denoted by Xμ. We assume that the diameter of Xμ is
ﬁnite and upper bounded by T
2, where T is the same constant as in
the deﬁnition of persistence landscapes in Section 5.4. For ease of
exposition, we focus on the case k  1 and the set λ(t)  λ(1, t).
However, the results we present in this section hold for k > 1. The
corresponding
persistence
landscape
(associated
with
the
persistence diagram of the Čech or Rips–Vietoris ﬁltration) is
λX and we denote by Ψm
μ the measure induced by μ⊗m on the space
of persistence landscapes. Note that the persistence landscape λX
can be seen as a single draw from the measure Ψm
μ . The point-wise
expectations of the (random) persistence landscape under this
measure is deﬁned by EΨm
μ [λX(t)], t ∈[0, T]. The average
landscape EΨm
μ [λX] has a natural empirical counterpart, which
can be used as its unbiased estimator. Let Sm
1 , . . . , Sm
ℓ
be ℓ
independent samples of size m from μ⊗m. We deﬁne the
empirical average landscape as
λm
ℓ(t)  1
b 
b
i1
λSm
i (t),
for all t ∈[0, T],
(8)
and propose to use λm
ℓto estimate λXμ. Note that computing the
persistent homology of Xn is O(exp(n)), whereas computing the
average landscape is O(b exp(m)).
Another motivation for this subsampling approach is that it
can also be applied when μ is a discrete measure with the support
XN  {x1, . . . , xN} lying in a metric space M. This framework can
be very common in practice, when a continuous (but unknown)
measure is approximated by a discrete uniform measure μN
on XN.
The average landscape EΨm
μ [λX] is an interesting quantity on
its own, since it carries some stable topological information about
the underlying measure μ, from which the data are generated.
Theorem 11. [Chazal et al. (2015a)] Let X ∼μ⊗m and Y ∼]⊗m,
where μ and ] are two probability measures on M. For any p ≥1,
we have
EΨm
μ λX
[
] −EΨm
] λY
[
]

∞≤2 m
1
pWp(μ, ]),
where Wp is the pth Wasserstein distance on M.
The result of Theorem 11 is useful for two reasons. First, it tells
us that for a ﬁxed m, the expected “topological behavior” of a set
of m points carries some stable information about the underlying
measure from which the data are generated. Second, it provides a
lower bound for the Wasserstein distance between two measures,
based on the topological signature of samples of m points.
6.3.2 Asymptotic Normality
As in the previous section, we consider several persistence
diagrams (or other representations). The next step after giving
central tendency descriptors of persistence homology is to
provide asymptotic normality results for these quantities
together
with
bootstrap
procedures
to
derive
conﬁdence
regions. It is of course easier to show such results for
functional representations of persistence. In the studies by
Chazal et al. (2015b), Chazal et al. (2015c), following this
strategy, conﬁdence bands for landscapes are proposed from
Frontiers in Artiﬁcial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
22
Chazal and Michel
An Introduction to TDA


## PDF p.25

In this way, we can compute the matrix of bottleneck distances
between the fourteen MBPs. Finally, we apply a multidimensional
scaling method to ﬁnd a conﬁguration in R2 which almost
matches with the bottleneck distances (see Figure 13C). We
use the scikit-learn library for the MDS as follows:
import matplotlib.pyplot as plt
from sklearn import manifold
mds

manifold.MDS(n_components2,
dissimilarity“precomputed”)
conﬁg  mds.ﬁt(M).embedding_
plt.scatter(conﬁg [0:7,0], conﬁg [0:7, 1],
color‘red’, label“closed”)
plt.scatter(conﬁg [7:l,0], conﬁg [7:l, 1],
color‘blue’, label“red”)
plt.legend(loc1)
We now deﬁne a conﬁdence band for a diagram using the
bottleneck bootstrap approach. We resample over the lines (and
columns) of the matrix of distances, and we compute the
bottleneck distance between the original persistence diagram
and the bootstrapped persistence diagram. We repeat the
procedure many times, and ﬁnally, we estimate the quantile
95% of this collection of bottleneck distances. We take the value
of the quantile to deﬁne a conﬁdence band on the original diagram
(see Figure 13D). However, such a procedure should be considered
with caution because as far as we know, the validity of the
bottleneck bootstrap has not been proven in this framework.
7.2 Classiﬁcation for Sensor Data
In this experiment, the 3D acceleration of 3 walkers (A, B, and C)
has been recorded using the sensor of a smartphone14. Persistence
homology is not sensitive to the choice of axes, and so no
preprocessing is necessary to align the 3 time series according
to the same axis. From these three time series, we have picked, at
random, sequences of 8 s in the complete time series, that is, 200
consecutive points of acceleration in R3. For each walker, we
extract 100 time series in this way. The next block of statements
computes the persistence for the alpha complex ﬁltration for
data_A_sample, one of the 100 time series of acceleration of
Walker A.
alpha_complex_sample

gd.AlphaComplex
(points  data_A_sample)
simplex_tree_sample

alpha_complex_sample.
create_simplex_tree(max_alpha_square0.3)
diag_Alpha  simplex_tree_sample.persistence()
From diag_Alpha, we can then easily compute and plot the
persistence landscapes (see Figure 14A). For all 300 time series,
we compute the persistence landscapes for dimensions 0 and 1,
and we compute the ﬁrst three landscapes for the 2 dimensions.
Moreover, each persistence landscape is discretized on 1,000
points. Each time series is thus described by 6,000 topological
variables. To predict the walker from these features, we use a
random forest (Breiman, 2001), which is known to be efﬁcient in
such a high-dimensional setting. We split the data into train and
test samples at random several times. We ﬁnally obtain an
averaged classiﬁcation error of around 0.95. We can also
visualize the most important variables in the random forest
(see Figure 14B).
8 DISCUSSION
In this introductory article, we propose an overview of the most
standard methods in the ﬁeld of topological data analysis. We also
provide a presentation of the mathematical foundations of TDA,
on the topological, algebraic, geometric, and statistical aspects.
The robustness of TDA methods (coordinate invariance and
deformation invariance) and the compressed representation of
data they offer make their use very interesting for data analysis,
machine learning, and explainable AI. Many applications have
been proposed in this direction during the last few years. Finally,
TDA constitutes an additional possible approach in the data
scientist toolbox.
Of course, TDA is suited to address all kinds of problems.
Practitioners may face several potential issues when applying
TDA
methods.
On
the
algorithmic
aspects,
computing
persistence homology can be time and resource consuming.
Even
if
there
is
still
room
for
improvement,
recent
computational advances have enabled TDA to be an effective
method for data science, thanks to libraries like GUDHI, for
example. Moreover, combing TDA using quantization methods,
graph simpliﬁcation, or dimension reduction methods may
reduce the computational cost of the TDA algorithms.
Another potential problem we can face with TDA is that
returning to the data point to interpret the topological
signatures can be tricky because these signatures correspond
to classes of equivalence of cycles. This can be a problem when
there is a need to identify which part of the point cloud “has
created” a given topological signature. TDA is in fact more
suited to solving data science problems dealing with a family of
point clouds, each data point being described by its persistent
homology. Finally, the topological and geometric information
that can be extracted from the data is not always efﬁcient for
solving a given problem in the data sciences alone. Combining
topological signatures with other types of descriptors is
generally a relevant approach.
Today, TDA is an active ﬁeld of research, at the crossroads of
many scientiﬁc ﬁelds. In particular, there is currently an intense
effort to effectively combine machine learning, statistics, and
TDA. In this perspective, we believe that there is still a need for
statistical results which demonstrate and quantify the interest of
these data science approaches based on TDA.
AUTHOR CONTRIBUTIONS
All authors listed have made a substantial, direct, and intellectual
contribution to the work and approved it for publication.
14The dataset can be downloaded at the link http://bertrand.michel.perso.math.
cnrs.fr/Enseignements/TDA/data_acc
Frontiers in Artiﬁcial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
25
Chazal and Michel
An Introduction to TDA
