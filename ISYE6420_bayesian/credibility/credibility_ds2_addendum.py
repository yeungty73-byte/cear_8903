"""credibility_ds2_addendum.py v1 -- ISYE 6420 project. Usage: python credibility_ds2_addendum.py [klugman1992_dataset2_wc_frequency.csv]
Adds to credibility_ds2.py v2: M3 (NegBin, variance linear in the mean), credibility constants, portfolio-total predictive, allocation of expected claims,
and the class 125 / year 6 deletion check. Needs numpy, pandas, scipy."""
import sys, numpy as np, pandas as pd
from scipy import stats
from scipy.special import gammaln
D = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "klugman1992_dataset2_wc_frequency.csv"); C = 4
hp = lambda a, b: stats.norm.logpdf(a, -3, 2) + stats.norm.logpdf(b, 0, 2)
qs = lambda v: "%.4g (%.4g, %.4g)" % (v.mean(), *np.quantile(v, [.025, .975]))

def rhat(x):
    h = x.shape[0] // 2; s = np.concatenate([x[:h], x[h:2 * h]], 1); Wn = s.var(0, ddof=1).mean()
    return np.sqrt(((h - 1) / h * Wn + s.mean(0).var(ddof=1)) / Wn)

def prep(drop):
    global A, cls, k, Wv, Sv, ci, Pij, Yij, y, p7, hi, xi
    A = D[(D.yr <= 6) & (D.payroll > 0)]; A = A[~((A.cl == 125) & (A.yr == 6))] if drop else A
    g = A.groupby("cl"); cls = g.payroll.sum().index.values; k = len(cls); Wv, Sv = g.payroll.sum().values, g.claims.sum().values; xi = Sv / Wv
    ci = np.searchsorted(cls, A.cl.values); Pij, Yij = A.payroll.values, A.claims.values
    H = D[(D.yr == 7) & (D.payroll > 0) & D.cl.isin(cls)].set_index("cl"); y, p7 = H.claims.values, H.payroll.values; hi = np.searchsorted(cls, H.index.values)

def bs():
    x = Yij / Pij; n = np.bincount(ci, minlength=k); P = Wv.sum(); xb = Sv.sum() / P; dev = np.bincount(ci, weights=Pij * (x - xi[ci]) ** 2, minlength=k)
    s2 = dev.sum() / (n - 1).sum(); t2 = ((Wv * (xi - xb) ** 2).sum() - s2 * (k - 1)) / (P - (Wv ** 2).sum() / P); K = s2 / t2; Z = Wv / (Wv + K); mu = (Z * xi).sum() / Z.sum()
    e = Pij * xi[ci]; ok = e > 0; r2 = np.where(ok, (Yij - e) ** 2 / np.where(ok, e, 1), 0)
    q = pd.qcut(pd.Series(e[ok]), 5, labels=False).values; dfw = ((n - 1) / n)[ci][ok]
    print("B-S s2 %.5f t2 %.8f K %.2f mu %.6f | Pearson %.2f | by quintile of expected count" % (s2, t2, K, mu, r2.sum() / (len(A) - k)), [round(r2[ok][q == j].sum() / dfw[q == j].sum(), 2) for j in range(5)],
          "medians", [round(float(np.median(e[ok][q == j])), 1) for j in range(5)], "| top class share of s2: class %d %.3f" % (cls[dev.argmax()], dev.max() / dev.sum()))
    return Z * xi + (1 - Z) * mu, mu

