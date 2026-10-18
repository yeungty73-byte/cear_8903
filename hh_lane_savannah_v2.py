#!/usr/bin/env python
r"""hh_lane_savannah_v2.py v0.2.3 (2026-10-18, CEAR v1.0.30) -- beside v0.1 (hh_lane_savannah.py) and cear_lane_validate.py.
Scope: Savannah census urbanised area (CUA) of the Lane et al. (2022) block file, not the municipal City of Savannah; strata A-D and the
ungraded blocks N. cear_lane_validate.py owns extraction and the 60-cell workbook gate.
Identity K (Kitagawa 1955, exact): Delta = sum_s (pi_B,s - pi_W,s)(m_B,s + m_W,s)/2  +  sum_s (pi_B,s + pi_W,s)/2 (m_B,s - m_W,s),
w_b,r = PHOLC_b n_b,r, PHOLC as supplied (88 blocks with fractions below one kept).
X2 (before any random weight): point terms equal met/lane2022_savannah_five_stratum_contributions_v1.csv within 1e-6, and the A-D core
gives NO2 0.2132; a miss stops the run.
E2 (reweighting sensitivity, not a spatial model): Dirichlet(1,...,1) weights on block groups (GEOID[:12]), then tracts (GEOID[:11]);
robustness to reweighting the CUA, conditional on the 2010 enumeration and CACES; no claim of independence between neighbours and no
exposure error. D1, fixed before the run: the tract form is reported when its interval is wider than 1.5 x the block-group one.
E3 (assumed exposure-error scenarios): x_b exp(e_t), e_t ~ N(0, s^2), one draw per tract shared by all its blocks and allocation rows,
independent across tracts, independent across pollutants unless --shared-pollutants, s in {0.05, 0.10, 0.20} chosen, not estimated;
no prediction bias represented. Phrase: the term is stable, or not, under these scenarios.
Rule (dr:grade): Pr(term > 0) >= 0.95 supported, <= 0.05 contradicted, else unresolved; graded only if stable under all three E3 scenarios.
Figure (fig_lane_split), by the figure dialectic. Primary purpose: Identity K, i.e. which stratum supplies the between and the within
term. Auxiliaries: N's negative between term; the D-grade NO2 reversal. Titles annotate the proof each panel instantiates (Identity K,
its within kernel) and carry no arithmetic; numbers live in the caption and the panel. Legend below the axes, as in hh_figures_v3.py;
the layout QA of hh_figures_v3.py (text outside the canvas, text over text, legend over axes) withholds the file.
Usage: python hh_lane_savannah_v2.py decompose [--blocks FILE] [--draws 2000] | fig | --selftest"""
import argparse, glob, os, sys
import numpy as np, pandas as pd
GRADES = ("A", "B", "C", "D"); STRATA = GRADES + ("N",); BENCH = "met/lane2022_savannah_five_stratum_contributions_v1.csv"; SCEN = (0.05, 0.10, 0.20)
def find_blocks(given=None):
    if given: return given
    c = sorted(glob.glob("met/lane2022_validation/run_*/*block_rows*.csv")) + sorted(glob.glob("open_data/HOLC_2022/savannah_*block*.csv"))
    if not c: sys.exit("no Savannah block file: run cear_lane_validate.py first or pass --blocks")
    return c[-1]
def W(S, r, extra): return S.PHOLC.astype(float).values * S[r].astype(float).values * extra
def split(S, x, extra, strata=STRATA):
    g = S.grade.values; wb, ww = W(S, "black", extra), W(S, "white", extra)
    pb = np.array([wb[g == s].sum() for s in strata]); pw = np.array([ww[g == s].sum() for s in strata])
    mb = np.array([(wb[g == s] * x[g == s]).sum() / max(pb[i], 1e-12) for i, s in enumerate(strata)])
    mw = np.array([(ww[g == s] * x[g == s]).sum() / max(pw[i], 1e-12) for i, s in enumerate(strata)])
    pb, pw = pb / pb.sum(), pw / pw.sum()
    return dict(gap=float((pb * mb).sum() - (pw * mw).sum()), between=float(((pb - pw) * (mb + mw) / 2).sum()), within=float((((pb + pw) / 2) * (mb - mw)).sum()))
