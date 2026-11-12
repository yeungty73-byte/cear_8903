"""patch_v20.py -- run inside ISYE6420_bayesian/credibility. Edits ISYE6420_credibility_project.ipynb in place (cells are found by their text, never by number):
Figure 1 (left label and S96 row no longer clipped), Figure 2 (panel A as one small panel per estimator; panel B judged against a reference simulated from each forecast),
Figure 3 (p printed consistently; bars outside the band recorded), two added checks (phi held large; M3 with wider priors), the PyMC comparison computed and not typed,
table numbers and the opening note corrected. All numbers that the report quotes from these cells go to fig_v20_numbers.json."""
import io, json, sys
FIG2 = r'''# Shrinkage and test-year intervals (Figure 2)  [FIG2-V20: one small panel per estimator in A; in B each forecast is judged against 2,000 year-7 data sets drawn from itself]
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator
pos = G.xi > 0; xr = np.where(pos, G.xi, 1.0)
EST = {"Baseline": eb, "M1": M1["th"].mean(0), "S96": thL.mean(0), "M2": M2["th"].mean(0), "M3": M3["th"].mean(0)}; MK = {"M1": "^", "S96": "v", "M2": "D", "M3": "s"}
fig = plt.figure(figsize=(7.2, 2.75)); gA = fig.add_gridspec(2, 3, left=.075, right=.475, top=.895, bottom=.165, wspace=.07, hspace=.12); axA = []
for j_, nm_ in enumerate(EST):
    a_ = fig.add_subplot(gA[j_ // 3, j_ % 3]); axA.append(a_); a_.axhline(1, color=INK, lw=.6, zorder=1)
    a_.scatter(G.Wv[pos], (EST["Baseline"] / xr)[pos], s=9 if nm_ == "Baseline" else 7, marker="o", facecolor="none", edgecolor=COL["Baseline"] if nm_ == "Baseline" else "#B9BDC2", lw=.7 if nm_ == "Baseline" else .5, zorder=2)
    if nm_ != "Baseline": a_.scatter(G.Wv[pos], (EST[nm_] / xr)[pos], s=7, marker=MK[nm_], color=COL[nm_], lw=0, zorder=3)
    a_.set_xscale("log"); a_.set_yscale("log"); a_.set_xlim(1.5, 2.5e5); a_.set_ylim(.11, 9); a_.xaxis.set_major_locator(FixedLocator([1e1, 1e3, 1e5])); a_.xaxis.set_minor_locator(NullLocator())
    a_.yaxis.set_major_locator(FixedLocator([.2, .5, 1, 2, 5])); a_.yaxis.set_minor_locator(NullLocator()); a_.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "%g" % v))
    a_.tick_params(labelleft=j_ % 3 == 0, labelbottom=j_ >= 2, length=2, pad=2); a_.text(.05, .93, nm_, transform=a_.transAxes, ha="left", va="top", fontweight="bold", color=COL[nm_] if nm_ != "S96" else BARK)
fig.text(.275, .955, "A. Shrinkage by exposure", ha="center", va="center", fontsize=9, fontweight="bold", color=NAVY); fig.text(.275, .035, "Class payroll, years 1\u20136", ha="center", va="center")
fig.text(.012, .53, "Estimate \u00f7 raw class rate", ha="center", va="center", rotation=90)
fig.text(.412, .305, "Pale rings: the\nbaseline, repeated\nfor comparison.\nLine: no shrinkage.", ha="center", va="center", fontsize=6.5, linespacing=1.2)
def covref(mm, r, lo, up, seed=31, n=2000):
    """Coverage of the forecast's own 90% intervals over n year-7 data sets drawn from the forecast: each data set uses one joint draw of the parameters, so the classes are not treated as independent."""
    rg = np.random.default_rng(seed); j = rg.integers(0, mm.shape[0], n); rb = None if r is None else np.broadcast_to(r, mm.shape)
    Ys = rg.poisson(mm[j]) if r is None else rg.negative_binomial(rb[j], rb[j] / (rb[j] + mm[j])); cv = ((Ys >= lo) & (Ys <= up)).sum(1)
    return [int(v) for v in np.quantile(cv, [.025, .975])], float(cv.mean()), cv
FC = [("No pooling", R["No pooling"], np.clip(G.xi[hi] * p7, 1e-12, None)[None, :], None), ("Baseline", R["Baseline"], (eb[hi] * p7)[None, :], None), ("M1", R["M1"], M1["th"][:, hi] * p7, None),
      ("S96", R["S96"], thL[:, hi] * p7, None), ("M2", Q["M2"], m2, M2["d"][:, None] + 0 * m2), ("M3", Q["M3"], m3, m3 / M3["d"][:, None])]
axB = fig.add_axes([.605, .165, .235, .73]); rk = np.empty(len(G.y), int); rk[np.argsort(G.p7)] = np.arange(len(G.y)); binom = [int(v) for v in stats.binom.ppf([.025, .975], len(G.y), .9)]; COV = {}
for i_, (nm_, F_, mm_, r_) in enumerate(FC):
    ab_, be_ = G.y > F_["up"], G.y < F_["lo"]; c_ = int(len(G.y) - ab_.sum() - be_.sum()); acc_, mean_, cv_ = covref(mm_, r_, F_["lo"], F_["up"]); ok_ = acc_[0] <= c_ <= acc_[1]
    COV[nm_] = dict(cover=c_, above=int(ab_.sum()), below=int(be_.sum()), retained=bool(ok_), accept=acc_, mean=mean_, p_low=float((1 + (cv_ <= c_).sum()) / (len(cv_) + 1)))
    axB.scatter(rk[ab_], np.full(ab_.sum(), i_ - .17), marker="^", s=12, color=INK, lw=0, label="Count above the interval" if i_ == 0 else None)
    axB.scatter(rk[be_], np.full(be_.sum(), i_ + .17), marker="v", s=12, facecolor=WHITE, edgecolor=INK, lw=.6, label="Count below the interval" if i_ == 0 else None)
    axB.text(1.03, i_, "%d  (%d\u2013%d)" % (c_, *acc_), transform=axB.get_yaxis_transform(), va="center", ha="left", color=SLATE if ok_ else INK, fontweight="normal" if ok_ else "bold")
axB.text(1.03, -1.45, "Covered of %d (95%%\nrange if calibrated);\nbold: outside it" % len(G.y), transform=axB.get_yaxis_transform(), va="center", ha="left", fontsize=6.5, linespacing=1.15)
axB.set_yticks(range(len(FC))); axB.set_yticklabels([n for n, *_ in FC]); axB.set_ylim(len(FC) - .45, -2.35); axB.tick_params(axis="y", length=0); axB.set_xlim(-3, len(G.y) + 2)
axB.set_xlabel("Test classes ordered by year-7 payroll"); axB.set_title("B. Misses of the 90% interval"); axB.legend(loc="upper left", ncol=1, handletextpad=.2, borderaxespad=.25, labelspacing=.3)
fig.savefig("fig_shrinkage_holdout.pdf")
pull = {m: np.abs(np.log(EST[m] / xr))[pos] for m in EST}
FIGNUM.update(npos=int(pos.sum()), ntest=int(len(G.y)), binom=binom, coverage=COV, further={m: int((pull["Baseline"] > pull[m]).sum()) for m in EST if m != "Baseline"}, med_pull={m: float(np.median(pull[m])) for m in pull}); dump_numbers()
print("Figure 2: classes with a claim %d | coverage, with the 95%% range of the same count over 2,000 data sets drawn from the forecast (binomial range for comparison %s):" % (FIGNUM["npos"], binom))
for m, v in COV.items(): print("    %-10s covered %d | above %d, below %d | simulated range %d-%d, mean %.1f, Pr(count <= observed) %.4f | %s" % (m, v["cover"], v["above"], v["below"], *v["accept"], v["mean"], v["p_low"], "retained" if v["retained"] else "rejected"))
print("          classes that the baseline moves further than the model: %s | median |log ratio|: %s" % (FIGNUM["further"], {m: round(v, 4) for m, v in FIGNUM["med_pull"].items()}))
'''
NB = "ISYE6420_credibility_project.ipynb"
def stop(msg): sys.exit("ABORT, notebook not changed: " + msg)
nb = json.load(io.open(NB, encoding="utf-8")); cells = nb["cells"]; get = lambda i: "".join(cells[i]["source"])
if any("[V20]" in get(i) for i in range(len(cells))): print("OK: notebook already carries the v20 changes"); sys.exit(0)
def find(marker):
    idx = [i for i in range(len(cells)) if marker in get(i)]
    if len(idx) != 1: stop("%d cells contain %r" % (len(idx), marker))
    return idx[0]
