# 1998 Consistent Covariance Matrix Estimation with Spatially Dependent Panel Data.txt -- radius 2.920 (edge length 1/PMI), seeds ['covariance', 'mixing', 'time dimension', 'finite sample', 'normality'], 8 phrases in radius, 5 paragraphs of 126 (R4b), coverage 8/8

## p.5 para 7 -- hits: covariance; random field; random

Proof: Follows immediately from result 1 and Newey and West (1987, theorem 2).
A few comments are in order. First, note that the covariance matrix estimator is precisely the standard Newey and West (1987) heteroskedasticity and serial correlation consistent covariance matrix estimator, applied to the sequence of cross-sectional averages of the hit(0). 10 As a result, it is computationally very convenient and can easily be constructed using standard econometric software packages.11 Second, as noted, we emphasize that the random field assumption encompasses a broad class of spatial and temporal dependence that may arise in many empirical applications, and that this estimator requires no further prior knowledge of the exact form of the contemporaneous and lagged cross-unit correlations.

## p.5 para 8 -- hits: time dimension; mixing; finite sample; asymptotic; random field; random

Finally, it is worth mentioning that very little additional structure must be placed on the mixing random field in order to ensure that the GMM estimator itself is consistent and
8 It is straightforward to extend these definitions and the results which follow to ?-mixing random fields by defining analogous ?-mixing coefficients as follows: ?(s) sup(t) sup(F,eFt .,F2e7. )P[Fj I F2] - P[F1]
9 For such random fields (NT) 112 asymptotics typically require N and T to go to infinity at the same rate, suggesting that in finite-sample applications, the cross-sectional and time-series dimension must be roughly equal for asymptotic approximations to be plausible. For example, Quah (1990) has the restriction that T -KN. We do not require this restriction, as N(T) can be any nondecreasing function of T.

## p.13 para 1 -- hits: normality; mixing; covariance; asymptotic; random

560 THE REVIEW OF ECONOMICS AND STATISTICS a(hi,t i= 1. N,...). Finally, note that 9t-_x t = -=_x a(h,) and t t
X-x x ,'= ox a(hiv i = 1, N,..
Consistency and Asymptotic Normality of the GMM Estimator
We first note that the assumptions of result 2 are sufficient to establish consistency of the GMM estimator. The proof consists of verifying standard conditions for the consistency of extremum estimators such as those in Ameniiya (1985, theorem 4.1.1). Conditions A and B of Amemiya
(1985, theorem 4.1.1) follow immediately from assumption (a) of our result 2. Condition C of this theorem requires the minimand in the GMM problem to satisfy a law of large numbers as T - oo. By result 1 in this paper, ht(O) is a univariate ar-mixing sequence of size 2r/(r - 1) > rl(r - 1). Thus to apply the McLeish (1975) LLN (see White (1984, theorem 3.47) for cx-mixing sequences of size rl(r - 1), we need only verify that ht(O) has finite (r + 8)th moments. This follows immediately from assumption (1), which imposes the stronger condition (required for consistency of the covariance matrix estimator) that hit(O) has finite
4(r + 8)th moments, and the fact that ht(O) is the sum of N(T) random variables normalized by N(T). Thus the GMM estimator is consistent as
T - oo.

## p.13 para 2 -- hits: covariance; normality; mixing; asymptotic

To establish asymptotic normality of the GMM estimator, we need only verify standard conditions such as those in Hamilton (1994, proposition
14.1) (which are in turn adapted from Hansen (1982)). Condition (a) of
Hamilton (1994, proposition 14.1) follows from the consistency of the
GMM estimator. To verify condition (b) of Hamilton (1994, proposition
14.1), we need to show that the sequence ht(O) satisfies a central limit theorem for dependent processes such as White (1984, theorem 5.19). This theorem requires ht(O) to be an aL-mixing sequence of size rl(r - 1) with finite 2rth moments. Both these conditions have been verified. In addition, this central limit theorem requires the assumption of asymptotic covariance stationarity, Var [T-1"21 ia+ TIh, (0)] V - 0 uniformly in a as T -o for V positive definite. If we make this assumption, together with the regularity condition on the partial derivatives of hit(O) in condition (c) of
Hamilton (1994, proposition 14.1), asymptotic normality of the GMM estimator as T - oo is immediate.

## p.13 para 3 -- hits: covariance; normality; asymptotic

One remark on the covariance stationarity assumption required for asymptotic normality is in order. If the cross-sectional dependence is sufficiently weak and if N(T) grows quickly enough relative to T, the condition that V be positive definite may not hold. To see this, note that a+T 1 a+T a-T 1 N(T) N(T)\
1ar T E ,()=- E [hit (O)hjs (0)]| t=a+l Tt=a?+ s=a+?1 N(T)i 1 j=1 1
If the cross-sectional dependence is weak in the sum over the cross-sections of the cross-sectional covariances is of order less than N(T)2, say, for example, N(T)2-2E, and if N(T) grows fast enough relative to T, then it is possible that V = 0 since the term in the parentheses vanishes as N(T) becomes large. However, this point need not detain us since it simply amounts to an observation that if the cross-sectional dependence is not too strong, the GMM estimator converges in distribution at a rate faster than T1/2. In particular, if we replace ht(0) with gt(0) =
N(T)Eh,(0) in the preceding arguments, asymptotic normality of the GMM estimator is immediate. Thus the estimator is asymptotically normal at least at rate T1"2, and the weaker the cross-sectional dependence (i.e., the larger is e), the faster is the rate of convergence. The proofs of consistency of the GMM estimator and consistency of the covariance matrix estimator are unaffected by this point.

