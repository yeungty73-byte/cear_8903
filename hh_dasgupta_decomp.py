#!/usr/bin/env python
r"""hh_dasgupta_decomp.py v0.1 (2026-10-18, CEAR v1.0.30) -- beside hh_lane_savannah_v2.py (Identity K, one factor).
Reading -> method. Kitagawa (1955) splits a difference between two crude rates into a composition effect and a rate effect for ONE
factor (Identity K). Das Gupta (1978, Demography 15(1), 99-112) shows that with two or more factors Kitagawa's form leaves an
interaction term "which is difficult to interpret" (p. 99), that Retherford and Cho (1973) remove it only at the price of order
dependence (p. 100), and gives the general method: for each order of the factors apply the one-factor identity successively on the
populations 1' and 2' that share the averaged rates (p. 103, eqs 10-13), then average the factor effects over all orders (eq. 16 for two
factors; eqs 26-28 for three; 31-34 for four); the rate effect stays Kitagawa's (eq. 3, second term) and all effects add to the gap
(p. 104: "holding the other factors constant at an average level, and, fortunately, all such effects add up").
Here the two populations are Black and White residents of the Savannah CUA, the rate is the population-weighted concentration, and the
factors are (I) HOLC stratum A-D plus ungraded N and (J) a second classification supplied by the caller, e.g. a corridor-proximity class
or tract-level heavy-traffic tercile. Output: I effect, J effect, rate effect, with I + J + rate = gap exactly.
Checks. DG1 (exactness): effects sum to the crude gap within 1e-9. DG2 (collapse): with a single J category the I effect and rate effect
equal Identity K. DG3 (order): I(I,J) + J(I,J) = I(J,I) + J(J,I) (eq. 18). DG4 (benchmark): Das Gupta's Table 1, one-factor age, U.S.
labour-force participation 1940 against 1970 -- age effect -1.28, rate effect 4.55 on a crude gap of 3.27 (per 100) -- reproduced from
Appendix Tables 1-4 marginals within 0.01. Interpretation bound (p. 108): effects "do not necessarily imply any causal relationships".
Uncertainty: the caller passes draws of weights or rates (hh_lane_savannah_v2 E2, E3) and grades Pr(effect > 0) by dr:grade.
Usage: import hh_dasgupta_decomp as DG; DG.two_factor(N, E, n, e)  (arrays indexed [i, j]: persons and events for pop 1 and pop 2)
       python hh_dasgupta_decomp.py --selftest
"""
import sys, numpy as np
def _rate(E, N):
    with np.errstate(invalid="ignore", divide="ignore"): return np.where(N > 0, E / np.where(N > 0, N, 1), np.nan)
def one_factor(N, E, n, e):
    """Kitagawa eq. (2): gap = composition effect + rate effect, averaged standards."""
    N, E, n, e = map(lambda a: np.asarray(a, float), (N, E, n, e)); T, t = _rate(E, N), _rate(e, n)
    T = np.where(np.isnan(T), t, T); t = np.where(np.isnan(t), T, t); P, p = N / N.sum(), n / n.sum()
    return dict(gap=float(e.sum() / n.sum() - E.sum() / N.sum()), composition=float((((t + T) / 2) * (p - P)).sum()), rate=float((((p + P) / 2) * (t - T)).sum()))
def _seq(Nc, nc, R, first):
    """Retherford-Cho sequence (eqs 7-8) on populations 1', 2' with common rates R; returns (first-factor effect, second-factor effect)."""
    ax = 1 if first == 0 else 0
    Nm, nm = Nc.sum(ax), nc.sum(ax); Rm = (R * Nc).sum(ax) / np.where(Nm > 0, Nm, 1); rm = (R * nc).sum(ax) / np.where(nm > 0, nm, 1)
    eff1 = float((((Rm + rm) / 2) * (nm / nm.sum() - Nm / Nm.sum())).sum())
    k = dict(axis=ax, keepdims=True); Ns, ns = Nc.sum(**k), nc.sum(**k)
    wi = (nm / nm.sum() + Nm / Nm.sum()) / 2
    inner = (R * (nc / np.where(ns > 0, ns, 1) - Nc / np.where(Ns > 0, Ns, 1))).sum(ax)
    return eff1, float((wi * inner).sum())
def two_factor(N, E, n, e):
    N, E, n, e = map(lambda a: np.asarray(a, float), (N, E, n, e)); T, t = _rate(E, N), _rate(e, n)
    T = np.where(np.isnan(T), t, T); t = np.where(np.isnan(t), T, t); R = (T + t) / 2; P, p = N / N.sum(), n / n.sum()
    rate = float((((p + P) / 2) * (t - T)).sum()); combined = float((R * (p - P)).sum())
    I_IJ, J_IJ = _seq(N, n, R, 0); J_JI, I_JI = _seq(N, n, R, 1)
    return dict(gap=float(e.sum() / n.sum() - E.sum() / N.sum()), I=(I_IJ + I_JI) / 2, J=(J_IJ + J_JI) / 2, rate=rate, combined_IJ=combined,
                order_check=abs((I_IJ + J_IJ) - (I_JI + J_JI)), I_IJ=I_IJ, I_JI=I_JI, J_IJ=J_IJ, J_JI=J_JI)
def selftest():
    N40 = [26327088, 21339026, 18333220, 35103590]; E40 = [11594650, 13576571, 11143700, 16474578]
    N70 = [39498830, 24845947, 23132821, 61920591]; E70 = [18004175, 17110928, 16652683, 31129647]
    k = one_factor(N40, E40, N70, E70); assert abs(k["gap"] * 100 - 3.27) < 0.01, k
    assert abs(k["composition"] * 100 + 1.28) < 0.01 and abs(k["rate"] * 100 - 4.55) < 0.01, k
    rng = np.random.default_rng(5); N = rng.integers(50, 500, (5, 3)).astype(float); n = rng.integers(50, 500, (5, 3)).astype(float)
    T = rng.uniform(5, 9, (5, 3)); t = T + rng.normal(0.8, 0.3, (5, 3)); E, e = T * N, t * n
    d = two_factor(N, E, n, e); assert abs(d["I"] + d["J"] + d["rate"] - d["gap"]) < 1e-9, d; assert d["order_check"] < 1e-9
    assert abs(d["I_IJ"] + d["J_IJ"] - d["combined_IJ"]) < 1e-9
    c = two_factor(N.sum(1, keepdims=True), E.sum(1, keepdims=True), n.sum(1, keepdims=True), e.sum(1, keepdims=True)); k1 = one_factor(N.sum(1), E.sum(1), n.sum(1), e.sum(1))
    assert abs(c["I"] - k1["composition"]) < 1e-9 and abs(c["rate"] - k1["rate"]) < 1e-9 and abs(c["J"]) < 1e-9
    print("selftest ok: DG4 Das Gupta Table 1 one-factor age reproduced (%.2f = %.2f + %.2f per 100); DG1 exact sum; DG3 order-free; DG2 collapses to Identity K" % (k["gap"] * 100, k["composition"] * 100, k["rate"] * 100))
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest()