def fit(kind, seed=1, T=12000, burn=4000):
    def ll(lt, d):
        m = Pij * np.exp(lt[:, ci]); e = np.exp(d)[:, None]; r = e + 0 * m if kind == "quad" else m / e
        return gammaln(Yij + r) - gammaln(r) + r * np.log(r / (r + m)) + Yij * np.log(m / (r + m))
    def cll(lt, d):
        o = np.zeros((C, k)); np.add.at(o.T, ci, ll(lt, d).T); return o
    def pth(lt, h1, h2):
        a = np.exp(h2)[:, None]; b = a / np.exp(h1)[:, None]; return a * np.log(b) - gammaln(a) + a * lt - b * np.exp(lt)
    c0 = 2.0 if kind == "quad" else 0.0; dpr = lambda d: stats.norm.logpdf(d, c0, 2); q = np.random.default_rng(seed)
    lt = np.log((Sv + .5) / (Wv + 10))[None, :] + q.normal(0, .3, (C, k)); h1 = q.normal(-3.2, .3, C); h2 = q.normal(0, .3, C); d = q.normal(c0, .5, C)
    st = np.full((C, k), .4); acc = np.zeros((C, k)); O = np.zeros((T - burn, C, k + 3)); cur = cll(lt, d) + pth(lt, h1, h2)
    for t in range(T):
        pr = lt + st * q.normal(size=(C, k)); new = cll(pr, d) + pth(pr, h1, h2); u = np.log(q.uniform(size=(C, k))) < new - cur; lt = np.where(u, pr, lt); acc += u
        if t < burn and t % 100 == 99: st *= np.exp(acc / 100 - .44); acc[:] = 0
        a2, b2 = h1 + .12 * q.normal(size=C), h2 + .1 * q.normal(size=C)
        u = np.log(q.uniform(size=C)) < pth(lt, a2, b2).sum(1) + hp(a2, b2) - pth(lt, h1, h2).sum(1) - hp(h1, h2); h1, h2 = np.where(u, a2, h1), np.where(u, b2, h2)
        d2 = d + .2 * q.normal(size=C); u = np.log(q.uniform(size=C)) < ll(lt, d2).sum(1) + dpr(d2) - ll(lt, d).sum(1) - dpr(d)
        d = np.where(u, d2, d); cur = cll(lt, d) + pth(lt, h1, h2)
        if t >= burn: O[t - burn, :, :k] = lt; O[t - burn, :, k] = h1; O[t - burn, :, k + 1] = h2; O[t - burn, :, k + 2] = d
    return O

def grid():
    lm, la = np.meshgrid(np.linspace(-5, -1.5, 220), np.linspace(-2.5, 2.5, 220), indexing="ij"); a, b = np.exp(la)[..., None], np.exp(la - lm)[..., None]
    lp = (gammaln(a + Sv) - gammaln(a) + a * np.log(b) - (a + Sv) * np.log(b + Wv)).sum(-1) + hp(lm, la); w = np.exp(lp - lp.max()); w /= w.sum()
    rg = np.random.default_rng(6420); ix = rg.choice(w.size, 4000, p=w.ravel()); al, mu = np.exp(la.ravel()[ix]), np.exp(lm.ravel()[ix])
    return rg.gamma(al[:, None] + Sv, 1 / ((al / mu)[:, None] + Wv)), mu, al