def put(i, s):
    cells[i]["source"] = s.splitlines(keepends=True)
    if cells[i]["cell_type"] == "code": cells[i]["outputs"] = []; cells[i]["execution_count"] = None
def sub(i, old, new, n=1):
    s = get(i)
    if s.count(old) != n: stop("expected %d of %r in cell %d, found %d" % (n, old[:60], i, s.count(old)))
    put(i, s.replace(old, new))
def between(i, a, b, new):
    s = get(i); x = s.find(a); y = s.find(b, x)
    if x < 0 or y < 0 or s.count(a) != 1: stop("block %r ... %r not found in cell %d" % (a[:40], b[:40], i))
    put(i, s[:x] + new + s[y + len(b):])

# --- opening note and table numbers
i = find("# How Much Credibility?\n\nISYE 6420")
sub(i, "The whole notebook takes about ten minutes and needs only numpy, pandas, scipy and matplotlib.",
    "The whole notebook takes about half an hour on a laptop and needs numpy, pandas, scipy and matplotlib; the last section also needs PyMC and ArviZ and skips itself if they are absent. [V20]")
sub(i, "The three figures are also saved as PDF files in the working directory.", "The three figures are saved as PDF files in the working directory, and the numbers quoted in their captions as fig_v20_numbers.json.")
i = find("## 4. Prediction of year 7"); sub(i, "Table 6 (portfolio total), Table 7 (who pays)", "Table 7 (portfolio total), Table 8 (who pays)")
i = find("# Year-7 scores (Table 5)"); sub(i, "# Year-7 scores (Table 5), portfolio total (Table 6), and who pays", "# Year-7 scores (Table 5), portfolio total (Table 7), and who pays (Table 8)")

