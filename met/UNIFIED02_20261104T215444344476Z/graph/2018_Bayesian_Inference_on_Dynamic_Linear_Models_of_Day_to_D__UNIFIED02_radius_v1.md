# 2018 Bayesian Inference on Dynamic Linear Models of Day-to-Day origin-destination flows in transportation networks.txt -- radius 2.124 (edge length 1/PMI), seeds ['observational model', 'assignment matrix', 'covariance'], 10 phrases in radius, 3 paragraphs of 122 (R4b), coverage 10/10

## p.4 para 2 -- hits: volumes; mean

We consider the vector of mean OD flows θt as the unobserved system state vector, which depends only on its previous state θt−1 at time t −1 plus a stochastic error. The vector of observed link volumes zt at time t depends only on the current unobserved vector of states, such that
θt = Gtθt−1 + ωt,
(1) zt = Ftθt + νt.
(2)

## p.4 para 3 -- hits: covariance; observational model; assignment matrix; covariance matrix; traffic volumes; matrix; volumes; model; mean; traffic

We refer to Equation (1) as the dynamic model, while Equation (2) is the observational model.
Gt is the system matrix and ωt ∼N(0, Wt) is a stochastic error, where the letter “N” stands for the multivariate normal density with the appropriate dimension and Wt is a covariance matrix also referred to as an evolution matrix. It governs the stochastic evolution of the system through time. We notice that θt|θt−1 ∼N(Gtθt−1, Wt). Ft is an assignment matrix which relates mean OD flows to observed traffic volumes, while νt ∼N(0, Vt) is a zero-mean error term which corresponds to the deviation of observed volumes relative to the expected value E[zt|θt] = Ftθt. We have that zt|θt ∼N(Ftθt, Vt).

## p.4 para 4 -- hits: matrix; model; mean

In order to fully determine the model given by Equations (1) and (2), we must specify the corresponding matrices. Regarding the system matrix, we assume that, in the short term, mean OD
flows are locally constant. This implies that at time t mean OD flows should be approximately equal to mean OD flows at time t −1, so that θt = θt−1 + ωt and Gt = I, the identity matrix with the appropriate dimension. The evolution matrix Wt is in general supplied by the modeler.