def score(name, mm, r=None):
    r7 = np.random.default_rng(7); ug = np.linspace(0, 1, 11)
    if r is None: ys = r7.poisson(mm); pmf = stats.poisson.pmf(y, mm).mean(0); Py = stats.poisson.cdf(y, mm).mean(0); Pm = stats.poisson.cdf(y - 1, mm).mean(0)
    else: qq = r / (r + mm); ys = r7.negative_binomial(r, qq); pmf = stats.nbinom.pmf(y, r, qq).mean(0); Py = stats.nbinom.cdf(y, r, qq).mean(0); Pm = stats.nbinom.cdf(y - 1, r, qq).mean(0)
    M = ys.shape[0]; exx = 2 * ((2 * np.arange(1, M + 1)[:, None] - M - 1) * np.sort(ys, 0)).sum(0) / M ** 2; rps = np.abs(ys - y).mean(0) - .5 * exx
    sd = ys.std(0); dss = ((y - ys.mean(0)) / sd) ** 2 + 2 * np.log(sd); lo, up = np.quantile(ys, [.05, .95], 0); isc = (up - lo) + 20 * (lo - y) * (y < lo) + 20 * (y - up) * (y > up)
    pit = np.diff(np.clip((ug[:, None] - Pm) / np.maximum(Py - Pm, 1e-300), 0, 1).mean(1)) * 10; T = ys.sum(1)
    print("%s | log %.2f RPS %.3f DSS %.3f IS %.2f cover %d OMPS %.2f PIT top %.2f | total: mean %.0f, 90%% %.0f-%.0f, q99.5 minus mean %.0f, Pr(T>=%d) %.3f" % (name, np.log(pmf).sum(), rps.mean(), dss.mean(),
          isc.mean(), ((y >= lo) & (y <= up)).sum(), (((mm.mean(0) - y) ** 2) / p7).sum(), pit[-1], T.mean(), *np.quantile(T, [.05, .95]), np.quantile(T, .995) - T.mean(), y.sum(), np.mean(T >= y.sum())))
    return np.log(pmf)

def impK(th, mu):
    Z = (th - mu) / (xi - mu); s = (np.abs(xi - mu) > .3 * mu) & (Z > .02) & (Z < .98); return np.quantile(Wv[s] * (1 - Z[s]) / Z[s], [.25, .5, .75]).round(1)

for drop in (False, True):
    prep(drop); print("\n=== class 125 / year 6 deleted: %s | %d cells, %d classes" % (drop, len(A), k)); eb, mub = bs(); E = {"B-S": eb[hi] * p7}; ls = {}
    if not drop:
        th, mu, al = grid(); print("M1 mu", qs(mu), "alpha", qs(al), "K=alpha/mu", qs(al / mu), "implied K quartiles", impK(th.mean(0), mu.mean())); score("M1", th[:, hi] * p7); E["M1"] = th.mean(0)[hi] * p7
    for kind in ("quad", "lin"):
        O = fit(kind); th = np.exp(O[::8, :, :k].reshape(-1, k)); d = np.exp(O[::8, :, k + 2].reshape(-1)); mu = np.exp(O[::8, :, k].reshape(-1)); al = np.exp(O[::8, :, k + 1].reshape(-1)); nm = "M2" if kind == "quad" else "M3"
        print(nm, "mu", qs(mu), "alpha", qs(al), "phi" if kind == "quad" else "delta", qs(d), "" if kind == "quad" else "1+delta " + qs(1 + d) + " K=(1+delta)alpha/mu " + qs((1 + d) * al / mu),
              "implied K quartiles", impK(th.mean(0), mu.mean()), "max Rhat %.3f" % max(rhat(O[:, :, j]) for j in range(k + 3)))
        mm = th[:, hi] * p7; ls[kind] = score(nm, mm, d[:, None] + 0 * mm if kind == "quad" else mm / d[:, None]); E[nm] = th.mean(0)[hi] * p7
        c = np.where(cls == 89)[0][0]; print("  class 89 rate %.3f, year-7 expected %.1f" % (th.mean(0)[c], E[nm][hi == c][0]))
    dd = ls["lin"] - ls["quad"]; print("M3 minus M2 log score %.2f (se %.2f)" % (dd.sum(), dd.std(ddof=1) * np.sqrt(len(dd))))
    hiR = xi[hi] > mub; print("expected totals", {m: round(v.sum(), 1) for m, v in E.items()}, "| share of expected claims in a different class, B-S vs M3: %.4f" % (np.abs(E["B-S"] - E["M3"]).sum() / 2 / E["M3"].sum()))
    print("observed minus expected, %d classes with raw rate above B-S mu:" % hiR.sum(), {m: round((y - v)[hiR].sum(), 1) for m, v in E.items()}, "| other %d:" % (~hiR).sum(), {m: round((y - v)[~hiR].sum(), 1) for m, v in E.items()})
