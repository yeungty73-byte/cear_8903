"""credibility_ds2_figs.py v2 -- ISYE 6420 project. Usage: python -u credibility_ds2_figs.py [csv] [outdir]
Fits M1-M3, times one fit, and draws two test-bearing figures: (1) non-randomised PIT histograms for the baseline, M1, M2, M3 with the
acceptance band and chi-square statistic under calibration; (2) the class-bootstrap distribution of the moment K against the posterior of K."""
import sys, time, numpy as np, pandas as pd
from scipy import stats
from scipy.special import gammaln
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "klugman1992_dataset2_wc_frequency.csv"); out = sys.argv[2] if len(sys.argv) > 2 else "figs"; C = 4
INK, PARCH, NAVY, RUST, SAGE, ORCHID, GREY, AMBER = "#14141A", "#DDE3F2", "#2B3F7A", "#9C3B1E", "#4A6B3A", "#93286B", "#8C8C86", "#B4763C"
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 7.5, "axes.labelsize": 7.5, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlecolor": NAVY,
    "text.color": INK, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.grid": True, "grid.color": PARCH, "grid.linewidth": 0.9, "axes.axisbelow": True,
    "legend.frameon": False, "legend.fontsize": 7.5, "pdf.fonttype": 42, "savefig.dpi": 300, "mathtext.fontset": "custom", "mathtext.rm": "DejaVu Serif", "mathtext.it": "DejaVu Serif:italic", "mathtext.bf": "DejaVu Serif:bold"})
hp = lambda a, b: stats.norm.logpdf(a, -3, 2) + stats.norm.logpdf(b, 0, 2)
A = D[(D.yr <= 6) & (D.payroll > 0)]; g = A.groupby("cl"); cls = g.payroll.sum().index.values; k = len(cls); Wv, Sv = g.payroll.sum().values, g.claims.sum().values; xi = Sv / Wv
ci = np.searchsorted(cls, A.cl.values); Pij, Yij = A.payroll.values, A.claims.values.astype(float); n = len(A)
H = D[(D.yr == 7) & (D.payroll > 0) & D.cl.isin(cls)].set_index("cl"); y, p7 = H.claims.values, H.payroll.values; hi = np.searchsorted(cls, H.index.values)
def bs(P, Y, c, kk):
    Wm = np.bincount(c, weights=P, minlength=kk); Sm = np.bincount(c, weights=Y, minlength=kk); xm = Sm / Wm; nm = np.bincount(c, minlength=kk); Pt = Wm.sum(); xb = Sm.sum() / Pt
    s2 = (P * (Y / P - xm[c]) ** 2).sum() / (nm - 1).sum(); t2 = ((Wm * (xm - xb) ** 2).sum() - s2 * (kk - 1)) / (Pt - (Wm ** 2).sum() / Pt); K = s2 / t2; Z = Wm / (Wm + K); return K, Z * xm + (1 - Z) * (Z * xm).sum() / Z.sum()
def fit(kind, seed=1, T=12000, burn=4000):
    cnt = [0]
    def ll(lt, d):
        cnt[0] += n * C; m = Pij * np.exp(lt[:, ci]); e = np.exp(d)[:, None]; r = e + 0 * m if kind == "quad" else m / e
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
    s = slice(None, None, 8); return np.exp(O[s, :, :k].reshape(-1, k)), np.exp(O[s, :, k + 2].reshape(-1)), np.exp(O[s, :, k].reshape(-1)), np.exp(O[s, :, k + 1].reshape(-1)), cnt[0], O
def grid():
    lm, la = np.meshgrid(np.linspace(-5, -1.5, 220), np.linspace(-2.5, 2.5, 220), indexing="ij"); a, b = np.exp(la)[..., None], np.exp(la - lm)[..., None]
    lp = (gammaln(a + Sv) - gammaln(a) + a * np.log(b) - (a + Sv) * np.log(b + Wv)).sum(-1) + hp(lm, la); w = np.exp(lp - lp.max()); w /= w.sum()
    rg = np.random.default_rng(6420); ix = rg.choice(w.size, 4000, p=w.ravel()); al, mu = np.exp(la.ravel()[ix]), np.exp(lm.ravel()[ix]); return rg.gamma(al[:, None] + Sv, 1 / ((al / mu)[:, None] + Wv)), al / mu
