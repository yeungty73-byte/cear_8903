# maroulas2020_full.txt -- radius 1.713 (edge length 1/PMI), seeds ['intensity', 'independent', 'likelihood'], 10 phrases in radius, 6 paragraphs of 118 (R4b), coverage 10/10

## p.4 para 1 -- hits: intensity; likelihood; model

A BAYESIAN FRAMEWORK FOR PERSISTENT HOMOLOGY
51
Another key contribution of this paper is the derivation of a closed form of the posterior
intensity, which relies on conjugate families of Gaussian mixtures. An advantage of this Gauss-
ian mixture representation is that it allows us to perform Bayesian inference in an efficient
and reliable manner. Indeed, this model can be viewed as an analogue of the ubiquitous ex-
ample in standard Bayesian inference where a Gaussian prior and likelihood yield a Gaussian
posterior. We present a detailed example of our closed form implementation to demonstrate
computational tractability and showcase its applicability by using it to build a Bayes factor
classification algorithm; we test the latter in a classification problem for materials science
data.

## p.4 para 2 -- hits: theorem

The contributions of this work are
1. Theorem 3.1, which provides the generalized Bayesian framework for computing the
posterior distribution of persistence diagrams;
2. Proposition 3.2, which yields a conjugate family of priors based on a Gaussian mixture
for the proposed Bayesian framework; and
3. a classification scheme using Bayes factors considering the posteriors of persistence
diagrams and its application to a materials science problem.

## p.4 para 3 -- hits: model

This paper is organized as follows.
Section 2 provides a brief overview of persistence
diagrams and general point processes. Our methods are presented in section 3. In particular,
subsection 3.1 establishes the Bayesian framework for persistence diagrams, while subsection
3.2 contains the derivation of a closed form for a posterior distribution based on a Gaussian
mixture model. A classification algorithm with Bayes factors is discussed in section 4. To
assess the capability of our algorithm, we investigate its performance on materials data in
subsection 4.1. Finally, we end with discussions and conclusions in section 5.

## p.9 para 2 -- hits: intensity; model; prior intensity; poisson; theorem; function

According to Bayes' theorem, posterior density is proportional to the product of a likeli-
hood function and a prior. To adopt the Bayesian framework to PDs, we need to define two
models. In particular, our Bayesian framework views a random PD as a Poisson PP equipped
with a prior intensity while observed PDs \scrD Y are considered to be marks from a marked
Poisson PP. This enables modification of the prior intensity by incorporating observed PDs,
yielding a posterior intensity based on data. Some parallels between our Bayesian framework
and that for RVs are illustrated in Table 1.

## p.9 para 3 -- hits: independent; intensity; likelihood; intensity function; stochastic kernel; model; prior intensity; poisson; function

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

## p.9 para 4 -- hits: independent; intensity; model; prior intensity; poisson

Hereafter we abuse notation by writing \scrD X for \scrD k
X. The modeling assumption (M1) allows
us to develop results independently for each homological dimension k and then combine them
using independence. In (M2), the random PD \scrD X is modeled as a Poisson PP with prior
intensity \lambda \scrD X. There are two cases we may encounter for any point x from the prior intensity
due to the nature of PDs.

