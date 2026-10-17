r"""hh_decision.py v0.1 (2026-10-17, CEAR v1.0.28) -- the decision rule drawn inside a figure.
Every figure states its rule (tab:programme: accept iff Pr(H1|y) >= 0.95, reject iff <= 0.05) with one of three marks:
  gauge(fig, rect, pr, hyp)       a posterior gauge: [0, 1] bar with reject, unresolved and accept zones and a marker at
                                  Pr(H1|y); its label is the verdict word, so the eye gets the conclusion from position
  threshold(ax, v, axis, text)    a decision threshold (e.g. MDI, ratio 1, switching gain) with its meaning as text
  zone(ax, x, y, kind)            a shaded decision region (kind in accept, clock, conflict, none)
Colours from hh_palette_v2: accept bbemerald, reject pwrose, unresolved ttcream; marker ink. Text stays on white or cream
(contrast >= 4.5:1)."""
import matplotlib.patches as mp
try:
    import hh_palette_v2 as P
    EMER, ROSE, CREAM, INK, GOLD = P.EMER, P.ROSE, P.CREAM, P.INK, P.GOLD
except Exception:
    EMER, ROSE, CREAM, INK, GOLD = "#3E6B3E", "#F57C86", "#E8E2D0", "#14141A", "#C9A25E"
def verdict(pr, accept=0.95, reject=0.05):
    return "accept" if pr >= accept else ("reject" if pr <= reject else "unresolved")
def gauge(fig, rect, pr, hyp, accept=0.95, reject=0.05, fs=6.8):
    ax = fig.add_axes(rect); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    for x0, x1, c, a in ((0, reject, ROSE, 0.55), (reject, accept, CREAM, 1.0), (accept, 1, EMER, 0.75)):
        ax.add_patch(mp.Rectangle((x0, 0.35), x1 - x0, 0.3, color=c, alpha=a, lw=0))
    ax.plot([pr, pr], [0.22, 0.78], color=INK, lw=1.6); ax.plot(pr, 0.5, marker="v", color=INK, ms=4)
    v = verdict(pr, accept, reject)
    ax.text(0, 0.95, f"Pr({hyp} | y) = {pr:.3f}  " + r"$\Rightarrow$" + f"  {v}", fontsize=fs, va="top", ha="left", color=INK)
    for x in (reject, accept): ax.text(x, 0.05, f"{x:g}", fontsize=fs - 1.2, ha="center", va="bottom", color=INK)
    return ax, v
def threshold(ax, v, axis="y", text=None, color=None, fs=6.8):
    c = color or INK
    if axis == "y":
        ax.axhline(v, color=c, lw=0.9, ls=(0, (4, 2)))
        if text: ax.text(ax.get_xlim()[1], v, " " + text, fontsize=fs, va="bottom", ha="right", color=c)
    else:
        ax.axvline(v, color=c, lw=0.9, ls=(0, (4, 2)))
        if text: ax.text(v, ax.get_ylim()[1], " " + text, fontsize=fs, va="top", ha="left", color=c, rotation=90)
def zone(ax, x, y, kind="accept"):
    c, a = {"accept": (EMER, 0.16), "clock": (GOLD, 0.20), "conflict": (ROSE, 0.18), "none": (CREAM, 1.0)}[kind]
    ax.fill_between(list(x), y[0], y[1], color=c, alpha=a, lw=0, zorder=0)
