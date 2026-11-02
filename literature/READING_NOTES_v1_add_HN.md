# READING_NOTES_v1_add_HN.md — lane HN, CEAR v1.0.39, 2026-11-01 20:45 CST (21:45 ET)
Private speech. Graph runs: hh_reading_graph.py v0.5.6, seeded PageRank, lift >= 1.2. Regenerate graph CSVs with:
  python hh_reading_graph.py text_lit/HN/ballester2026_tda.txt --root text_lit --tag HN_tda --seed "persistence diagram;bottleneck distance;vietoris-rips;mapper;betti curve;stability" --terms "persistence module;filtration;simplicial complex;barcode;wasserstein;homology;point cloud;nerve;cover;clustering;landscape;persistence image;zigzag;weighted graph;dissimilarity"
  python hh_reading_graph.py text_lit/HN/zhao2014_fbcp.txt --root text_lit --tag HN_fbcp --seed "missing entries;tensor rank;sparsity-inducing prior;predictive distribution" --terms "factor matrices;hyperparameters;noise precision;variational bayesian;lower bound;khatri-rao;automatic rank determination;gamma distribution;student;cp rank;overfitting;mixture priors;observed entries;posterior covariance;latent factors"
  python hh_reading_graph.py text_lit/HN/dryden2016_shape_ch9_18.txt --root text_lit --tag HN_shape --seed "tangent space;procrustes;bootstrap test;persistent homology" --terms "mean shape;hotelling;mahalanobis;permutation test;covariance matrix;generalized inverse;regularization;landmarks;centroid size;principal components;object data;manifold;frechet mean;stratified space;topological data analysis"
(text files: pypdf extraction with '=== p.N ===' markers; Dryden pages 214-226 and 419-426 only.)

## HN-R1  Ballester, Casacuberta & Escalera (2026) Topological Data Analysis for Neural Networks, SpringerBriefs CS, ch. 3
Seeds: persistence diagram; bottleneck distance; vietoris-rips; mapper; betti curve; stability. 105 pages, 68 nodes, 1077 PMI edges. Lift leaders: bottleneck distance 7.02, betti curve 3.63, stability 3.41, filtration 1.35, zigzag 1.25. Top PMI edges: nerve–cover 4.83, landscape–persistence image 4.27, zigzag–stability 4.02.
- "a point cloud is a finite set P equipped with a symmetric function d: P×P→R̄ such that d(x,x) ≤ d(x,y) for all x,y ∈ P, called a dissimilarity. The Vietoris–Rips filtration associated with a point cloud (P,d) is defined as VR_t(P,d) = {σ ⊆ P : σ ≠ ∅, diam(σ) ≤ t}" (§3.1.4). → d_A, d_G, d_R are dissimilarities in this sense; a Jaccard distance on availability sets is a legitimate VR input.
- "The lack of an edge between two vertices is encoded as an infinite distance" (§3.1.5). → structurally absent site–variable pairs enter the response filtration as ∞, never as 0 (directive 2).
- Bottleneck: W_∞(D1,D2) = inf_γ sup_x ‖x − γ(x)‖_∞ over bijections with diagonals of countable multiplicity (§3.1.7). Implemented exactly in hh_tensor_topology_v1.py (threshold bisection + bipartite matching).
- "Persistence diagrams are not used directly for data analysis due to their lack of a suitable structure for statistical inference. Instead, persistence summaries are used" (§3.1.8: total persistence, Betti curve, landscape, persistence image). → vectorise via Betti curves before any Bayesian grading.
- Mapper = nerve of a cover of the filter image; homotopy equivalence needs a good cover (§3.2). → Mapper on an (hour-of-day, wind-sector) filter is the candidate comparable summary of directive 5; good-cover condition not checkable on 4 sites, deferred.
- Complexity: H0 via MST O(e α(e,n)); H1+ O(n^ω) time, O(n²) memory in simplices (ch. 8). → site-level complexes cheap; hour-level complexes (n ≈ 2 700) restricted to H0 or subsampled.

