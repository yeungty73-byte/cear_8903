# chazal2014_full.txt -- radius 1.807 (edge length 1/PMI), seeds ['correspondence', 'distortion', 'bottleneck'], 7 phrases in radius, 6 paragraphs of 121 (R4b), coverage 7/7

## p.4 para 2 -- hits: bottleneck; distance

This regularity condition ensures that persistence modules behave well:
Theorem 2.3 [7] If U is a q-tame module then it has a well-defined persistence diagram
dgm(U). If U, V are q-tame persistence modules that are ε-interleaved then there exists an
ε-matching between the multisets dgm(U), dgm(V). Thus, the bottleneck distance between
the diagrams satisfies the bound db(dgm(U), dgm(V)) ≤ε.

## p.6 para 1 -- hits: distortion; correspondence; gromov hausdorff; hausdorff distance; distance

198
Geom Dedicata (2014) 173:193–214
4.2 Applications to filtered complexes on metric spaces
When (X, dX) and (Y, dY ) are metric spaces, the distortion of a correspondence C : X ⇒Y
is defined as follows:
dis(C) = sup{|dX(x, x′) −dY (y, y′)| : (x, y), (x′, y′) ∈C}
The Gromov–Hausdorff distance [3, Theorem 7.3.25] between (X, dX) and (Y, dY ) is then
defined by taking the infimum of the distortions among all the correspondences between X
and Y:
dGH(X, Y) = 1
2 inf{dis(C) : C is a correspondence X ⇒Y}
Although dGH is not necessarily finite, it is a distance on the set of isometry classes of compact
metric spaces: (i) it is zero if and only if the spaces are isometric; (ii) a correspondence and
its transpose have the same distortion, so dGH is symmetric; and (iii) the composite of two
correspondences C, C′ is a correspondence with distortion at most dis(C′) + dis(C), so dGH
satisfies the triangle inequality.

## p.6 para 2 -- hits: distortion; correspondence

The theme of the next few examples is that low-distortion correspondences give rise to
ε-simplicial maps on filtered complexes.
4.2.1 The Vietoris–Rips complex
Let (X, dX) be a metric space. For a ∈R we define a simplicial complex Rips(X, a) on the
vertex set X by the following condition:
[x0, x1, . . . , xk] ∈Rips(X, a) ⇔dX(xi, x j) ≤a for all i, j
For a ≤0, note that Rips(X, a) consists of the vertex set X alone. There is a natural inclusion
Rips(X, a) ⊆Rips(X, b) whenever a ≤b. Thus, the simplicial complexes Rips(X, a)
together with these inclusion maps define a filtered simplicial complex Rips(X) on X, the
Vietoris–Rips complex.

## p.9 para 1 -- hits: correspondence

Geom Dedicata (2014) 173:193–214
201
Proof We regard the complexes as Dow(Λ), Dow(Λ′), where Λ = d|L×W and Λ′ =
d|L′×W. Since ε > dH(L, L′) the sets
C = {(l,l′) : l ∈L, l′ ∈L′ and d(l,l′) < ε},
D = {(w, w) : w ∈W}
are correspondences, and dis(C, D) ≤ε. It follows from Lemma 4.9 that the two persistence
modules are ε-interleaved.
⊓⊔
It is worth pointing out that Corollary 4.10 is well known in the special case L, L′ ⊆W =
Rn. The usual argument is based on the Nerve Lemma, so it relies on the local topological
properties of Euclidean space and does not work in general. The elementary proof here shows
that the dependence on the Nerve Lemma is unnecessary.

## p.9 para 2 -- hits: witness complex

4.2.4 The witness complex
Let L, W be two sets (‘landmarks’ and ‘witnesses’) and let Λ : L ×W →R be any function.
For any finite subset σ ⊆L, and any w ∈W and a ∈R, we say that w is an a-witness for
the simplex σ iff
Λ(l, w) ≤Λ(l′, w) + a
for all l ∈σ and l′ ∈L \ σ.

## p.9 para 3 -- hits: witness complex

Given L, W and Λ, we can then define for any a ∈R a simplicial complex Wit(L, W; a) by
σ ∈Wit(L, W; a) ⇔∀τ ⊆σ, ∃w ∈W such that w is an a-witness for τ.
An a-witness is obviously a b-witness for any b ≥a, so there is a natural inclusion
Wit(L, W; a) ⊆Wit(L, W; b). The simplicial complexes Wit(L, W; a) together with these
inclusion maps define a filtered simplicial complex Wit(L, W) with vertex set L, called the
witness complex filtration.

