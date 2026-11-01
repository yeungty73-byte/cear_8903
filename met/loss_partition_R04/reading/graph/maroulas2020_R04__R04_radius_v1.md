# maroulas2020_R04.txt -- radius 1.276 (edge length 1/PMI), seeds ['posterior', 'intensity', 'likelihood', 'poisson'], 10 phrases in radius, 5 paragraphs of 128 (R4b), coverage 10/10

## p.7 para 1 -- hits: poisson; intensity; marked poisson; stochastic kernel; intensity measure

54
V. MAROULAS, F. NASRIN, AND C. OBALLE
Theorem 2.10 (the superposition theorem).
Let \{ \Pi n\} n\in \BbbN be a collection of independent
Poisson PPs each having intensity measure \Lambda n. Then their superposition \Pi given by \Pi :=
\bigcup 
n\in \BbbN \Pi n is a Poisson PP with intensity measure \Lambda = \sum 
n\in \BbbN \Lambda n.
Theorem 2.11 (the mapping theorem). Let \Pi be a Poisson PP on \BbbX with \sigma -finite intensity
measure \Lambda , and let (\BbbT , \scrT ) be a measurable space. Suppose f : \BbbX \rightarrow \BbbT is a measurable function.
Write \Lambda \ast for the induced measure on T given by \Lambda \ast (B) := \Lambda (f - 1(B)) for all B \in \scrT . If \Lambda \ast 
has no atoms, then f \circ \Pi is a Poisson PP on T with intensity measure \Lambda \ast .
Theorem 2.12 (the marking theorem).
The marked Poisson PP in Definition 2.9 has the
intensity measure given by \Lambda M(C) =
\int \int 
C \Lambda (dx)\ell (x, dm) for all C \in \scrX \times \scrM , where \Lambda is the
intensity measure for the Poisson PP that \Pi M induces on \BbbX , and \ell is a stochastic kernel.
The final tool we need is the probability generating functional, as it enables us to recover
intensity measures using a notion of differentiation. The probability generating functional can
be interpreted as the PP analogue of the probability generating function.
Definition 2.13. Let \scrP be a finite PP on a Polish space \BbbX . Denote by \scrB (\BbbC ) the set of all
functions h : \BbbX \rightarrow \BbbC with | | h| | \infty < 1. The probability generating functional of \scrP denoted by
G : \scrB (\BbbC ) \rightarrow \BbbR is given by
(2.2)
G(h) = J0 +
\infty 
\sum 
n=1
1
n!
\int 
\BbbX n
\left(

## p.7 para 2 -- hits: intensity; poisson; intensity measure

n
\prod 
j=1
h(xj)
\right) 
 \BbbJ n(dx1 . . . dxn).
Definition 2.14. Let G be the probability generating functional given in (2.2). The func-
tional derivative of G in the direction of \eta \in \scrB (C) evaluated at h, when it exists, is given by
G\prime (h; \eta ) = lim\epsilon \rightarrow 0
G(h+\epsilon \eta ) - G(h)
\epsilon 
.
It can be shown that the functional derivative satisfies the familiar product rule [33];
namely, for G = \prod m
i=1 Gi,
(2.3)
G\prime (h; \gamma ) =
m
\sum 
i=1
G\prime 
i(h; \gamma )
\prod 
j\not =1
Gj(h).
As proved in [44], the intensity measure \Lambda of the Poisson PP in Definition 2.7 can be obtained
by differentiating G, i.e.,
(2.4)
\Lambda (A) = G\prime (1; 1A),
where 1A is the indicator function for any A \in \scrX . Generally speaking, one obtains the intensity
measure for a general PP through \Lambda (A) = limh\rightarrow 1 G\prime (h; 1A), but the preceding identity suffices
for our purposes since we only consider PPs for which (2.2) is defined for all bounded h.
Corollary 2.15. The intensity function for the PP whose Janossy densities are listed in
(2.1) is \sum m
i=1 p(x| yi) if m > 0 and 0 otherwise.
Proof. We substitute the Janossy measures \BbbJ n for the PP (see (2.1)) into (2.2). This yields
G(h) =
\int 
\BbbX m
1
m!
\sum 
\pi \in \scrS n
\prod n
i=1 p(xi| y\pi (i)) dxi if m > 0, and G(h) = 1\emptyset otherwise. It is easy to
Downloaded 10/30/26 to 188.92.139.72 . Redistribution subject to SIAM license or copyright; see https://epubs.siam.org/terms-privacy

## p.9 para 2 -- hits: posterior; poisson; intensity; marked poisson; prior intensity; posterior intensity; observed

According to Bayes' theorem, posterior density is proportional to the product of a likeli-
hood function and a prior. To adopt the Bayesian framework to PDs, we need to define two
models. In particular, our Bayesian framework views a random PD as a Poisson PP equipped
with a prior intensity while observed PDs \scrD Y are considered to be marks from a marked
Poisson PP. This enables modification of the prior intensity by incorporating observed PDs,
yielding a posterior intensity based on data. Some parallels between our Bayesian framework
and that for RVs are illustrated in Table 1.

## p.9 para 3 -- hits: posterior; poisson; intensity; likelihood; marked poisson; stochastic kernel; prior intensity; posterior intensity; observed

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

## p.9 para 4 -- hits: intensity; poisson; prior intensity

Hereafter we abuse notation by writing \scrD X for \scrD k
X. The modeling assumption (M1) allows
us to develop results independently for each homological dimension k and then combine them
using independence. In (M2), the random PD \scrD X is modeled as a Poisson PP with prior
intensity \lambda \scrD X. There are two cases we may encounter for any point x from the prior intensity
due to the nature of PDs.

