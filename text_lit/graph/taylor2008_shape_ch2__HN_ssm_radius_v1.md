# taylor2008_shape_ch2.txt -- radius 0.950 (edge length 1/PMI), seeds ['kernel principal', 'pseudo-density', 'mahalanobis distance', 'proximity to data'], 6 phrases in radius, 5 paragraphs of 190 (R4b), coverage 5/6

## p.31 para 4-5 -- hits: kernel principal; kpca
2.2.3 Kernel Principal Component Analysis. The previous method aims to fit a non-linear or multimodal shape distribution by constructing a parametric non-linear and multimodal distribution within the original shape space. The KPCA method takes a different approach: a technique for non-linear feature extraction, closely related to methods applied in Support Vector Machines; rather than working within the original data space, KPCA seeks to construct a non-linear mapping of input space I to a new feature space.

## p.39 para 2 -- hits: proximity to data
This hence places a strict upper bound on the modulus of the components, with the larger the eigenvalue the smaller the maximum allowed value of |Phi_alpha(b)|. For proximity-to-data estimation using sums of squares of components this is not ideal, since the modes with larger eigenvalues should make the largest contribution. Hence the use of the scaled components Psi_alpha(b) := lambda_alpha Phi_alpha(b), since |Psi_alpha(b)|^2 <= lambda_alpha.

## p.39 para 3 -- hits: pseudo-density; proximity to data; density
A general proximity-to-data measure is then of the form f^(m)(b) ~ (sum_alpha Psi_alpha(b) Psi_alpha(b))^(m/2), m = 1, 2, ... (2.94). For m = 2 the proximity-to-data measure can be exactly normalized, giving the pseudo-density p^(b) = (1/A) sum_{i,j} sum_alpha n_i^(alpha) n_j^(alpha) K(b, b^(i)) K(b, b^(j)) (2.95).

## p.39 para 4 -- hits: density
Normalization factor A = sigma^{n_m} pi^{n_m/2} Tr(K^{1/2} B). It has been shown, with the aid of exactly-solvable data distributions ([185] Appendix B), that this does indeed provide a smoothed estimate of the data density, with the kernel width sigma acting as a smoothing parameter; on artificial noisy data it gave quantitatively better estimates than naive or adaptive kernel density methods.
