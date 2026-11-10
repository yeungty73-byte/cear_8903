# 2010_Elliptical_slice_sampling.txt -- radius 1.221 (edge length 1/PMI), seeds ['gaussian prior', 'conditional prior', 'reversibility', 'bracket'], 11 phrases in radius, 6 paragraphs of 83 (R4b), coverage 11/11

## p.2 para 4 -- hits: update; would; same

Different step-size parameters may be needed as the
model parameters are updated. It would be desirable
to automatically search over the step-size parameter,
while maintaining a valid algorithm.
For a fixed auxiliary random draw, ν, the locus of
possible proposals by varying ε∈[−1,1] in (3) is half
of an ellipse. A more natural parameterization is
f′= ν sin θ+ f cos θ, (5)
defining a full ellipse passing through the current statef
and the auxiliary draw ν. For a fixed θ there is an
equivalent ε that gives the same proposal distribution
in the original algorithm. However, if we can search
over the step-size, the full ellipse gives a richer choice
of updates for a given ν.

## p.2 para 5 -- hits: bracket; reversibility; update; initial; drawn

2.1 Sampling an alternative model
‘Slice sampling’ (Neal, 2003) provides a way to sample
along a line with an adaptive step-size. Proposals are
drawn from an interval or ‘bracket’ which, if too large,
is shrunk automatically until an acceptable point is
found. There are also ways to automatically enlarge
small initial brackets. Naively applying these adaptive
algorithms to select the value of ε in (3) or θ in (5)
does not result in a Markov chain transition operator
with the correct stationary distribution. The locus of
states is defined using the current position f, which
upsets the reversibility and correctness of the update.

## p.2 para 6 -- hits: would

We would like to construct a valid Markov chain tran-
sition operator on the ellipse of states that uses slice
sampling’s existing ability to adaptively pick step sizes.
Input: current state f, a routine that samples from
N(0,Σ), log-likelihood function log L.

## p.6 para 6 -- hits: gaussian prior; conditional prior; update

3.3 Local updates
In some applications it may make sense to update only
a subset of the latent variables at a time. This might
help for computational reasons given the O(N2) scaling
for drawing samples of subsets of size N. Titsias et al.
(2009) also identified suitable subsets for local updates
and then investigated sampling proposals from the
conditional Gaussian prior.

## p.6 para 7 -- hits: gaussian prior; conditional prior; models gaussian; gaussian priors; update

In fact, local updates can be combined with any tran-
sition operator for models with Gaussian priors. If
fA is a subset of variables to update and fB are the
remaining variables, we can write the prior as:
[
fA
fB
]
∼N
(
0,
[ΣA,A ΣA,B
ΣB,A ΣB,B
])
(14)
and the conditional prior is:
p(fA|fB) = N(fA; m,S), where
m = ΣA,BΣ−1
B,BfB, and S = ΣA,A−ΣA,BΣ−1
B,BΣB,A.

## p.6 para 8 -- hits: update

A change of variables g=fA−m allows us to express the
conditional posterior as: p⋆(g) ∝N(g; 0, S) L
(»
g+m
fB
–)
.
We can then apply elliptical slice sampling, or any al-
ternative, to update g (and thus fA). Updating groups
of variables according to their conditional distributions
is a standard way of sampling from a joint distribution.