def ess(x):
    nn, c = x.shape; z = x - x.mean(0); acf = np.mean([np.correlate(z[:, j], z[:, j], "full")[nn - 1:nn + 600] / (z[:, j] @ z[:, j]) for j in range(c)], 0); tau = 1 + 2 * sum(a for a in np.split(acf[1:], np.where(acf[1:] < .05)[0][:1])[0]); return nn * c / tau, tau
t0 = time.time(); th2, ph, mu2, al2, cnt2, O2 = fit("quad"); t2 = time.time() - t0; t0 = time.time(); th3, de, mu3, al3, cnt3, O3 = fit("lin"); t3 = time.time() - t0; th1, K1 = grid(); K3 = (1 + de) * al3 / mu3
print("timing: M2 %.1f s, M3 %.1f s | cell-likelihood evaluations per fit %d = %.2f x T*C*n (T=12000, C=4, n=%d)" % (t2, t3, cnt2, cnt2 / (12000 * C * n), n))
for nm, O in (("M2", O2), ("M3", O3)):
    e = [ess(O[:, :, k + j]) for j in range(3)]; print(nm, "ESS and autocorrelation time for log mu, log alpha, log dispersion:", [(int(a), round(b, 1)) for a, b in e], "| retained draws", O.shape[0] * C)
K0, eb = bs(Pij, Yij, ci, k); ug = np.linspace(0, 1, 11)
def pit(mm, r=None):
    if r is None: Py, Pm = stats.poisson.cdf(y, mm).mean(0), stats.poisson.cdf(y - 1, mm).mean(0)
    else: Py, Pm = stats.nbinom.cdf(y, r, r / (r + mm)).mean(0), stats.nbinom.cdf(y - 1, r, r / (r + mm)).mean(0)
    return np.diff(np.clip((ug[:, None] - Pm) / np.maximum(Py - Pm, 1e-300), 0, 1).mean(1)) * 10
m2 = th2[:, hi] * p7; m3 = th3[:, hi] * p7
P = {"Baseline (plug-in)": (pit((eb[hi] * p7)[None, :]), GREY), "M1 Poisson": (pit(th1[:, hi] * p7), RUST), "M2 quadratic": (pit(m2, ph[:, None] + 0 * m2), SAGE), "M3 linear": (pit(m3, m3 / de[:, None]), NAVY)}
N = len(y); sd = np.sqrt(.9 / (.1 * N)); z1, zb = 1.96, stats.norm.ppf(1 - .025 / 10)
fig, ax = plt.subplots(1, 4, figsize=(7.2, 2.35), sharey=True)
for a_, (nm, (hgt, col)) in zip(ax, P.items()):
    chi = (N / 10) * ((hgt - 1) ** 2).sum(); pv = stats.chi2.sf(chi, 9); outb = np.abs(hgt - 1) > zb * sd
    a_.axhspan(1 - zb * sd, 1 + zb * sd, color=PARCH, lw=0); a_.axhspan(1 - z1 * sd, 1 + z1 * sd, color="#BFC9E4", lw=0); a_.axhline(1, color=INK, lw=.7, ls="--")
    a_.bar(ug[:-1] + .05, hgt, width=.085, color=col, edgecolor=INK, lw=.4); a_.bar((ug[:-1] + .05)[outb], hgt[outb], width=.085, color=col, edgecolor=INK, lw=1.4, hatch="////")
    a_.set_title(nm.split()[0]); a_.set_xlabel("PIT"); a_.set_xticks([0, .5, 1]); a_.set_xticklabels(["0", "0.5", "1"]); a_.text(.04, .96, r"$\chi^2_9=%.1f$" % chi + "\n" + r"$p=%.3f$" % pv, transform=a_.transAxes, ha="left", va="top", linespacing=1.25)
    print("PIT %s: heights %s | chi2 %.2f p %.4f | bins outside 95%% pointwise %d, outside Bonferroni %d" % (nm, np.round(hgt, 2), chi, pv, (np.abs(hgt - 1) > z1 * sd).sum(), outb.sum()))
ax[0].set_ylabel("Relative frequency"); ax[0].set_ylim(0, 2.45); fig.tight_layout(); fig.savefig(out + "/fig_pit_test.pdf"); plt.close(fig)
print("band: pointwise 95%% (%.2f, %.2f); Bonferroni over 10 bins (%.2f, %.2f)" % (1 - z1 * sd, 1 + z1 * sd, 1 - zb * sd, 1 + zb * sd))
rg = np.random.default_rng(12); byc = [np.where(ci == j)[0] for j in range(k)]; j125 = int(np.where(cls == 125)[0][0]); Kb = []; has = []
for _ in range(2000):
    pick = rg.integers(0, k, k); idx = np.concatenate([byc[j] for j in pick]); cb = np.repeat(np.arange(k), [len(byc[j]) for j in pick]); Kb.append(bs(Pij[idx], Yij[idx], cb, k)[0]); has.append((pick == j125).any())
