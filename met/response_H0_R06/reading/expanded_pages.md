## PDF p.13

required for homology inference in the previous section, but
also encodes the evolution of the homology groups of the
nested complexes across the scales. Ideas and preliminary
results underlying persistent homology theory can be traced
back to the 20th century, in particular in the works of
Barannikov (1994), Frosini (1992), Robins (1999). It started
to know an important development in its modern form after
the
seminal
works
of
Edelsbrunner
et
al.
(2002)
and
Zomorodian and Carlsson (2005).
5.1 Filtrations
A ﬁltration of a simplicial complex K is a nested family of
subcomplexes (Kr)r∈T, where T4R, such that for any r, r′ ∈
T, if r ≤r′ then Kr 4 Kr’ and K  ∪r∈TKr. The subset T may be
either ﬁnite or inﬁnite. More generally, a ﬁltration of a topological
space M is a nested family of subspaces (Mr)r∈T, where T4R,
such that for any r, r′ ∈T, if r ≤r′ then Mr 4 Mr’ and M  ∪r∈TMr.
For example, if f : M →R is a function, then the family Mr 
f−1((−∞, r]), r ∈R deﬁnes a ﬁltration called the sublevel set
ﬁltration of f.
In practical situations, the parameter r ∈T can often be
interpreted as a scale parameter, and ﬁltrations classically used
in TDA often belong to one of the two following families.
Filtrations Built on Top of Data
Given a subset X of a compact metric space (M, ρ), the families of
Rips–Vietoris complexes (Ripsr(X))r∈R and Čech complexes
(Cechr(X))r∈R are ﬁltrations10. Here, the parameter r can be
interpreted as a resolution at which one considers the data set
X. For example, if X is a point cloud in Rd, thanks to the
Nerve theorem, the ﬁltration (Cechr(X))r∈R encodes the
topology of the whole family of unions of balls Xr 
∪x∈XB(x, r), as r goes from 0 to + ∞. As the notion of
ﬁltration is quite ﬂexible, many other ﬁltrations have been
considered in the literature and can be constructed on the top
of data, such as the so-called witness complex popularized in
TDA by De Silva and Carlsson (2004), the weighted Rips
ﬁltrations Buchet et al. (2015b), or the so-called DTM
ﬁltrations Anai et al. (2019) that allow us to handle data
corrupted by noise and outliers.
Sublevel Sets Filtrations
Functions deﬁned on the vertices of a simplicial complex give rise to
another important example of ﬁltration: let K be a simplicial complex
FIGURE 9 | (A) Example 1: the persistence barcode and the persistence diagram of a function f: [0, 1] →R. (B) Example 2: the persistence barcode and the
persistence diagram of the height function (projection on the z-axis) deﬁned on a surface in R3.
10We take here the convention that for r < 0, Ripsr(X)  Cechr(X)  ∅
Frontiers in Artiﬁcial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
13
Chazal and Michel
An Introduction to TDA


## PDF p.14

