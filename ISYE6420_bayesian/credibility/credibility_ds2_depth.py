"""credibility_ds2_depth.py v1 -- ISYE 6420 project. Usage: python -u credibility_ds2_depth.py [klugman1992_dataset2_wc_frequency.csv]
Depth analyses for report v4: (1) Dean-Lawless score tests and a variance-function regression; (2) leave-one-class-out and bootstrap influence on the
Buhlmann-Straub K; (3) data-trimmed Buhlmann-Straub (after Kunsch 1992; Gisler & Reinhard 1993); (4) posterior predictive checks for M1-M3;
(5) held-out log score by expected-count tercile; (6) cross-subsidy by class group. Needs numpy, pandas, scipy."""
import sys, numpy as np, pandas as pd
from scipy import stats
from scipy.special import gammaln
D = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "klugman1992_dataset2_wc_frequency.csv"); C = 4
hp = lambda a, b: stats.norm.logpdf(a, -3, 2) + stats.norm.logpdf(b, 0, 2)
qs = lambda v: "%.4g (%.4g, %.4g)" % (np.mean(v), *np.quantile(v, [.025, .975]))
A = D[(D.yr <= 6) & (D.payroll > 0)]; g = A.groupby("cl"); cls = g.payroll.sum().index.values; k = len(cls); Wv, Sv = g.payroll.sum().values, g.claims.sum().values; xi = Sv / Wv
ci = np.searchsorted(cls, A.cl.values); Pij, Yij = A.payroll.values, A.claims.values.astype(float); yr = A.yr.values; n_i = np.bincount(ci, minlength=k)
H = D[(D.yr == 7) & (D.payroll > 0) & D.cl.isin(cls)].set_index("cl"); y, p7 = H.claims.values, H.payroll.values; hi = np.searchsorted(cls, H.index.values)

def bs(P, Y, c, kk):
    Wm = np.bincount(c, weights=P, minlength=kk); Sm = np.bincount(c, weights=Y, minlength=kk); xm = Sm / Wm; nm = np.bincount(c, minlength=kk); Pt = Wm.sum(); xb = Sm.sum() / Pt
    s2 = (P * (Y / P - xm[c]) ** 2).sum() / (nm - 1).sum(); t2 = ((Wm * (xm - xb) ** 2).sum() - s2 * (kk - 1)) / (Pt - (Wm ** 2).sum() / Pt); K = s2 / t2; Z = Wm / (Wm + K); mu = (Z * xm).sum() / Z.sum()
    return s2, t2, K, Z * xm + (1 - Z) * mu
omps = lambda th: (((p7 * th[hi] - y) ** 2) / p7).sum()

print("== 1. Overdispersion tests (Dean & Lawless 1989, eqs 2.2, 4.1) and variance function")
for lab, keep in (("all 767 cells", np.ones(len(A), bool)), ("without class 125 year 6", ~((A.cl.values == 125) & (yr == 6)))):
    P, Y, c = Pij[keep], Yij[keep], ci[keep]; Wm = np.bincount(c, weights=P, minlength=k); Sm = np.bincount(c, weights=Y, minlength=k); m = P * (Sm / Wm)[c]; h = P / Wm[c]; ok = (m > 0) & (h < 1)
    T1 = ((Y - m) ** 2 - Y).sum() / np.sqrt(2 * (m ** 2).sum()); Ta = ((Y - m) ** 2 - Y + h * m).sum() / np.sqrt(2 * (m ** 2).sum())
    z = (((Y - m) ** 2 / (1 - np.where(ok, h, 0)) - m) / np.where(ok, m, 1))[ok]; mm = m[ok]; cc = c[ok]; X = np.c_[np.ones(ok.sum()), mm]
    fitab = lambda idx: np.linalg.lstsq(X[idx], z[idx], rcond=None)[0]; ab = fitab(np.arange(len(z))); rg = np.random.default_rng(11); byc = [np.where(cc == j)[0] for j in np.unique(cc)]
    B = np.array([fitab(np.concatenate([byc[j] for j in rg.integers(0, len(byc), len(byc))])) for _ in range(2000)])
    print(" %s: T1 %.2f, Ta %.2f (N(0,1) under Poisson) | z = delta + m/phi: delta %.3f (%.3f, %.3f), 1/phi %.4f (%.4f, %.4f), mean z %.3f" % (lab, T1, Ta, ab[0], *np.quantile(B[:, 0], [.025, .975]), ab[1], *np.quantile(B[:, 1], [.025, .975]), z.mean()))

