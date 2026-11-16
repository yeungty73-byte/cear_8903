"""patch_v32.py -- run inside ISYE6420_bayesian/credibility. Appends to the calibration cell a redrawn Figure 3 in which every panel prints its own tests."""
import io, json, sys
ADD = r'''
# [V32] Figure 3 redrawn: each panel prints its own three tests (distance from flat, end bars, upper half), so that the text need not read the bars.
def _pv(p): return "p<0.001" if round(p, 3) < .001 else ("p=%.3f" % p if p < .0995 else "p=%.2f" % p)
_CR = "#9C3B1E"; fig, axs = plt.subplots(1, len(PIT), figsize=(7.2, 2.2), sharey=True); _x = np.arange(10) + .5; _b = lambda a: np.broadcast_to(np.asarray(a, float), (10,))
_top = 1.05 * max(max(float(np.max(v[0][0])), float(np.max(v[0][4]))) for v in PIT.values())
for a_, (nm_, v_) in zip(axs, PIT.items()):
    h_, lo_, up_, slo_, sup_, out_, x2_, p_ = v_[0]; h_ = _b(h_); s_ = CALX[nm_]; c_ = COL.get(nm_, SLATE)
    a_.bar(_x, _b(sup_) - _b(slo_), bottom=_b(slo_), width=1, color=c_, alpha=.13, lw=0, zorder=1); a_.bar(_x, _b(up_) - _b(lo_), bottom=_b(lo_), width=1, color=c_, alpha=.28, lw=0, zorder=2)
    for q_ in range(10): a_.bar(_x[q_], h_[q_], width=.62, facecolor=WHITE if _b(out_)[q_] else c_, edgecolor=INK if q_ in (0, 9) else c_, lw=1.1 if q_ in (0, 9) else .6, hatch="////" if _b(out_)[q_] else None, zorder=3)
    a_.axhline(1, color=INK, lw=.6, zorder=4); a_.axvline(5, color=INK, lw=.5, ls=":", zorder=4); a_.set_xlim(0, 10); a_.set_ylim(0, _top); a_.set_xticks([0, 5, 10]); a_.set_xticklabels(["0", "0.5", "1"]); a_.tick_params(length=2, pad=2)
    for y_, (lab_, val_, pp_) in zip((1.30, 1.17, 1.04), ((r"$X^2=%.1f$", x2_, p_), (r"$H_1+H_{10}=%.2f$", s_["ends"], s_["ends_p"]), (r"$P(u>1/2)=%.2f$", s_["upper"], s_["upper_p"]))):
        a_.text(.5, y_, (lab_ % val_) + "  (" + _pv(pp_) + ")", transform=a_.transAxes, ha="center", va="bottom", fontsize=6.5, color=_CR if pp_ < .05 else SLATE, fontweight="bold" if pp_ < .05 else "normal")
    a_.text(.5, 1.44, nm_, transform=a_.transAxes, ha="center", va="bottom", fontsize=8, fontweight="bold", color=c_)
axs[0].set_ylabel("Relative frequency"); fig.text(.53, .02, r"Probability integral transform $u$, year 7", ha="center", va="bottom")
fig.subplots_adjust(left=.065, right=.995, top=.70, bottom=.185, wspace=.07); fig.savefig("fig_pit_test.pdf")
FIGNUM["pit_drawn"] = "v32"; dump_numbers(); print("Figure 3 redrawn with X2, end bars and upper half printed in each panel")
'''
NB = "ISYE6420_credibility_project.ipynb"
def stop(msg): sys.exit("ABORT, notebook not changed: " + msg)
nb = json.load(io.open(NB, encoding="utf-8")); cells = nb["cells"]; get = lambda i: "".join(cells[i]["source"])
if any("[V32]" in get(i) for i in range(len(cells))): print("OK: notebook already carries the v32 changes"); sys.exit(0)
idx = [i for i in range(len(cells)) if "# Calibration test (Section 6, Figure 3)" in get(i)]
if len(idx) != 1: stop("%d cells contain the calibration test" % len(idx))
s = get(idx[0])
for name in ("[V28]", "CALX[name]", 'FIGNUM["pit"]', "PIT"):
    if name not in s: stop("%r not found in the calibration cell" % name)
cells[idx[0]]["source"] = (s.rstrip("\n") + "\n" + ADD).splitlines(keepends=True); cells[idx[0]]["outputs"] = []; cells[idx[0]]["execution_count"] = None
json.dump(nb, io.open(NB, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False); io.open(NB, "a", encoding="utf-8", newline="\n").write("\n")
print("OK: calibration cell patched for v32")