def x2(S, bench=BENCH, tol=1e-6):
    B = pd.read_csv(bench); out = []
    for pol, g in B.groupby("pollutant"):
        k = split(S, S[pol].astype(float).values, np.ones(len(S)))
        for term, ref in (("gap", g.between_contribution.sum() + g.within_contribution.sum()), ("between", g.between_contribution.sum()), ("within", g.within_contribution.sum())):
            out.append(dict(pollutant=pol, term=term, ours=k[term], benchmark=ref, abs_err=abs(k[term] - ref), passes=abs(k[term] - ref) <= tol))
    return pd.DataFrame(out)
def draws(S, n, unit, caces_sd=0.0, shared=False, seed=11):
    rng = np.random.default_rng(seed); gid = S.GEOID.astype(str).str.zfill(15)
    u, inv = np.unique(gid.str[:unit].values, return_inverse=True); t, tinv = np.unique(gid.str[:11].values, return_inverse=True)
    core = S.grade.isin(GRADES).values; rows = []
    for it in range(n + 1):
        extra = (np.ones(len(u)) if it == 0 else rng.dirichlet(np.ones(len(u))) * len(u))[inv]
        e = rng.normal(0, caces_sd, len(t)) if (caces_sd > 0 and it > 0) else np.zeros(len(t))
        for pol in ("no2", "pm25"):
            if caces_sd > 0 and it > 0 and not shared and pol == "pm25": e = rng.normal(0, caces_sd, len(t))
            x = S[pol].astype(float).values * np.exp(e)[tinv]; a = split(S, x, extra); c = split(S[core], x[core], extra[core], GRADES)
            rows.append(dict(draw=it, pollutant=pol, cua_gap=a["gap"], cua_between=a["between"], cua_within=a["within"],
                             core_gap=c["gap"], core_between=c["between"], core_within=c["within"]))
    return pd.DataFrame(rows)
def summarise(D, label):
    out = []
    for pol, g in D.groupby("pollutant"):
        g0, gb = g[g.draw == 0].iloc[0], g[g.draw > 0]
        for c in [c for c in g.columns if c not in ("draw", "pollutant")]:
            v = gb[c]; p = float((v > 0).mean())
            out.append(dict(pollutant=pol, form=label, estimand=c, point=float(g0[c]), lo=float(v.quantile(.025)), hi=float(v.quantile(.975)), Pr_pos=p,
                            verdict="supported" if p >= .95 else ("contradicted" if p <= .05 else "unresolved")))
    return pd.DataFrame(out)
def decompose(S, n, shared=False):
    L = [summarise(draws(S, n, 12), "E2 block group"), summarise(draws(S, n, 11), "E2 tract")]
    L += [summarise(draws(S, n, 11, s, shared), f"E3 tract s={s:.2f}") for s in SCEN]; T = pd.concat(L)
    P = T.pivot_table(index=["pollutant", "estimand"], columns="form", values=["lo", "hi", "verdict"], aggfunc="first"); R = []
    for (pol, est), r in P.iterrows():
        wbg = r[("hi", "E2 block group")] - r[("lo", "E2 block group")]; wtr = r[("hi", "E2 tract")] - r[("lo", "E2 tract")]
        unit = "E2 tract" if wtr > 1.5 * wbg else "E2 block group"; v = r[("verdict", unit)]
        stable = all(r[("verdict", f"E3 tract s={s:.2f}")] == v for s in SCEN)
        R.append(dict(pollutant=pol, estimand=est, D1_ratio=wtr / max(wbg, 1e-12), unit=unit, verdict=v, stable_under_E3=stable,
                      graded=v if stable else "unresolved (not stable under the E3 scenarios)"))
    return T, pd.DataFrame(R)