print("== 2. Influence on the Buhlmann-Straub K")
s2, t2, K0, eb0 = bs(Pij, Yij, ci, k); Kl = np.array([bs(Pij[ci != j], Yij[ci != j], np.searchsorted(np.delete(np.arange(k), j), ci[ci != j]), k - 1)[2] for j in range(k)]); o = np.argsort(Kl)
print(" K %.2f | leave-one-class-out: min %.1f (class %d), next %.1f (class %d), max %.1f (class %d); %d of %d deletions move K by more than 5%%" % (K0, Kl[o[0]], cls[o[0]], Kl[o[1]], cls[o[1]], Kl[o[-1]], cls[o[-1]], (np.abs(Kl / K0 - 1) > .05).sum(), k))
lk = np.log(Kl); se = np.sqrt((k - 1) / k * ((lk - lk.mean()) ** 2).sum()); print(" jackknife se of log K %.3f -> 95%% interval for K (%.0f, %.0f)" % (se, K0 * np.exp(-1.96 * se), K0 * np.exp(1.96 * se)))
rg = np.random.default_rng(12); byc = [np.where(ci == j)[0] for j in range(k)]; Kb = []; has = []; j125 = int(np.where(cls == 125)[0][0])
for _ in range(2000):
    pick = rg.integers(0, k, k); idx = np.concatenate([byc[j] for j in pick]); cb = np.repeat(np.arange(k), [len(byc[j]) for j in pick]); Kb.append(bs(Pij[idx], Yij[idx], cb, k)[2]); has.append((pick == j125).any())
Kb = np.array(Kb); has = np.array(has); print(" class bootstrap of K: median %.0f, 95%% (%.0f, %.0f) | class 125 absent in %.3f of resamples: median K %.0f absent, %.0f present" % (np.median(Kb), *np.quantile(Kb, [.025, .975]), 1 - has.mean(), np.median(Kb[~has]), np.median(Kb[has])))
tq = pd.qcut(Wv, 3, labels=False); print(" raw class rates by payroll tercile (mean, variance, pooled rate):", [(round(xi[tq == t].mean(), 4), round(xi[tq == t].var(ddof=1), 5), round(Sv[tq == t].sum() / Wv[tq == t].sum(), 4)) for t in range(3)])

print("== 3. Data-trimmed Buhlmann-Straub (upper truncation at e + c*sqrt(d*e), iterated)")
for cc_ in (np.inf, 6, 5, 4, 3, 2.5, 2):
    Yt = Yij.copy()
    for _ in range(30):
        Sm = np.bincount(ci, weights=Yt, minlength=k); e = Pij * (Sm / Wv)[ci]; r2 = np.where(e > 0, (Yt - e) ** 2 / np.where(e > 0, e, 1), np.nan); d = np.nanmedian(r2) / 0.4549
        Yt = np.minimum(Yij, e + cc_ * np.sqrt(d * e)) if np.isfinite(cc_) else Yij
    s2, t2, K, eb = bs(Pij, Yt, ci, k); print(" c %s: cells trimmed %d, claims removed %.1f, s2 %.4f, t2 %.6f, K %.1f, year-7 OMPS %.2f" % (cc_, (Yt < Yij - 1e-9).sum(), (Yij - Yt).sum(), s2, t2, K, omps(eb)))

def rhat(x):
    h = x.shape[0] // 2; s = np.concatenate([x[:h], x[h:2 * h]], 1); Wn = s.var(0, ddof=1).mean(); return np.sqrt(((h - 1) / h * Wn + s.mean(0).var(ddof=1)) / Wn)
def fit(kind, seed=1, T=12000, burn=4000):
    Yi = Yij
    def ll(lt, d):
        m = Pij * np.exp(lt[:, ci]); e = np.exp(d)[:, None]; r = e + 0 * m if kind == "quad" else m / e
        return gammaln(Yi + r) - gammaln(r) + r * np.log(r / (r + m)) + Yi * np.log(m / (r + m))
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
        if t >= burn: O[t - burn, :, :k] = lt; O[t - burn, :, k] = h1; O[t - burn, :, k + 2] = d; O[t - burn, :, k + 1] = h2
    return np.exp(O[::8, :, :k].reshape(-1, k)), np.exp(O[::8, :, k + 2].reshape(-1))