# --- sampler: the dispersion can be held fixed (used once, for the check against M1); one colour per estimator
i = find("def fit(S, kind, seed=1")
sub(i, 'dstep=.2, prior_sd=2.0, level="gamma"):', 'dstep=.2, prior_sd=2.0, level="gamma", fixd=None):')
sub(i, "d = q.normal(c0, .5, C)\n", "d = q.normal(c0, .5, C); d = d if fixd is None else np.full(C, float(fixd))   # fixd: log dispersion held fixed\n")
sub(i, "d = np.where(u, d2, d); cur = cll(lt, d) + pth(lt, h1, h2)", "d = np.where(u, d2, d) if fixd is None else d; cur = cll(lt, d) + pth(lt, h1, h2)")
sub(i, '"#8C8C86", "#BFC9E4", "#FFFFFF"\n', '"#8C8C86", "#BFC9E4", "#FFFFFF"\nAMBER, PLUM, SLATE, BARK = "#C9963E", "#7A5A8C", "#5A6670", "#8A5A3E"\n'
       'COL = {"No pooling": GREY, "Baseline": SLATE, "M1": RUST, "S96": AMBER, "M2": SAGE, "M3": NAVY}   # one colour per estimator in every figure\n'
       'plt.rcParams["figure.autolayout"] = False   # the figures below place their own axes\n')

