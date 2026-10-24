# fig_weekly_cycle.py v0.2 -- 2026-10-23 CEAR v1.0.34 (turn 14, VQA pass after TL's print read: letter-spaced runs, crowded (b) tick labels, a panel title without face validity).
# v0.2: receptors abbreviated OG, WV, HH on the axis (the established abbreviations; the caption spells them); panel (a) titled "The working-week excess" with the quantity named in the axis
# label; panel (b) titled with beta defined as the hourly response of receptor PM2.5 to one sd of heavy count; (b) tick labels are two short tokens (road, receptor) with the long
# E6 ratio moved into the caption; every text element is plain text or short mathtext so pdf.fonttype 42 embeds one serif face and no run is tracked; the hh_style audit gate runs
# after saving and the script exits 1 on any flag, so the figure cannot reach the manuscript unaudited.
# (a) weekday-minus-weekend amplitude A with 95 per cent intervals: receptors in RUST lightness steps on the left axis (ug m-3), counted roads in NAVY steps on the right axis (sd),
#     Tybee as the GREY band and line (the comparator); zero line INK.
# (b) E6 per road x receptor: mean part NAVY bar, profile part RUST bar (whole = mean + profile), the whole as an INK marker with its 95 per cent interval.
# Inputs: met/weekly_amplitude_v1_abclean.csv, met/weekly_structure_e6_v1.csv. Output: fig_weekly_cycle.pdf, 7.2 x 3.0 in.
# Rules: F1 palette only, text >= 7.5 pt, no prose in the panel; F2 lightness steps 0, 0.3, 0.55 toward white; F3 no slash in any label; F4 the audit gate must pass before the file is kept.
import sys, os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt, hh_style
def tint(hexcol, t):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5)); return "#%02X%02X%02X" % tuple(int(round(c + (255 - c) * t)) for c in (r, g, b))
def draw(A, E, out="fig_weekly_cycle.pdf"):
    hh_style.apply(); fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(width_ratios=[1.0, 1.25], wspace=0.55))
    rec = A[A.series.isin(["og", "wv", "hh"])].set_index("series").loc[["og", "wv", "hh"]]; ty = A[A.series == "ty"].iloc[0]; roads = A[A.kind.str.startswith("heavy")].reset_index(drop=True)
    cols = [tint(hh_style.RUST, t) for t in (0.0, 0.3, 0.55)]
    for i, (s, r) in enumerate(rec.iterrows()):
        ax.errorbar(i, r.A, yerr=[[r.A - r.lo], [r.hi - r.A]], fmt="o", color=cols[i], ecolor=cols[i], capsize=3, ms=5, lw=1.2)
    ax.axhspan(ty.lo, ty.hi, color=hh_style.GREY, alpha=0.18, lw=0); ax.axhline(ty.A, color=hh_style.GREY, lw=1.2); ax.axhline(0, color=hh_style.INK, lw=0.8)
    ax.set_xticks([0, 1, 2, 3.7, 4.5, 5.3]); ax.set_xticklabels(["OG", "WV", "HH", "0649", "0107", "0129"])
    for lab in ax.get_xticklabels()[3:]: lab.set_color(hh_style.NAVY)
    ax.set_ylabel("weekday minus weekend, PM2.5 anomaly (ug per cubic m)"); ax.set_title("(a) The working-week excess")
    ax2 = ax.twinx(); ax2.grid(False); rc = [tint(hh_style.NAVY, t) for t in (0.0, 0.3, 0.55)]
    for i, r in roads.iterrows():
        ax2.errorbar(3.7 + 0.8 * i, r.A, yerr=[[r.A - r.lo], [r.hi - r.A]], fmt="s", color=rc[i], ecolor=rc[i], capsize=3, ms=5, lw=1.2)
    ax2.set_ylabel("heavy count, weekday minus weekend (sd)", color=hh_style.NAVY); ax2.tick_params(axis="y", colors=hh_style.NAVY); ax2.set_ylim(0, 1.5); ax.set_xlim(-0.6, 5.9); ax.set_ylim(-1.4, 1.0)
    E = E.copy(); E["road"] = E.road.astype(str).str[-4:]; order = {"og": 0, "wv": 1, "hh": 2}; rorder = {"0649": 0, "0107": 1, "0129": 2}; E = E.sort_values(["receptor", "road"], key=lambda c: c.map(order) if c.name == "receptor" else c.map(rorder)).reset_index(drop=True); y = np.arange(len(E))
    bx.barh(y, E.mean_part, color=tint(hh_style.NAVY, 0.3), height=0.62, label="mean part"); bx.barh(y, E.profile_part, left=E.mean_part, color=tint(hh_style.RUST, 0.15), height=0.62, label="profile part")
    bx.errorbar(E.whole, y, xerr=[E.whole - E.lo, E.hi - E.whole], fmt="o", color=hh_style.INK, ecolor=hh_style.INK, ms=3.5, capsize=2, lw=1.0, label="whole, 95 pct")
    bx.axvline(0, color=hh_style.INK, lw=0.8); bx.set_yticks(y); bx.set_yticklabels([f"{r} {s.upper()}" for r, s in zip(E.road, E.receptor)]); bx.invert_yaxis()
    bx.set_xlabel("weekly share of beta (ug per cubic m per sd)"); bx.set_title("(b) The weekly share of the hourly response")
    bx.legend(loc="lower right", handlelength=1.2); fig.subplots_adjust(left=0.11, right=0.97, bottom=0.17, top=0.9); fig.savefig(out); plt.close(fig); return out
def gate(out):
    """F4: the repository hh_style.audit row judged by hh_style.flagged; a sandbox copy without flagged() falls back to the count columns."""
    row = hh_style.audit([out])[0]
    bad = hh_style.flagged(row) if hasattr(hh_style, "flagged") else any(v for k, v in row.items() if k not in ("fig", "w_in", "h_in", "fonts", "text_colours_off_palette", "sans", "cm_or_stix", "parchment"))
    print("VQA:", "FLAGGED" if bad else "clean"); return not bad
if __name__ == "__main__":
    A = pd.read_csv("met/weekly_amplitude_v1_abclean.csv"); E = pd.read_csv("met/weekly_structure_e6_v1.csv"); out = draw(A, E); print("wrote", out)
    if not gate(out): sys.exit(1)