def qa(fig, name, gap_px=6):
    """Layout QA in the form of hh_figures_v3.qa: text outside the canvas, text over text, legend over an axes, crowded tick labels."""
    import matplotlib
    fig.canvas.draw(); r = fig.canvas.get_renderer(); Wd, Ht = fig.bbox.width, fig.bbox.height; bad = []
    legs = list(fig.legends) + [ax.get_legend() for ax in fig.axes if ax.get_legend()]; legtxt = {id(t) for lg in legs for t in lg.get_texts()}
    texts = [t for t in fig.findobj(matplotlib.text.Text) if t.get_visible() and t.get_text().strip() and (t.axes is not None or t in fig.texts or id(t) in legtxt)]
    bb = [(t, t.get_window_extent(r)) for t in texts]
    area = lambda a, b: max(0, min(a.x1, b.x1) - max(a.x0, b.x0)) * max(0, min(a.y1, b.y1) - max(a.y0, b.y0))
    bad += [f"out-of-figure {t.get_text()[:30]!r}" for t, b in bb if b.x0 < -2 or b.y0 < -2 or b.x1 > Wd + 2 or b.y1 > Ht + 2]
    bad += [f"overlap {bb[i][0].get_text()[:20]!r} {bb[j][0].get_text()[:20]!r}" for i in range(len(bb)) for j in range(i + 1, len(bb)) if area(bb[i][1], bb[j][1]) > 4]
    for lg in legs:
        lb = lg.get_window_extent(r)
        if any(area(lb, ax.get_window_extent(r)) > 4 for ax in fig.axes): bad.append("legend over axes")
    for m in bad: print(f"QA {name}: {m}")
    return len(bad)
def fig(src=BENCH, out="fig_lane_split"):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.patches import Patch; from matplotlib.lines import Line2D; import hh_style as S
    S.apply(); C = pd.read_csv(src); order = list(STRATA)[::-1]; y = np.arange(len(order))
    f, ax = plt.subplots(1, 3, figsize=(7.2, 3.0), gridspec_kw=dict(width_ratios=[1, 1, 0.85], wspace=0.42, left=0.06, right=0.985, top=0.88, bottom=0.30))
    for k, (pol, unit, title) in enumerate((("no2", "ppb", r"(a) NO$_2$: Identity K"), ("pm25", r"$\mu$g m$^{-3}$", r"(b) PM$_{2.5}$: Identity K"))):
        g = C[C.pollutant == pol].set_index("grade").reindex(order); a = ax[k]
        a.barh(y + 0.19, g.between_contribution, 0.36, color=S.NAVY); a.barh(y - 0.19, g.within_contribution, 0.36, color=S.RUST)
        a.axvline(0, color=S.INK, lw=0.8); a.set_yticks(y); a.set_yticklabels(order); a.set_xlabel(f"term of the gap, {unit}"); a.set_title(title, loc="left")
    a = ax[2]
    for pol, mk, col, face in (("no2", "o", S.INK, S.INK), ("pm25", "s", S.GREY, "white")):
        g = C[C.pollutant == pol].set_index("grade").reindex(order)
        a.plot(g.conditional_gap, y + (0.12 if pol == "no2" else -0.12), mk, color=col, mfc=face, mec=col, mew=1.2, ms=5, ls="none")
    a.axvline(0, color=S.INK, lw=0.8); a.set_yticks(y); a.set_yticklabels(order); a.set_xlabel(r"$m_{\mathrm{B},s}-m_{\mathrm{W},s}$")
    a.set_title(r"(c) kernel of the within term", loc="left")
    for b in ax:
        for sp in ("top", "right"): b.spines[sp].set_visible(False)
    f.legend([Patch(fc=S.NAVY), Patch(fc=S.RUST), Line2D([], [], marker="o", color=S.INK, ls="none", ms=5), Line2D([], [], marker="s", color=S.GREY, mfc="white", mew=1.2, ls="none", ms=5)],
             ["between strata", "within strata", r"NO$_2$", r"PM$_{2.5}$"], loc="lower center", bbox_to_anchor=(0.5, 0.01), ncol=4, handlelength=1.6, columnspacing=1.6)
    if qa(f, out): print(out, "layout violations; not saved"); plt.close(f); return False
    f.savefig(out + ".pdf"); f.savefig(out + ".png", dpi=300); plt.close(f); print("wrote", out + ".pdf/.png")
    if hasattr(S, "audit"): S.audit([out + ".pdf"])
    return True