## HN-R2  Zhao, Zhang & Cichocki (2014) Bayesian CP Factorization of Incomplete Tensors with Automatic Rank Determination, arXiv 1401.6497v2
Seeds: missing entries; tensor rank; sparsity-inducing prior; predictive distribution. 71 nodes, 629 edges. Lift leaders: sparsity-inducing prior 4.15, predictive distribution 3.69, tensor rank 3.61. Top edge: automatic rank determination–sparsity-inducing prior 3.93.
- "a sparsity-inducing prior is specified over these hyperparameters, resulting in it being possible to achieve automatic rank determination as a part of the Bayesian inference process. This technique is related to automatic relevance determination (ARD)" (§3.1). Prior: a_r^(n) ~ N(0, Λ^{-1}), λ_r ~ Ga(c0,d0) shared across modes; τ ~ Ga(a0,b0); all hyper-hyper-parameters 1e-6.
- Eqs 17/25/29 (VB updates) and eq. 35 predictive "Student's t-distribution Y | Y_Ω ~ T(Ỹ, S, ν_y)", ν_y = 2a_M, implemented in fbcp(). Self-test: 10×10×8 rank-3, 40 % missing, SNR 20 dB → eff. rank 3, RSE(missing) 0.050, 90 % coverage 0.906, 13 iterations.
- "the determination of the tensor rank depends primarily on the number of observed entries and the true tensor rank"; detection 44 % at missing ratio 0.9. → CEAR panel ≈ 11 % missing per site: reliable regime.
- Complexity O(N R² M + R³ Σ I_n), linear in observed entries → full 4 × 11 700 × 3 panel feasible; --max-hours 4000 default for a first pass.

## HN-R3  Dryden & Mardia (2016) Statistical Shape Analysis, 2nd ed., §9.1 and §18.3
Seeds: tangent space; procrustes; bootstrap test; persistent homology. 62 nodes, 433 edges. Lift leaders: persistent homology 18.9 (single page), procrustes 3.37, bootstrap test 3.31, tangent space 2.69.
- "The permutation test requires the assumption that the groups of data are exchangeable under H0, so for example the covariance matrices must be equal in both groups, but the bootstrap test is less restrictive" (§9.1.3). → route-shape contrasts by HOLC grade use the bootstrap under H0 with group means translated to the pooled mean.
- Regularisation when q > n: add 1e-6·I before inversion, or PCA truncation "although there are obvious dangers, particularly if a true group difference is orthogonal to the first few PCs" (§9.1.5). → same caution for covariate-state PCA before Mapper.
- §18.3: "topological features (e.g. number of holes, Betti numbers) are recorded as a filtration of simplicial complexes is applied to the dataset"; cites Turner et al. (2014) persistent homology transform as a sufficient statistic for shape. → Procrustes needs labelled landmarks (resampled route vertices); PH does not; the two are complementary.

## HN-R4  Taylor, Twining & Davies (2008) Statistical Models of Shape, ch. 2 — skimmed: KPCA pseudo-density (eq. 2.95) and the warning (fn. 6) that bounding KPCA components as in linear PCA is invalid. Queued for a graph run.

## Wish list (APA)
Chazal, F., de Silva, V., Glisse, M., & Oudot, S. (2016). The structure and stability of persistence modules. Springer.
Turner, K., Mukherjee, S., & Boyer, D. M. (2014). Persistent homology transform for modeling shapes and surfaces. Information and Inference, 3(4), 310–344.
Bubenik, P. (2015). Statistical topological data analysis using persistence landscapes. JMLR, 16, 77–102.
Carrière, M., & Oudot, S. (2018). Structure and stability of the one-dimensional Mapper. FoCM, 18(6), 1333–1396.
Amaral, G. J. A., Dryden, I. L., & Wood, A. T. A. (2007). Pivotal bootstrap methods for k-sample problems in directional statistics and shape analysis. JASA, 102(478), 695–707.
