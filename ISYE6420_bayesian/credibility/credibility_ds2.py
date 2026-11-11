"""credibility_ds2.py v2 -- ISYE 6420 project, Klugman (1992) Data Set 2.
Usage: python credibility_ds2.py <Klugman1992.pdf> [outdir]      needs numpy, pandas, scipy, pypdf, matplotlib, pdfplumber, hh_style.py
One run: data from PDF pp. 190-201; Buhlmann-Straub; Poisson-Gamma (grid); NegBin-Gamma and Poisson-Lognormal (Metropolis-within-Gibbs);
year-7 scores; non-randomised PIT; two figures in the hh_style house palette."""
import sys, os, numpy as np, pandas as pd, pypdf
from scipy import stats
from scipy.special import gammaln
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, hh_style as hs

def build(pdf):
    r = pypdf.PdfReader(pdf); fix = lambda s: s.translate(str.maketrans("oOlI,", "0011.")); rows = []
    for p in range(190, 202):
        for ln in (r.pages[p - 1].extract_text() or "").split("\n")[2:]:
            tk = ln.split()
            if len(tk) in (4, 8):
                try:
                    for j in range(0, len(tk), 4):
                        c, y, pr, l = [fix(x) for x in tk[j:j + 4]]; rows.append((int(c), int(y), float(pr), int(l), p))
                except ValueError: pass
    rows += [(41, 4, 1251.523, 35, 193), (47, 4, 37.141, 0, 193), (42, 1, 43.101, 1, 193), (48, 1, 113.138, 5, 193), (79, 7, 162.716, 26, 196),
             (77, 2, 104.486, 8, 196), (83, 2, 3058.315, 148, 196), (78, 1, 77.171, 3, 196), (84, 1, 79.582, 4, 196), (78, 3, 98.673, 6, 196), (84, 3, 100.149, 11, 196)]
    D = pd.DataFrame(rows, columns=["cl", "yr", "payroll", "claims", "pdf_page"]).drop_duplicates(["cl", "yr"]).sort_values(["cl", "yr"]).reset_index(drop=True)
    assert len(D) == 931 and D.cl.nunique() == 133 and D.claims.sum() == 15621
    return D

def rhat(x):
    h = x.shape[0] // 2; s = np.concatenate([x[:h], x[h:2 * h]], 1); Wn = s.var(0, ddof=1).mean()
    return np.sqrt(((h - 1) / h * Wn + s.mean(0).var(ddof=1)) / Wn)

def ess(x):
    n, c = x.shape; z = x - x.mean(0); acf = np.mean([np.correlate(z[:, j], z[:, j], "full")[n - 1:n + 400] / (z[:, j] @ z[:, j]) for j in range(c)], 0); t = 0
    for l in range(1, 400):
        if acf[l] < 0.05: break
        t += acf[l]
    return n * c / (1 + 2 * t)