with vertex set V and f : V →R. Then f can be extended to all
simplices of K by f([v0, ... , vk])  max{f(vi): i  1, ... , k} for any
simplex σ  [v0, ... , vk] ∈K and the family of subcomplexes, Kr  {σ
∈K: f(σ) ≤r}, deﬁnes a ﬁltration called the sublevel set ﬁltration of f.
Similarly, one can deﬁne the upper-level set ﬁltration of f.
In practice, even if the index set is inﬁnite, all the considered
ﬁltrations are built on ﬁnite sets and are indeed ﬁnite. For
example, when X is ﬁnite, the Vietoris–Rips complex Ripsr(X)
changes only at a ﬁnite number of indices, r. This allows us to
easily handle them from an algorithmic perspective.
5.2 Starting With a Few Examples
Given a ﬁltration Filt  (Fr)r∈T of a simplicial complex or a
topological space, the homology of Fr changes as r increases;
new connected components can appear, existing components can
merge, loops and cavities can appear or be ﬁlled, etc. Persistent
homology tracks these changes, identiﬁes the appearing features,
and associates a lifetime with them. The resulting information is
encoded as a set of intervals called a barcode or, equivalently, as a
multiset of points in R2 where the coordinate of each point is the
starting and end point of the corresponding interval.
Before giving formal deﬁnitions, we introduce and illustrate
persistent homology on a few simple examples.
Example 1
Let f : [0, 1] →R be the function of Figure 9A and let Fr 
f −1((−∞, r))r∈R be the sublevel set ﬁltration of f. All the sublevel
sets of f are either empty or a union of intervals, so the only nontrivial
topological information they carry is their zero-dimensional
homology, that is, their number of connected components. For
r < a1, Fr is empty, but at r  a1, a ﬁrst connected component appears
in Fa1. Persistent homology thus registers a1 as the birth time of a
FIGURE 10 | The sublevel set ﬁltration of the distance function to a point cloud and the construction of its persistence barcode as the radius of balls increases. The blue curves in
the unions of balls represent one-cycles associated with the blue bars in the barcodes. The persistence diagram is ﬁnally deﬁned from the persistence barcodes. (A) For the radius r  0,
theunionofballsisreduced totheinitialﬁnitesetofpoints, each ofthemcorresponding toazero-dimensionalfeature, thatis, aconnected component;anintervaliscreated forthebirthfor
each of these features at r  0. (B) Some of the balls started to overlap, resulting in the death of some connected components that get merged together; the persistence diagram
keeps track of these deaths, putting an end point to the corresponding intervals as they disappear. (C) New components have merged, giving rise to a single connected component and,
so, all the intervals associated with a zero-dimensional feature have been ended, except the one corresponding to the remaining components; two new one-dimensional features have
appeared,resultingintwonewintervals(inblue)startingontheirbirthscale. (D)Oneofthetwoone-dimensionalcycleshasbeenﬁlled,resultinginitsdeathintheﬁltrationandtheend ofthe
corresponding blue interval. (E) All the one-dimensional features have died; only the long (and never dying) red interval remains. As in the previous examples, the ﬁnal barcode can also be
equivalently represented as a persistence diagram where every interval (a, b) is represented by the point of coordinates (a, b) in R2. Intuitively, the longer an interval in the barcode or,
equivalently, the farther from the diagonal the corresponding point in the diagram, the more persistent, and thus relevant, the corresponding homological feature across the
ﬁltration. Notice also that for a given radius r, the kth Betti number of the corresponding union of balls is equal to the number of persistence intervals
corresponding to k-dimensional homological features and containing r. So, the persistence diagram can be seen as a multiscale topological signature encoding
the homology of the union of balls for all radii as well as its evolution across the values of r.
Frontiers in Artiﬁcial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
14
Chazal and Michel
An Introduction to TDA


## PDF p.15