Kb = np.array(Kb); has = np.array(has); ok = Kb > 0; bins = np.logspace(np.log10(15), np.log10(3000), 46)
fig, ax = plt.subplots(figsize=(7.2, 2.3)); ax.hist([Kb[ok & ~has], Kb[ok & has]], bins=bins, stacked=True, color=["#C9A27A", GREY], edgecolor=INK, lw=.3, label=["Class 125 absent", "Class 125 present"])
ymax = ax.get_ylim()[1]
for lab, v, col, yy in (("M1", K1, RUST, .93), ("M3", K3, NAVY, .80)):
    lo, md, up = np.quantile(v, [.025, .5, .975]); ax.plot([lo, up], [yy * ymax] * 2, color=col, lw=3, solid_capstyle="butt"); ax.plot([md], [yy * ymax], "o", color=col, ms=4); ax.text(up * 1.08, yy * ymax, lab, va="center", color=col)
qb = np.quantile(Kb[ok], [.025, .975]); ax.plot(qb, [.67 * ymax] * 2, color=INK, lw=3, solid_capstyle="butt"); ax.plot([K0], [.67 * ymax], "o", color=INK, ms=4); ax.text(qb[1] * 1.08, .67 * ymax, r"Moment $\hat{K}$", va="center")
ax.set_xscale("log"); ax.set_xlabel(r"$K$"); ax.set_ylabel("Resamples"); ax.legend(loc="center left", bbox_to_anchor=(0.0, .45)); fig.tight_layout(); fig.savefig(out + "/fig_K_bootstrap.pdf"); plt.close(fig)
print("K: moment %.1f, bootstrap 95%% (%.0f, %.0f), nonpositive tau2 in %d resamples | M1 %.1f (%.1f, %.1f) | M3 %.1f (%.1f, %.1f) | Pr(bootstrap K <= M3 upper limit) %.3f; among class-125-absent %.3f" % (K0, *qb, (~ok).sum(), K1.mean(), *np.quantile(K1, [.025, .975]), K3.mean(), *np.quantile(K3, [.025, .975]), (Kb[ok] <= np.quantile(K3, .975)).mean(), (Kb[ok & ~has] <= np.quantile(K3, .975)).mean()))
"""credibility_ds2_figs.py v2 -- x"""
import sys
    a_.set_title(nm.split()[0]); a_.set_xlabel("PIT"); a_.set_xticks([0, .5, 1]); a_.set_xticklabels(["0", "0.5", "1"]); a_.text(.04, .96, r"$\chi^2_9=%.1f$" % chi + "\n" + r"$p=%.3f$" % pv, transform=a_.transAxes, ha="left", va="top", linespacing=1.25)
ax[0].set_ylabel("Relative frequency"); ax[0].set_ylim(0, 2.45); fig.tight_layout(); fig.savefig(out + "/fig_pit_test.pdf"); plt.close(fig)
fig, ax = plt.subplots(figsize=(7.2, 2.3)); ax.hist([1], label=["Class 125 absent", "Class 125 present"])
for lab, v, col, yy in (("M1", K1, RUST, .93), ("M3", K3, NAVY, .80)):
    pass
ax.text(qb[1] * 1.08, .67 * ymax, r"Moment $\hat{K}$", va="center")
ax.set_xscale("log"); ax.set_xlabel(r"$K$"); ax.set_ylabel("Resamples"); fig.savefig(out + "/fig_K_bootstrap.pdf"); plt.close(fig)

try:
    import os; sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))); import hh_style
    rows = hh_style.audit([out + "/fig_pit_test.pdf", out + "/fig_K_bootstrap.pdf"]); print("hh_style audit:", "clean" if not any(hh_style.flagged(r) for r in rows) else "FLAGGED")
except Exception as ex: print("hh_style audit not run:", ex)


try:
    import os; sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))); import hh_style
    rows = hh_style.audit([out + "/fig_pit_test.pdf", out + "/fig_K_bootstrap.pdf"]); print("hh_style audit:", "clean" if not any(hh_style.flagged(r) for r in rows) else "FLAGGED")
except Exception as ex: print("hh_style audit not run:", ex)