# --- fits: the check against M1, and the numbers of Section 4 kept for the report
i = find("# Fits (Table 2 of the report)")
put(i, get(i).rstrip("\n") + """
M2f = fit(G, "quad", fixd=np.log(1e6)); print("check: M2 with phi held at 1e6 gives mu %.4f, alpha %.3f | M1 grid gives mu %.4f, alpha %.3f" % (M2f["mu"].mean(), M2f["al"].mean(), M1["gm"], M1["ga"]))
_e = {nm: [int(ess(F["O"][:, :, k + j])[0]) for j in range(3)] for nm, F in (("M2", M2), ("M3", M3))}; _tau = float(ess(M3["O"][:, :, k + 1])[1])
V20 = dict(forced=[float(M2f["mu"].mean()), float(M2f["al"].mean()), float(M1["gm"]), float(M1["ga"])], wall=[float(tq), float(tl)], ess=_e, tau_alpha=_tau, n_keep=int(M3["O"].shape[0] * C), evals=int(M3["count"]),
           rhat={"M2": float(max(rhat(M2["O"][:, :, j]) for j in range(k + 3))), "M3": float(max(rhat(M3["O"][:, :, j]) for j in range(k + 3))), "S96": float(rhL)},
           K_M1=[float(M1["gK"])] + [float(v) for v in np.quantile(M1["al"] / M1["mu"], [.025, .975])])
""")

# --- Figure 1
i = find("gaussian_kde")
sub(i, "from scipy.stats import gaussian_kde\n", "from scipy.stats import gaussian_kde   # [FIG1-V20]\nimport json\n")
between(i, "rows = [(\"Moment estimate, all resamples\"", "fig.savefig(\"fig_K_bootstrap.pdf\")", """rows = [("Moment estimate, all resamples", Kb, INK, INK), ("class 125 absent", Kb[~has], PLUM, PLUM), ("class 125 present", Kb[has], SLATE, SLATE),
        ("M1 posterior", K1, COL["M1"], COL["M1"]), ("S96 posterior", KS, COL["S96"], BARK), ("M3 posterior", K3, COL["M3"], COL["M3"])]
XL = (6, 3000); fig, ax = plt.subplots(figsize=(7.2, 2.3)); gx = np.linspace(np.log10(XL[0]), np.log10(XL[1]), 400); ax.axvspan(q3[0], q3[2], color=NAVY, alpha=.10, lw=0)
for i_, (lab_, v_, col_, tcol_) in enumerate(rows):
    d_ = gaussian_kde(np.log10(v_))(gx); d_ = .42 * d_ / d_.max(); ax.fill_between(10 ** gx, i_ - d_, i_ + d_, color=col_, alpha=.5, lw=0)
    lo_, md_, up_ = np.quantile(v_, [.025, .5, .975]); ax.plot([lo_, up_], [i_, i_], color=tcol_, lw=1.6, solid_capstyle="butt"); ax.plot([md_], [i_], "o", mfc=WHITE, mec=tcol_, mew=1, ms=4)
    txt_ = "%.0f (%.0f, %.0f)" % (md_, lo_, up_) + ("; %.1f%% \\u2264 %.0f" % (100 * sh(v_, q3[2]), q3[2]) if i_ < 3 else "")
    ax.text(1.015, i_, txt_, transform=ax.get_yaxis_transform(), va="center", ha="left", color=tcol_)
ax.plot([K0], [0], "D", color=INK, ms=4); ax.text(1.015, -1.0, "Median (95% interval); share of\\nresamples at or below the upper\\nlimit of the M3 band", transform=ax.get_yaxis_transform(), va="center", ha="left", fontsize=6.5, linespacing=1.15)
ax.set_yticks(range(6)); ax.set_yticklabels([r[0] for r in rows]); ax.set_ylim(5.6, -1.75); ax.tick_params(axis="y", length=0); ax.set_xscale("log"); ax.set_xlim(*XL); ax.set_xlabel(r"Credibility constant $K$")
fig.subplots_adjust(left=.255, right=.725, top=.98, bottom=.20); fig.savefig("fig_K_bootstrap.pdf")""")
sub(i, "absent=float(1 - has.mean()))\n", "absent=float(1 - has.mean()))\nFIGNUM.update(V20)\ndef dump_numbers(): json.dump(FIGNUM, open(\"fig_v20_numbers.json\", \"w\"), indent=1)   # rewritten after every section that adds to it\n")