connected component and starts to keep track of it by creating an
interval starting at a1. Then, Fr remains connected until r reaches the
value a2, where a second connected component appears. Persistent
homology starts to keep track of this new connected component by
creating a second interval starting at a2. Similarly, when r reaches a3,
a new connected component appears and persistent homology
creates a new interval starting at a3. When r reaches a4, the two
connected components created at a1 and a3 merge together to give a
single larger component. At this step, persistent homology follows
the rule that it is the most recently appeared component in the
ﬁltration that dies; the interval started at a3 is thus ended at a4, and a
ﬁrst persistence interval encoding the life span of the component
born at a3 is created. When r reaches a5, as in the previous case, the
component born at a2 dies, and the persistent interval (a2, a5) is
created. The interval created at a1 remains until the end of the
ﬁltration, giving rise to the persistent interval (a1, a6), if the ﬁltration
is stopped at a6, or (a1, + ∞), if r goes to + ∞(notice that in this
latter case, the ﬁltration remains constant for r > a6). The obtained
set of intervals encoding the life span of the different homological
features encountered along the ﬁltration is called the persistence
barcode of f. Each interval (a, a′) can be represented by the point of
coordinates (a, a′) in the R2 plane. The resulting set of points is
called the persistence diagram of f. Notice that a function may have
several copies of the same interval in its persistence barcode. As a
consequence, the persistence diagram of f is indeed a multi-set where
each point has an integer-valued multiplicity. Last, for technical
reasons that will become clear in the next section, one adds to the
persistence all the points of the diagonal Δ  {(b, d): b  d} with an
inﬁnite multiplicity.
Example 2
Let f : M →R now be the function of Figure 9B, where M is a two-
dimensional surface homeomorphic to a torus, and let Fr 
f −1((−∞, r))r∈R be the sublevel set ﬁltration of f. The zero-
dimensional persistent homology is computed as in the previous
example, giving rise to the red bars in the barcode. Now, the
sublevel sets also carry one-dimensional homological features.
When r goes through the height a1, the sublevel sets Fr that
were homeomorphic to two discs become homeomorphic to the
disjoint union of a disc and an annulus, creating a ﬁrst cycle
homologous to σ1 in Figure 9B. An interval (in blue) representing
the birth of this new one-cycle is thus started at a1. Similarly, when r
goes through the height a2, a second cycle, homologous to σ2, is
created, giving rise to the start of a new persistent interval. These
two created cycles are never ﬁlled (indeed, they span H1(M)) and
the corresponding intervals remain until the end of the ﬁltration.
When r reaches a3, a new cycle is created that is ﬁlled and thus dies
at a4, giving rise to the persistence interval (a3, a4). So now, the
sublevel set ﬁltration of f gives rise to two barcodes, one for zero-
dimensional homology (in red) and one for one-dimensional
homology (in blue). As previously stated, these two barcodes
can equivalently be represented as diagrams in the plane.
Example 3
In this last example, we consider the ﬁltration given by a union of
growing balls centered on the ﬁnite set of points C in Figure 10.
Notice that this is the sublevel set ﬁltration of the distance
function to C, and thanks to the Nerve theorem, this ﬁltration
is homotopy equivalent to the Čech ﬁltration built on the top of C.
Figure 10 shows several level sets of the ﬁltration as follows:
a) For the radius r  0, the union of balls is reduced to the initial
ﬁnite set of points, each of them corresponding to a zero-
dimensional feature, that is, a connected component; an
interval is created for the birth for each of these features at r  0.
b) Some of the balls started to overlap, resulting in the death of
some connected components that get merged together; the
persistence diagram keeps track of these deaths, putting an
end point to the corresponding intervals as they disappear.
c) New components have merged, giving rise to a single
connected component and, so, all the intervals associated
with a zero-dimensional feature have been ended, except the
one corresponding to the remaining components; two new
one-dimensional features have appeared, resulting in two new
intervals (in blue) starting on their birth scale.
d) One of the two one-dimensional cycles has been ﬁlled,
resulting in its death in the ﬁltration and the end of the
corresponding blue interval.
e) All the one-dimensional features have died; only the long (and
never dying) red interval remains. As in the previous examples,
the ﬁnal barcode can also be equivalently represented as a
persistence diagram where every interval (a, b) is represented
by the point of coordinates (a, b) in R2. Intuitively, the longer an
interval in the barcode or, equivalently, the farther from the
diagonal the corresponding point in the diagram, the more
persistent, and thus relevant, the corresponding homological
feature across the ﬁltration. Notice also that for a given radius
r, the kth Betti number of the corresponding union of balls is equal
to the number of persistence intervals corresponding to
k-dimensional homological features and containing r. So, the
persistence diagram can be seen as a multiscale topological
signature encoding the homology of the union of balls for all
radii as well as its evolution across the values of r.
5.3 Persistent Modules and Persistence
Diagrams
Persistent diagrams can be formally and rigorously deﬁned in a
purely algebraic way. This requires some care, and we only give
the basic necessary notions here, leaving aside technical subtleties
and difﬁculties. We refer the readers interested in a detailed
exposition to Chazal et al. (2016a).
Let Filt  (Fr)r∈T be a ﬁltration of a simplicial complex or a
topological space. Given a nonnegative integer k and considering
the homology groups Hk(Fr), we obtain a sequence of vector
spaces where the inclusions Fr ⊂Fr’, r ≤r′ induce linear maps
between Hk(Fr) and Hk(Fr’). Such a sequence of vector spaces
together with the linear maps connecting them is called a
persistence module.
Deﬁnition 7. A persistence module V over a subset T of the real
numbers R is an indexed family of vector spaces (Vr|r ∈T) and a
doubly indexed family of linear maps (vr
s: Vr →Vs | r ≤s) which
satisfy the composition law vs
t◦vr
s  vr
t whenever r ≤s ≤t, and
where vr
r is the identity map on Vr.
Frontiers in Artiﬁcial Intelligence | www.frontiersin.org
September 2021 | Volume 4 | Article 667963
15
Chazal and Michel
An Introduction to TDA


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
