## PDF p.9

56
V. MAROULAS, F. NASRIN, AND C. OBALLE
notation by writing \BbbW and \scrD for T(\BbbW ) and T(\scrD ), respectively. We also fix the homological
dimension of features in a PD by defining \scrD k := \{ (b, d) \in \BbbW : (b, d, k) \in \scrD \} .
According to Bayes' theorem, posterior density is proportional to the product of a likeli-
hood function and a prior. To adopt the Bayesian framework to PDs, we need to define two
models. In particular, our Bayesian framework views a random PD as a Poisson PP equipped
with a prior intensity while observed PDs \scrD Y are considered to be marks from a marked
Poisson PP. This enables modification of the prior intensity by incorporating observed PDs,
yielding a posterior intensity based on data. Some parallels between our Bayesian framework
and that for RVs are illustrated in Table 1.
Table 1
The parallels between the Bayesian framework for RVs and its counterpart for random PDs.
Bayesian framework for RVs
Bayesian framework for random PDs
Prior
modeled by a prior density f
modeled by a Poisson PP with prior intensity \lambda 
Likelihood
depends on observed data
stochastic kernel that depends on observed PDs
Posterior
compute the posterior density
a Poisson PP with posterior intensity
Let (\scrD k
X, \scrD k
Y ) \in \BbbW \times \BbbW be a finite PP, and consider the following:
(M1) For k1 \not = k2, (\scrD k1
X , \scrD k1
Y ) and (\scrD k2
X , \scrD k2
Y ) are independent.
(M2) For k fixed, \scrD k
X = \scrD k
XO \cup \scrD k
XV , and some \alpha : \BbbW \rightarrow [0, 1], \scrD k
XO and \scrD k
XV are inde-
pendent Poisson PPs having intensity functions \alpha (x)\lambda \scrD k
X(x) and (1 - \alpha (x)) \lambda \scrD k
X(x),
respectively.
(M3) For k fixed, \scrD k
Y = \scrD k
YO \cup \scrD k
YS, where the following hold:
(i) (\scrD k
XO, \scrD k
YO) is a marked Poisson PP with a stochastic kernel density \ell (y| x).
(ii) \scrD k
YO and \scrD k
YS are independent finite Poisson PPs where \scrD k
YS has intensity
function \lambda \scrD k
YS .
Hereafter we abuse notation by writing \scrD X for \scrD k
X. The modeling assumption (M1) allows
us to develop results independently for each homological dimension k and then combine them
using independence. In (M2), the random PD \scrD X is modeled as a Poisson PP with prior
intensity \lambda \scrD X. There are two cases we may encounter for any point x from the prior intensity
due to the nature of PDs.
We assign a probability function \alpha (x) to accommodate these
two possibilities. Depending upon the noise level in data, any feature x in \scrD X may not be
represented in observations; this scenario happens with probability 1 - \alpha (x), and we denote
this case as \scrD XV in (M2). Otherwise, a point x is observed with a probability of \alpha (x) and
this scenario is presented as \scrD XO in (M2). Consequently, the intensities of \scrD XO and \scrD XV are
proportional to the intensity \lambda \scrD X weighted by \alpha (x) and 1 - \alpha (x), respectively, and the total
prior intensity for \scrD X is given by their sum. (M3) considers observed PD \scrD Y and decomposes
it into two independent PDs, \scrD YO and \scrD YS. \scrD YO is linked to \scrD XO via a marked PP with
likelihood \ell (y| x) defined in (2.1), whereas the component \scrD YS includes any point y that arises
from noise or unanticipated geometry. See Figure 4 for a graphical representation of these
ideas.
Theorem 3.1 (Bayesian theorem for PDs). Let \scrD X be a PD modeled by a Poisson PP as in
(M2). Suppose \scrD XO and \scrD XV have prior intensities \alpha (x)\lambda \scrD X and (1 - \alpha (x))\lambda \scrD X, respectively.
Downloaded 10/30/26 to 188.92.139.72 . Redistribution subject to SIAM license or copyright; see https://epubs.siam.org/terms-privacy


## PDF p.10

