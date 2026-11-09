
## READING_NOTES add DD (2026-10-16, CEAR v1.0.27) — corpus-seeded grep plan: Venkatram & Horst (2006), *Approximating dispersion from a finite line source*

**Why this file now.** The foundation panel (D1–D4, T1–T4) tested road→receptor transport with a bearing cone and a back-trajectory arrival flag. Both treat the road as a point or a line that either is or is not upwind. The line-source literature in the repo gives the quantity we never computed: the expected dilution of a finite line source at an oblique wind angle, which is a *weight*, not an indicator. Reading proceeds by the corpus terms (text_lit/terms/2006_Approximating_dispersion_from_a_finite_line_source_terms.csv), then grep, then the equations.

**Top distinctive stems (score, book count):** receptor (17.1, 24), angles (13.6, 14), Calder (13.0, 9), line (12.3), source (12.1), approximation (12.0, 45), wind (11.4), downwind (10.7), Luhar (10.7, 6), integral (10.1, 16), angle (8.6), Esplin (8.1, 11), distances (8.0), finite (7.1), exact (7.0), normalized (5.5), segment (5.4), effective (3.6), stability (3.3).

**Grep plan (ordered):** `Calder` → the classic oblique-wind approximation C ∝ 1/(u cos θ); `Esplin` → the correction that keeps the approximation finite as θ → 90°; `Luhar` → the Luhar–Patil comparison that bounds the error; `normalized` + `exact` → the figure comparing approximation to the exact integral over the line; `segment` → how a long road is cut into finite segments; `effective` → the effective wind speed/angle definitions; `stability` → σ_z dependence that sets the 1–6 km decay.

**What it will give the TeX (pre-stated, to be checked against the equations when the grep returns):**
1. A per-hour dilution weight w(θ, u, x) = f(cos θ) · g(x, σ_z(stability)) for each receptor–segment pair, replacing the ±cone indicator used in eq:cone. The exposure becomes a dose X̃_{s,t} = Σ_segments q_seg,t · w, which is the quantity D2 and T2 should have conditioned on.
2. An angular reach test: the Calder form says concentration grows as the wind becomes parallel to the road (θ → 90° from the normal) until the finite-length (erf) terms cut it off. Our cone test discarded exactly those near-parallel hours. That is a specified reason why the cone null is weak evidence, independent of the equivalence caveat.
3. The error bound (Luhar comparison) gives the tolerance for calling X̃ an approximation rather than a model.

**Fits with:** CV/CZ (foundation panel), DA (route-line test), DC (back-trajectory test), DB (Zimmerman p.118 haul-road example: road direction vanishes once covariates are fitted — X̃ is the covariate that example says to fit).

**Owed next turn:** grep the dbx text for `Calder`, `Esplin`, `Luhar` with ±40 lines; transcribe the approximation and its correction into a SIGNPOST panel (Stage: finite line, oblique wind; Oath: Gaussian crosswind; Note: Calder; Correction: Esplin; Staircase: error vs θ; Status: weight defined); add `--weight calder` to hh_transport_coincidence.py.