def selftest():
    import tempfile
    rng = np.random.default_rng(3); rows = []
    for bg in range(400):
        s = rng.choice(list(STRATA), p=[.05, .1, .2, .15, .5]); base = {"A": 7.4, "B": 7.6, "C": 8.5, "D": 8.4, "N": 5.0}[s] + rng.normal(0, .3)
        for b in range(5):
            tot = int(rng.integers(10, 80)); fb = float(np.clip({"A": .2, "B": .3, "C": .6, "D": .8, "N": .25}[s] + rng.normal(0, .2), 0, 1)); bl = int(tot * fb)
            rows.append(dict(GEOID=f"13051{bg // 8:06d}{bg % 10}{b:03d}", grade=s, PHOLC=1.0, black=bl, white=tot - bl, total=tot, no2=base + .8 * fb + rng.normal(0, .1), pm25=10 + rng.normal(0, .05)))
    S = pd.DataFrame(rows); k = split(S, S.no2.values, np.ones(len(S))); assert abs(k["between"] + k["within"] - k["gap"]) < 1e-9
    d = tempfile.mkdtemp(); bp = os.path.join(d, "b.csv"); bl = []
    for pol in ("no2", "pm25"):
        kk = split(S, S[pol].values, np.ones(len(S))); bl.append(dict(pollutant=pol, grade="A", between_contribution=kk["between"], within_contribution=kk["within"]))
    pd.DataFrame(bl).to_csv(bp, index=False); assert x2(S, bp).passes.all()
    pd.DataFrame([dict(bl[0], between_contribution=bl[0]["between_contribution"] + 1e-4), bl[1]]).to_csv(bp, index=False); assert not x2(S, bp).passes.all()
    T, R = decompose(S, 120); R = R.set_index(["pollutant", "estimand"])
    assert R.loc[("no2", "cua_between"), "graded"] == "supported" and R.loc[("no2", "cua_within"), "graded"] == "supported", R
    assert R.loc[("pm25", "cua_gap"), "graded"] != "supported"
    print("selftest ok: Identity K exact (%.3f = %.3f + %.3f); X2 passes on the benchmark and fails at +1e-4; planted NO2 terms supported and stable "
          "under three E3 scenarios; null PM2.5 not supported" % (k["gap"], k["between"], k["within"]))
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["decompose", "fig"]); ap.add_argument("--blocks"); ap.add_argument("--draws", type=int, default=2000)
    ap.add_argument("--shared-pollutants", action="store_true"); a = ap.parse_args(); os.makedirs("met", exist_ok=True)
    if a.cmd == "fig": sys.exit(0 if fig() else 1)
    p = find_blocks(a.blocks); S = pd.read_csv(p, dtype={"GEOID": str}); print("blocks from", p, len(S), "rows")
    S["grade"] = S.grade.astype(str).str.strip().str.upper().where(lambda g: g.isin(STRATA), "N")
    X = x2(S); X.to_csv("met/lane2022_savannah_x2_v2.csv", index=False); print(X.to_string(index=False))
    core = S.grade.isin(GRADES); c = split(S[core], S.no2.astype(float).values[core], np.ones(int(core.sum())), GRADES)
    print("core NO2 split: %.4f = %.4f + %.4f" % (c["gap"], c["between"], c["within"]))
    if not X.passes.all() or abs(c["gap"] - 0.2132) > 5e-5: print("X2 FAIL: benchmark not reproduced; E2 and E3 not run"); sys.exit(2)
    T, R = decompose(S, a.draws, a.shared_pollutants); T.to_csv("met/lane2022_savannah_decomp5_draws_v2.csv", index=False); R.to_csv("met/lane2022_savannah_decomp5_v2.csv", index=False)
    pd.set_option("display.width", 240); print(R.round(3).to_string(index=False))
