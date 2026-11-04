# 2018 Bayesian Inference on Dynamic Linear Models of Day-to-Day origin-destination flows in transportation networks.txt -- radius 2.112 (edge length 1/PMI), seeds ['observational model', 'covariance', 'measurement'], 5 phrases in radius, 2 paragraphs of 122 (R4b), coverage 5/5

## p.4 para 3 -- hits: observational model; covariance; covariance matrix; dynamic

We refer to Equation (1) as the dynamic model, while Equation (2) is the observational model.
Gt is the system matrix and ωt ∼N(0, Wt) is a stochastic error, where the letter “N” stands for the multivariate normal density with the appropriate dimension and Wt is a covariance matrix also referred to as an evolution matrix. It governs the stochastic evolution of the system through time. We notice that θt|θt−1 ∼N(Gtθt−1, Wt). Ft is an assignment matrix which relates mean OD flows to observed traffic volumes, while νt ∼N(0, Vt) is a zero-mean error term which corresponds to the deviation of observed volumes relative to the expected value E[zt|θt] = Ftθt. We have that zt|θt ∼N(Ftθt, Vt).

## p.5 para 5 -- hits: covariance; measurement; covariance matrix

In order to complete the formulation of our model, we must obtain the conditional density P(zt|θt) of observed traffic volumes given mean OD flows. First, we assume that zt|yt ∼N(∆yt, Σz t ), where Σz t is the covariance matrix of measurement errors when observing volumes on links. ∆is the link-path incidence matrix for observed links, whose entries aik = 1 if link i make part of route k and aik = 0, otherwise. It is a deterministic parameter which is a function of the topology of the network and of the route choice sets.

