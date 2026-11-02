# zhao2014_fbcp.txt -- radius 1.139 (edge length 1/PMI), seeds ['initialization', 'tensor rank', 'sparsity-inducing prior'], 7 phrases in radius, 4 paragraphs of 98 (R4b), coverage 7/7

## p.1 para 1 -- hits: sparsity-inducing prior; tensor rank; determination tensor; missing entries; predictive distribution
(abstract; see READING_NOTES_v1_add_HN.md HN-R2)

## p.7 para 4 -- hits: initialization

3.2.5 Initialization of model parameters
The variational Bayesian inference is guaranteed to converge only to a local minimum. To avoid getting stuck in poor local solutions, it is important to choose an initialization point. In our model, the top level hyperparameters including c0,d0, a0,b0 are set to 10-6, resulting in a noninformative prior. Thus, we have E[Lambda] = I and E[tau] = 1. For the factor matrices, {E[A(n)]} can be initialized by two different strategies, one is randomly drawn from N(0,I).

## p.7 para 5 -- hits: initialization; tensor rank; svd

The other is set to A(n) = U(n) Sigma(n)^(1/2), where U(n) denotes the left singular vectors and Sigma(n) denotes the diagonal singular values matrix, obtained by SVD of mode-n matricization of tensor Y. The covariance matrix V(n) is simply set to I. The tensor rank R is usually initialized by the weak upper bound on its maximum rank, i.e., R <= min_n P_n, where P_n = prod_{i != n} I_i. In practice, we can also manually define the initialization value of R for computational efficiency.

## p.7 para 6 -- hits: tensor rank

3.2.6 Interpretation of automatic rank determination: tensor rank is determined automatically and implicitly; updating lambda in each iteration results in a new prior over {A(n)} (Algorithm 1, FBCP).