def main(pdf, out):
    os.makedirs(out, exist_ok=True); D = build(pdf); D.to_csv(os.path.join(out, "klugman1992_dataset2_wc_frequency.csv"), index=False)
    A = D[(D.yr <= 6) & (D.payroll > 0)].copy(); g = A.groupby("cl"); W, S, n = g.payroll.sum(), g.claims.sum(), g.size()
    cls = W.index.values; k = len(W); Wv, Sv = W.values, S.values; xi = S / W; P = W.sum(); xbar = S.sum() / P; A["x"] = A.claims / A.payroll
    s2 = (A.payroll * (A.x - A.cl.map(xi)) ** 2).sum() / (n - 1).sum(); t2 = ((W * (xi - xbar) ** 2).sum() - s2 * (k - 1)) / (P - (W ** 2).sum() / P)
    K = s2 / t2; Z = W / (W + K); mu = (Z * xi).sum() / Z.sum(); eb = Z * xi + (1 - Z) * mu
    print(f"BS s2 {s2:.5f} t2 {t2:.8f} K {K:.2f} mu {mu:.6f} | book 0.19540 0.00062318 313.55 0.039499")
    H = D[(D.yr == 7) & (D.payroll > 0) & D.cl.isin(cls)].set_index("cl"); y, p7 = H.claims.values, H.payroll.values; hi = np.searchsorted(cls, H.index.values)
    ci = np.searchsorted(cls, A.cl.values); Pij, Yij = A.payroll.values, A.claims.values
    e = Pij * xi.values[ci]; ok = e > 0; print(f"Pearson dispersion {((Yij - e) ** 2 / np.where(ok, e, 1))[ok].sum() / (len(A) - k):.2f}")
    hp = lambda a, b: stats.norm.logpdf(a, -3, 2) + stats.norm.logpdf(b, 0, 2); C = 4
    # M2 NegBin-Gamma
    def ll(lt, lph):
        m = Pij * np.exp(lt[:, ci]); ph = np.exp(lph)[:, None]
        return gammaln(Yij + ph) - gammaln(ph) + ph * np.log(ph / (ph + m)) + Yij * np.log(m / (ph + m))
    def cll(lt, lph):
        o = np.zeros((C, k)); np.add.at(o.T, ci, ll(lt, lph).T); return o
    def pth(lt, h1, h2):
        a = np.exp(h2)[:, None]; b = a / np.exp(h1)[:, None]; return a * np.log(b) - gammaln(a) + a * lt - b * np.exp(lt)
    q = np.random.default_rng(1); T, burn = 12000, 4000
    lt = np.log((Sv + .5) / (Wv + 10))[None, :] + q.normal(0, .3, (C, k)); h1 = q.normal(-3.2, .3, C); h2 = q.normal(0, .3, C); ph = q.normal(2, .5, C)
    st = np.full((C, k), .4); acc = np.zeros((C, k)); O = np.zeros((T - burn, C, k + 3)); cur = cll(lt, ph) + pth(lt, h1, h2)
    for t in range(T):
        pr = lt + st * q.normal(size=(C, k)); new = cll(pr, ph) + pth(pr, h1, h2); u = np.log(q.uniform(size=(C, k))) < new - cur; lt = np.where(u, pr, lt); acc += u
        if t < burn and t % 100 == 99: st *= np.exp(acc / 100 - .44); acc[:] = 0
        a2, b2 = h1 + .12 * q.normal(size=C), h2 + .1 * q.normal(size=C)
        u = np.log(q.uniform(size=C)) < pth(lt, a2, b2).sum(1) + hp(a2, b2) - pth(lt, h1, h2).sum(1) - hp(h1, h2); h1, h2 = np.where(u, a2, h1), np.where(u, b2, h2)
        p2 = ph + .25 * q.normal(size=C); u = np.log(q.uniform(size=C)) < ll(lt, p2).sum(1) + stats.norm.logpdf(p2, 2, 2) - ll(lt, ph).sum(1) - stats.norm.logpdf(ph, 2, 2)
        ph = np.where(u, p2, ph); cur = cll(lt, ph) + pth(lt, h1, h2)
        if t >= burn: O[t - burn, :, :k] = lt; O[t - burn, :, k] = h1; O[t - burn, :, k + 1] = h2; O[t - burn, :, k + 2] = ph
    thN = np.exp(O[::8, :, :k].reshape(-1, k)); phN = np.exp(O[::8, :, k + 2].reshape(-1))
    qs = lambda v: "%.4g (%.4g, %.4g)" % (v.mean(), *np.quantile(v, [.025, .975]))
    print("M2 mu", qs(np.exp(O[:, :, k]).ravel()), "alpha", qs(np.exp(O[:, :, k + 1]).ravel()), "phi", qs(np.exp(O[:, :, k + 2]).ravel()),
          "K", qs(np.exp(O[:, :, k + 1] - O[:, :, k]).ravel()), "max Rhat %.3f" % max(rhat(O[:, :, j]) for j in range(k + 3)), "ESS mu,alpha,phi", [int(ess(O[:, :, k + j])) for j in range(3)], "classes with claims", int((Sv > 0).sum()))
    # S96 Poisson-Lognormal (Scollnik 1996)
    q = np.random.default_rng(1); T2, bn = 16000, 4000
    lt = np.log((Sv + .5) / (Wv + 10))[None, :] + q.normal(0, .3, (C, k)); m = q.normal(-3.5, .3, C); ls = q.normal(0, .3, C); st = np.full((C, k), .4); acc = np.zeros((C, k)); OL = np.zeros((T2 - bn, C, k))
    f = lambda lt, m, ls: Sv * lt - Wv * np.exp(lt) + stats.norm.logpdf(lt, m[:, None], np.exp(ls)[:, None])
    for t in range(T2):
        pr = lt + st * q.normal(size=(C, k)); u = np.log(q.uniform(size=(C, k))) < f(pr, m, ls) - f(lt, m, ls); lt = np.where(u, pr, lt); acc += u
        if t < bn and t % 100 == 99: st *= np.exp(acc / 100 - .44); acc[:] = 0
        g0 = lambda a, b: stats.norm.logpdf(lt, a[:, None], np.exp(b)[:, None]).sum(1) + hp(a, b)
        a2, bb = m + .12 * q.normal(size=C), ls + .1 * q.normal(size=C); u = np.log(q.uniform(size=C)) < g0(a2, bb) - g0(m, ls); m, ls = np.where(u, a2, m), np.where(u, bb, ls)
        if t >= bn: OL[t - bn] = lt
    thL = np.exp(OL[::12].reshape(-1, k)); EL = thL[:, hi] * p7
    print("S96 OMPS mean %.2f sd %.2f | Scollnik 12.96 0.64; max Rhat %.3f" % ((((EL - y) ** 2) / p7).sum(1).mean(), (((EL - y) ** 2) / p7).sum(1).std(), max(rhat(OL[:, :, j]) for j in range(k))))
    # M1 Poisson-Gamma on a grid
    lm, la = np.meshgrid(np.linspace(-5, -1.5, 220), np.linspace(-2.5, 2.5, 220), indexing="ij"); a, b = np.exp(la)[..., None], np.exp(la - lm)[..., None]
    lp = (gammaln(a + Sv) - gammaln(a) + a * np.log(b) - (a + Sv) * np.log(b + Wv)).sum(-1) + hp(lm, la); w = np.exp(lp - lp.max()); w /= w.sum()
    rg = np.random.default_rng(6420); ix = rg.choice(w.size, 4000, p=w.ravel()); thP = rg.gamma(np.exp(la.ravel()[ix])[:, None] + Sv, 1 / (np.exp((la - lm).ravel()[ix])[:, None] + Wv))
    print("M1 mu %.4f alpha %.3f K %.1f" % ((w * np.exp(lm)).sum(), (w * np.exp(la)).sum(), (w * np.exp(la - lm)).sum()))
    # scores (Czado, Gneiting & Held 2009; Gneiting & Raftery 2007)
    r7 = np.random.default_rng(7); J = 10; ug = np.linspace(0, 1, J + 1); res = []; hist = {}; keep = {}
    def ev(name, mm, phi=None):
        if phi is None: ys = r7.poisson(mm); Py = stats.poisson.cdf(y, mm).mean(0); Pm = stats.poisson.cdf(y - 1, mm).mean(0); pmf = stats.poisson.pmf(y, mm).mean(0)
        else:
            qq = phi[:, None] / (phi[:, None] + mm); ys = r7.negative_binomial(phi[:, None], qq)
            Py = stats.nbinom.cdf(y, phi[:, None], qq).mean(0); Pm = stats.nbinom.cdf(y - 1, phi[:, None], qq).mean(0); pmf = stats.nbinom.pmf(y, phi[:, None], qq).mean(0)
        M = ys.shape[0]; exx = 2 * ((2 * np.arange(1, M + 1)[:, None] - M - 1) * np.sort(ys, 0)).sum(0) / M ** 2; rps = np.abs(ys - y).mean(0) - .5 * exx
        mu_, sd = ys.mean(0), ys.std(0); sd = np.where(sd > 0, sd, np.nan); dss = ((y - mu_) / sd) ** 2 + 2 * np.log(sd)
        lo, up = np.quantile(ys, [.05, .95], 0); isc = (up - lo) + 20 * (lo - y) * (y < lo) + 20 * (y - up) * (y > up)
        hist[name] = np.diff(np.clip((ug[:, None] - Pm) / np.maximum(Py - Pm, 1e-300), 0, 1).mean(1)) * J; keep[name] = (lo, up, mm.mean(0))
        res.append(dict(model=name, log_score=np.log(np.clip(pmf, 1e-300, None)).sum(), mean_RPS=rps.mean(), mean_DSS=np.nanmean(dss), n_DSS=int(np.isfinite(dss).sum()),
                        mean_interval_score=isc.mean(), cover90=int(((y >= lo) & (y <= up)).sum()), omps_at_mean=(((mm.mean(0) - y) ** 2) / p7).sum(), pit_top_bin=hist[name][-1]))
    rep = lambda v: v[None, :].repeat(4000, 0)
    ev("No pooling", rep(np.clip(xi.values[hi] * p7, 1e-12, None))); ev("Buhlmann-Straub", rep(eb.values[hi] * p7)); ev("Poisson-Gamma", thP[:, hi] * p7)
    ev("Poisson-Lognormal", thL[:, hi] * p7); ev("NegBin-Gamma", thN[:, hi] * p7, phN)
    R = pd.DataFrame(res); R.to_csv(os.path.join(out, "holdout_year7_scores.csv"), index=False); print(R.round(3).to_string(index=False))
    pd.DataFrame({"cl": cls, "payroll_y1_6": Wv, "claims_y1_6": Sv, "raw_rate": xi.values, "Z_BS": Z.values, "bs_rate": eb.values, "m1_mean": thP.mean(0), "m2_mean": thN.mean(0),
                  "m2_q05": np.quantile(thN, .05, 0), "m2_q95": np.quantile(thN, .95, 0), "s96_mean": thL.mean(0)}).to_csv(os.path.join(out, "class_rate_estimates.csv"), index=False)
    # figures
    hs.apply(); band = hs.composite(hs.NAVY, .28)
    def save(fig, stem):
        try: hs.save_checked(fig, os.path.join(out, stem)); print("VQA clean:", stem)
        except Exception as ex:
            print("VQA NOT clean:", stem, "|", ex); fig.savefig(os.path.join(out, stem + ".pdf")); fig.savefig(os.path.join(out, stem + ".png"), dpi=300)
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.1)); pos = xi.values > 0; xr = np.where(pos, xi.values, 1.0)
    ax[0].scatter(Wv[pos], (eb.values / xr)[pos], s=13, marker="o", facecolor=hs.WHITE, edgecolor=hs.RUST, lw=.9, label="B\u00fchlmann\u2013Straub, K = 313.6")
    ax[0].scatter(Wv[pos], (thN.mean(0) / xr)[pos], s=10, marker="s", color=hs.NAVY, label="NegBin\u2013Gamma posterior mean")
    ax[0].axhline(1, color=hs.GREY, lw=.9); ax[0].set_xscale("log"); ax[0].set_yscale("log"); ax[0].set_xlabel("Class payroll, years 1\u20136"); ax[0].set_ylabel("Estimate \u00f7 raw class rate")
    ax[0].set_title("A. Shrinkage by exposure"); ax[0].legend(loc="upper right")
    lo, up, est = keep["NegBin-Gamma"]; o = np.argsort(est); xx = np.arange(len(o)); ins = ((y >= lo) & (y <= up))[o]; yo = np.maximum(y[o], .3)
    ax[1].fill_between(xx, np.maximum(lo[o], .3), np.maximum(up[o], .3), color=band, lw=0, label="90% predictive interval")
    ax[1].scatter(xx[ins], yo[ins], s=7, color=hs.NAVY, label="Observed, inside (%d)" % ins.sum()); ax[1].scatter(xx[~ins], yo[~ins], s=22, marker="x", color=hs.RUST, lw=1.1, label="Observed, outside (%d)" % (~ins).sum())
    ax[1].set_yscale("log"); ax[1].set_xlabel("Classes ordered by predicted claims"); ax[1].set_ylabel("Year-7 claims (0 drawn at 0.3)"); ax[1].set_title("B. Holdout counts under M2"); ax[1].legend(loc="upper left")
    fig.tight_layout(); save(fig, "fig_shrinkage_holdout"); plt.close(fig)
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.5), sharey=True)
    for a_, nm, c, ttl in zip(ax, ["Buhlmann-Straub", "Poisson-Lognormal", "NegBin-Gamma"], [hs.GREY, hs.RUST, hs.NAVY], ["A. B\u00fchlmann\u2013Straub", "B. Poisson\u2013Lognormal", "C. NegBin\u2013Gamma"]):
        a_.bar(ug[:-1] + .05, hist[nm], width=.088, color=c, edgecolor=hs.INK, lw=.4); a_.axhline(1, color=hs.INK, ls="--", lw=.8); a_.set_title(ttl); a_.set_xlabel("PIT"); a_.set_xticks([0, .25, .5, .75, 1])
    ax[0].set_ylabel("Relative frequency"); fig.tight_layout(); save(fig, "fig_pit_year7"); plt.close(fig)

if __name__ == "__main__": main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ".")
