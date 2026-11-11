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