def grid():
    lm, la = np.meshgrid(np.linspace(-5, -1.5, 220), np.linspace(-2.5, 2.5, 220), indexing="ij"); a, b = np.exp(la)[..., None], np.exp(la - lm)[..., None]
    lp = (gammaln(a + Sv) - gammaln(a) + a * np.log(b) - (a + Sv) * np.log(b + Wv)).sum(-1) + hp(lm, la); w = np.exp(lp - lp.max()); w /= w.sum()
    rg = np.random.default_rng(6420); ix = rg.choice(w.size, 4000, p=w.ravel()); al, mu = np.exp(la.ravel()[ix]), np.exp(lm.ravel()[ix]); return rg.gamma(al[:, None] + Sv, 1 / ((al / mu)[:, None] + Wv))
def stat(Y):
    Sm = np.bincount(ci, weights=Y, minlength=k); e = Pij * (Sm / Wv)[ci]; ok = e > 0; r2 = (Y - e)[ok] ** 2 / e[ok]; return r2.sum() / (len(Y) - k), r2.max()
th1 = grid(); th2, ph = fit("quad"); th3, de = fit("lin"); obs = stat(Yij); rg = np.random.default_rng(13); post = {"M1": (th1, None), "M2": (th2, ph), "M3": (th3, de)}

print("== 4. Posterior predictive checks on the training data (1000 replicates): dispersion %.2f, largest cell Pearson term %.1f" % obs)
for nm, (th, d) in post.items():
    ix = rg.integers(0, th.shape[0], 1000); m = Pij * th[ix][:, ci]
    if nm == "M1": Yr = rg.poisson(m)
    else: r = d[ix][:, None] + 0 * m if nm == "M2" else m / d[ix][:, None]; Yr = rg.negative_binomial(r, r / (r + m))
    R = np.array([stat(v.astype(float)) for v in Yr]); print(" %s: replicated dispersion %s, Pr(rep >= obs) %.3f | replicated max term median %.1f, Pr(rep >= obs) %.3f" % (nm, qs(R[:, 0]), (R[:, 0] >= obs[0]).mean(), np.median(R[:, 1]), (R[:, 1] >= obs[1]).mean()))

print("== 5. Held-out log score by tercile of expected year-7 count (M3 posterior mean)")
ev = th3.mean(0)[hi] * p7; ter = pd.qcut(ev, 3, labels=False); ls = {}
for nm, (th, d) in post.items():
    m = th[:, hi] * p7
    if nm == "M1": ls[nm] = np.log(stats.poisson.pmf(y, m).mean(0))
    else: r = d[:, None] + 0 * m if nm == "M2" else m / d[:, None]; ls[nm] = np.log(stats.nbinom.pmf(y, r, r / (r + m)).mean(0))
for t in range(3):
    s = ter == t; dd = (ls["M3"] - ls["M2"])[s]; print(" tercile %d (median expected %.1f, %d classes): M1 %.1f, M2 %.1f, M3 %.1f | M3-M2 %.2f (se %.2f)" % (t + 1, np.median(ev[s]), s.sum(), ls["M1"][s].sum(), ls["M2"][s].sum(), ls["M3"][s].sum(), dd.sum(), dd.std(ddof=1) * np.sqrt(s.sum())))

print("== 6. Cross-subsidy: Buhlmann-Straub expected claims relative to M3, by tercile of the M3 class rate")
E3 = th3.mean(0)[hi] * p7; Eb = eb0[hi] * p7; tr = pd.qcut(th3.mean(0)[hi], 3, labels=False)
for t in range(3):
    s = tr == t; print(" rate tercile %d (%d classes): M3 expects %.1f, B-S %.1f (%+.1f%%), observed %d" % (t + 1, s.sum(), E3[s].sum(), Eb[s].sum(), 100 * (Eb[s].sum() / E3[s].sum() - 1), y[s].sum()))
top = np.argsort(-(E3 - Eb))[:5]; print(" largest undercharges (class: B-S, M3, observed):", [(int(cls[hi][i]), round(Eb[i], 1), round(E3[i], 1), int(y[i])) for i in top])
