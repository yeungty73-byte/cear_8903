"""patch_profilefig_v041.py -- hh_network_profile_fig.py v0.4 -> v0.4.1 (2026-10-15, CEAR v1.0.24). TL's gate run of v0.4 flagged 15 collisions,
every one a glyph pair of the rotated diagonal label (J-S, S-tau, tau-=, ...): pdfplumber on that build reads rotated text glyph by glyph with
overlapping boxes, so rotated text is banned from the figures -- the label is set horizontally above the line. Second, the full-id fix admitted
1030159 (48 dates in 2.75 years) as a seventeenth station; stations with fewer than --minweekdays (20) weekdays in post26 or pre26 are no
longer decomposed, so the sixteen of the caption are the sixteen drawn. Content-anchored; refuses to run twice. Usage: python patch_profilefig_v041.py"""
import sys
F = "hh_network_profile_fig.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.4.1" in t: sys.exit("already v0.4.1 -- nothing done")
A = {
 "ver": 'hh_network_profile_fig.py v0.4 (2026-10-15',
 "rot": '    ax.text(lim * 0.56, lim * 0.60, r"$\\mathrm{JS}_\\tau=\\mathrm{JS}(\\mathrm{yr})$", ha="left", va="bottom", fontsize=7.5, color=C["INK"], rotation=45, rotation_mode="anchor", zorder=2)\n',
 "dec": 'def decompose(P, cls):\n    rows = []\n    for st, g in P.groupby("station"):\n        g = g.set_index("window")\n        if not {"post26", "pre26"} <= set(g.index): continue\n',
 "call": '    D = decompose(P, cls); os.makedirs("met", exist_ok=True)',
 "arg": 'ap.add_argument("--no-gate", action="store_true"); a = ap.parse_args()',
}
for k, a in A.items(): assert t.count(a) == 1, ("anchor", k, t.count(a))
t = t.replace(A["ver"], 'hh_network_profile_fig.py v0.4.1 (no rotated text; --minweekdays 20 filter) (2026-10-15')
t = t.replace(A["rot"], '    ax.text(lim * 0.62, lim * 0.70, r"$\\mathrm{JS}_\\tau=\\mathrm{JS}(\\mathrm{yr})$", ha="right", va="bottom", fontsize=7.5, color=C["INK"], zorder=2)\n')
t = t.replace(A["dec"], 'def decompose(P, cls, minweekdays=20):\n    rows = []\n    for st, g in P.groupby("station"):\n        g = g.set_index("window")\n        if not {"post26", "pre26"} <= set(g.index): continue\n        if "weekdays_n" in g and min(float(g.loc["post26", "weekdays_n"]), float(g.loc["pre26", "weekdays_n"])) < minweekdays: print(f"  {st}: fewer than {minweekdays} weekdays in a window -- not decomposed"); continue\n')
t = t.replace(A["call"], '    D = decompose(P, cls, a.minweekdays); os.makedirs("met", exist_ok=True)')
t = t.replace(A["arg"], 'ap.add_argument("--no-gate", action="store_true"); ap.add_argument("--minweekdays", type=int, default=20); a = ap.parse_args()')
assert "rotation=45" not in t
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_network_profile_fig.py -> v0.4.1")