A BAYESIAN FRAMEWORK FOR PERSISTENT HOMOLOGY
57
(a)
(b)
Figure 4. (a) A sample from the prior PP \scrD X and an observed PD \scrD Y . (b) Decomposition of \scrD X into
\scrD XO,\scrD XV and \scrD Y into \scrD YO,\scrD YS. The points in \scrD XV have no relationship to those in \scrD Y , while those in \scrD XO
only generate observed points in \scrD YO. The remaining observed points in \scrD YS model unanticipated features that
one may obtain due to uncertainty/noise.
Consider DY 1, . . . , DY m independent samples from the PP that characterizes the PD \scrD Y of
(M3), and denote DY 1:m := \cup m
i=1DY i, where DY i = DY i
O \cup DY i
S for all i = 1, . . . , m. Moreover,
\ell (y| x) is the likelihood associated for the stochastic kernel between \scrD XO and \scrD YO, and \lambda \scrD YS
is the intensity of \scrD YS as defined in (M3). Then, the posterior intensity of \scrD X given DY 1:m
is
(3.1)
\lambda \scrD X| DY 1:m(x) = (1 - \alpha (x)) \lambda \scrD X(x)
+ 1
m\alpha (x)
m
\sum 
i=1
\sum 
y\in DY i
\ell (y| x)\lambda \scrD X(x)
\lambda \scrD YS (y) +
\int 
\BbbW \ell (y| u)\alpha (u)\lambda \scrD X(u)du a.s.
The proof of Theorem 3.1 can be found in Appendix A. One important point about the
above theorem is that, instead of relying on a likelihood function for the point cloud data,
our Bayesian model considers the likelihood for the PD generated by the observed point cloud
data at hand. This is analogous to the idea of substitution likelihood by Jeffreys in [27].
3.2. A conjugate family of prior intensities: Gaussian mixtures. This section focuses
on constructing a family of conjugate prior intensities, i.e., a collection of priors that yield
posterior intensities of the same form when used in (3.1).
Exploiting Theorem 3.1 with
Gaussian mixture prior intensities, we obtain Gaussian mixture posterior intensities. As PDs
are stochastic PPs on the space \BbbW , not \BbbR 2, we consider a restricted Gaussian density restricted
to \BbbW . Namely, for a Gaussian density on \BbbR 2, \scrN (z; \upsilon , \sigma I), with mean \upsilon and covariance matrix
\sigma I, we restrict the Gaussian density on \BbbW as
(3.2)
\scrN \ast (z; \upsilon , \sigma I) := \scrN (z; \upsilon , \sigma I)1\BbbW (z),
where 1\BbbW is the indicator function of the wedge \BbbW .
Consider a random PD \scrD X as in (M2) and a collection of observed PDs \{ DY 1, . . . , DY m\} 
that are independent samples from the Poisson PP characterizing the PD \scrD Y in (M3). We
Downloaded 10/30/26 to 188.92.139.72 . Redistribution subject to SIAM license or copyright; see https://epubs.siam.org/terms-privacy


## PDF p.11

58
V. MAROULAS, F. NASRIN, AND C. OBALLE
denote DY 1:m := \cup m
i=1DY i. Below we specialize (M2) and (M3) so that applying Theorem 3.1
to a mixed Gaussian prior intensity yields a mixed Gaussian posterior:
(M2\prime ) \scrD X = \scrD XO \cup \scrD XV , where \scrD XO and \scrD XV are independent Poisson PPs with intensities
\alpha \lambda \scrD X(x) and (1 - \alpha )\lambda \scrD X(x), respectively, with
(3.3)
\lambda \scrD X(x) =
N
\sum 
j=1
c\scrD X
j
\scrN \ast (x; \mu \scrD X
j
, \sigma \scrD X
j
I),
where N is the number of mixture components.
(M3\prime ) \scrD Y = \scrD YO \cup \scrD YS, where
(i) the marked Poisson PP (\scrD XO, \scrD YO) has density \ell (y| x) given by
(3.4)
\ell (y| x) = \scrN \ast (y; x, \sigma \scrD YO I).
(ii) \scrD YO and \scrD YS are independent finite Poisson PPs, and \scrD YS has the intensity
function given below:
(3.5)
\lambda \scrD YS (y) =
M
\sum 
k=1
c
\scrD YS
k
\scrN \ast (y; \mu 
\scrD YS
k
, \sigma 
\scrD YS
k
I),
where M is the number of mixture components.
Proposition 3.2. Suppose that assumptions (M1), (M2\prime ), and (M3\prime ) hold; then, the poste-
rior intensity of (3.1) in Theorem 3.1 is a Gaussian mixture of the form
(3.6)
\lambda \scrD X| DY 1:m(x) = (1 - \alpha )\lambda \scrD X(x) + \alpha 
m
m
\sum 
i=1
\sum 
y\in \scrD Y i
N
\sum 
j=1
Cy
j \scrN \ast (x; \mu y
j, \sigma y
j I),
where
Cy
j =
wy
j
\lambda \scrD YS (y) + \alpha \sum N
j=1 wy
j Qy
j
; Qy
j =
\int 
\BbbW 
\scrN (u; \mu y
j, \sigma y
j I)du;
wy
j = c\scrD X
j
\scrN (y; \mu \scrD X
j
, (\sigma \scrD YO + \sigma \scrD X
j
)I);
and
\mu y
j =
\sigma \scrD X
j
y + \sigma \scrD YO \mu \scrD X
j
\sigma \scrD X
j
+ \sigma \scrD YO
; \sigma y
j =
\sigma \scrD YO \sigma \scrD X
j
\sigma \scrD X
j
+ \sigma \scrD YO .
The proof of Proposition 3.2 follows from well-known results about products of Gaussian
densities given below; for more details, the reader may refer to [38] and references therein.
Lemma 3.3. For p \times p matrices H, R, P, with R and P positive definite, and a p \times 1
vector s, \scrN (y; Hx, R) \scrN (x; s, P) = q(y) \scrN (x; \^s, \^P), where q(y) = \scrN (y; Hs, R + HPHT ), \^s =
s + K(y - Hs), \^P = (I - KH)P, and K = PHT (HPHT + R) - 1.
Proof of Proposition 3.2. Using Lemma 3.3, we first derive \ell (y| x) \lambda \scrD X(x) by seeing that,
in our model, H = I, R = \sigma \scrD YO I, s = \mu \scrD X
j
, and P = \sigma \scrD X
j
I. By typical matrix operations
Downloaded 10/30/26 to 188.92.139.72 . Redistribution subject to SIAM license or copyright; see https://epubs.siam.org/terms-privacy