# --- Figure 3
i = find("# Calibration test (Section 6, Figure 3)")
sub(i, '(eb[hi] * p7)[None, :]), GREY)', '(eb[hi] * p7)[None, :]), COL["Baseline"])')
sub(i, 'r"$p\\ =\\ %.3f$" % p', '(r"$p<0.001$" if round(p, 3) < .001 else r"$p=%.3f$" % p)')
put(i, get(i).rstrip("\n") + """
FIGNUM["pit"] = {nm: dict(x2=float(v[0][6]), p=float(v[0][7]), outside=[int(b) + 1 for b in np.where(v[0][5])[0]], heights=[round(float(x), 2) for x in v[0][0]]) for nm, v in PIT.items()}   # [FIG3-V20]
print("bars outside the simultaneous band (1 = lowest PIT):", {nm: v["outside"] for nm, v in FIGNUM["pit"].items()})
""")

# --- Figure 2 (whole cell)
i = find("FIG2-V18"); put(i, FIG2)

# --- sensitivity: the wider priors applied to M3 as well
i = find("# Further sensitivity: wider priors")
put(i, get(i).rstrip("\n") + """
M3w = fit(G, "lin", prior_sd=5.0); a = M3w["th"][:, G.hi] * G.p7; Sw3 = score(G, "M3, prior sd 5", a, a / M3w["d"][:, None])
print("M3: largest relative change in a class mean when the prior sd goes from 2 to 5: %.3f | K %s" % (np.abs(M3w["th"].mean(0) / M3["th"].mean(0) - 1).max(), qs((1 + M3w["d"]) * M3w["al"] / M3w["mu"])))
FIGNUM["sens"] = dict(m2_change=float(np.abs(M2w["th"].mean(0) / base - 1).max()), m2_log=[float(Q["M2"]["log"]), float(Sw["log"])], m3_change=float(np.abs(M3w["th"].mean(0) / M3["th"].mean(0) - 1).max()),
                      m3_log=[float(Q["M3"]["log"]), float(Sw3["log"])], m3_K=float(((1 + M3w["d"]) * M3w["al"] / M3w["mu"]).mean())); dump_numbers()
""")

# --- PyMC: both sides of the comparison computed here
i = find("PYMC-CROSSCHECK")
between(i, '    print("PyMC: delta %.3f, K %.1f, year-7 log score %.2f | hand-written sampler:', '_ls))', """    _f = lambda v: [float(np.mean(v))] + [float(x) for x in np.quantile(v, [.025, .975])]; _hK = (1 + M3["d"]) * M3["al"] / M3["mu"]
    FIGNUM["pymc"] = dict(delta=_f(_dl), K=_f(_g("K").reshape(-1)), log=float(_ls), h_delta=_f(M3["d"]), h_K=_f(_hK), h_log=float(Q["M3"]["log"]), draws=int(_dl.size),
                          div=int(idata_pm.sample_stats["diverging"].sum()), rhat=float(_s["r_hat"].max()), ess=float(_s["ess_bulk"].min())); dump_numbers()
    _p = FIGNUM["pymc"]; print("posterior mean (95%% interval)  PyMC: delta %.3f (%.3f, %.3f), K %.1f (%.1f, %.1f), year-7 log score %.2f | hand-written sampler (the fit of Table 2): delta %.3f (%.3f, %.3f), K %.1f (%.1f, %.1f), log score %.2f"
                            % (*_p["delta"], *_p["K"], _p["log"], *_p["h_delta"], *_p["h_K"], _p["h_log"]))""")

json.dump(nb, io.open(NB, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False); io.open(NB, "a", encoding="utf-8", newline="\n").write("\n")
print("OK: notebook patched for v20 (%d cells)" % len(cells))
