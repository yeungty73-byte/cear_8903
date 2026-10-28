# 2004 How much should we trust differences-in-differences estimates.txt -- radius 2.658 (edge length 1/PMI), seeds ['serial', 'standard', 'confidence', 'bootstrap'], 9 phrases in radius, 5 paragraphs of 148 (R4b), coverage 9/9

## p.6 para 4 -- hits: standard; serial; used

Only 36 of these papers address this problem, either by clustering standard errors or by aggregating the data. Second, several techniques are used (more or less informally) for dealing with the possible endogeneity of the intervention variable. For example, three papers include a lagged dependent variable in equation (1), seven include a time trend specific to the treated states, fifteen plot some graphs to examine the dynamics of the treatment effect, three examine whether there is an “effect” before the law, two test whether the effect is persistent, and eleven formally attempt to do triple-differences (DDD) by finding another control group. In Bertrand, Duflo, and Mullainathan [2002] we show that most of these techniques do not alleviate the serial correlation issues.

## p.6 para 5 -- hits: standard; used

III. OVERREJECTION IN DD ESTIMATION
The survey above suggests that most DD papers may report standard errors that understate the standard deviation of the DD estimator, but it does not help quantify how large the inference problem might be. To illustrate the magnitude of the problem, we or quarterly data. When a paper used several data sets with different time spans, we only recorded the shortest span.

## p.17 para 1 -- hits: standard

to provide an easy solution for the applied researcher.19 Any misspecification of the data generating process results in inconsistent standard errors and, at least without much deeper exploration into specification tests, it is difficult to find the true data generating process.20
We next investigate alternative techniques that make little or no specific assumption about the structure of the error term.

## p.17 para 2 -- hits: bootstrap; confidence; standard; block bootstrap; number states; time series; matrix

We start by examining a simulation-based technique. We then examine three other techniques that can be more readily implemented using standard statistical packages.
IV.B. Block Bootstrap
Block bootstrap [Efron and Tibshirani 1994] is a variant of bootstrap which maintains the autocorrelation structure by keeping all the observations that belong to the same group (e.g., state) together. In practice, we bootstrap the t-statistic as follows. For each placebo intervention we compute the absolute t-statistic t  abs(ˆ /SE(ˆ )), using the OLS estimate of  and its standard error. We then construct a bootstrap sample by drawing with replacement 50 matrices (Y s,Vs), where Y s is the entire time series of observations for state s, and Vs is the matrix of state dummies, time dummies, and treatment dummy for state s. We then run OLS on this sample, obtain an estimate ˆ r and construct the absolute t-statistic tr  abs(ˆ r  ˆ )/SE(ˆ r). The sampling distribution of tr is random and changing as N (the number of states) grows. The difference between this distribution and the sampling distribution of t becomes small as N goes to infinity, even in the presence of arbitrary autocorrelation within states and heteroskedasticity. We draw a large number (200) of bootstrap samples, and reject the hypothesis that   0 at a 95 percent confidence level if 95 percent of the tr are smaller than t.

## p.17 para 3 -- hits: bootstrap; block bootstrap

The results of the block bootstrap estimation are reported in
Table V.
This correction method presents a major improvement over the parametric techniques discussed before. When N equals 50, the rejection rate of the null of no effect is 6.5 percent in data drawn from the CPS and 5 percent in data drawn from an AR(1)

