r"""hh_style.py v0.2.1 -- 2026-10-12 CEAR v1.0.19 (v0.2 + one fix). The one figure style for the repository (Palette 20 Denim).
v0.2.1: --audit's tick-gap test ignores touching spans (one label split by the extractor) and reports only real gaps under 2 pt; _hex accepts every colour form pdfminer emits -- a bare float (gray), a 1-tuple (gray), a 3-tuple (RGB), a 4-tuple (CMYK);
  v0.2 assumed a sequence and TL's pdfplumber (newer pdfminer) returned a float for the gray strokes of the grid, which stopped --audit.
v0.2 closes two leaks found by auditing the fifteen shipped PDFs with pdfplumber:
  * xtick.labelcolor / ytick.labelcolor were not pinned, so a host matplotlibrc (the sandbox's sets both to #13343B and the page to
    #F3F3EE) coloured the tick labels of Figs 6, 7 and 11 teal and gave the parchment ground; v0.1's apply() began with rcdefaults(),
    but hh_figures_v3 imported it inside try/except and ran without it when the module was absent. apply() now pins every colour
    key matplotlib exposes for text, ticks, legends and the page, and v3 fails loudly if this module is missing.
  * mathtext: \mathsf{} set `ty' in DejaVu Sans inside a serif figure; mathtext.sf/rm/it/bf are pinned to DejaVu Serif faces.
audit(paths) is the print-side VQA on finished PDFs: fonts, upright glyphs under 7.5 pt, text colours off the palette, words outside
the page, pairwise word collisions, tick-label gaps under 2 pt on a shared baseline, parchment ground. Run before Overleaf.
Lightness rule (Bertin's `value' variable): one hue family in lightness steps = one kind of thing at different weights; grey = the
comparator or history against which the measured series is read; a hue-opposed pair = two states of one variable (day/night).
Usage: import hh_style; hh_style.apply()       python hh_style.py --audit fig_*.pdf       python hh_style.py  (rc audit only)
"""
import sys, glob, itertools, re
import matplotlib
WHITE, INK, PARCH = "#FFFFFF", "#14141A", "#DDE3F2"
NAVY, RUST, SAGE, ORCHID, TEAL, GREY, AMBER = "#2B3F7A", "#9C3B1E", "#4A6B3A", "#93286B", "#0A6458", "#8C8C86", "#B4763C"
PALETTE = {WHITE, INK, PARCH, NAVY, RUST, SAGE, ORCHID, TEAL, GREY, AMBER, "#000000"}
MIN_PT = 7.5
RC = {"figure.facecolor": WHITE, "axes.facecolor": WHITE, "savefig.facecolor": WHITE, "savefig.edgecolor": WHITE,
      "legend.facecolor": WHITE, "legend.edgecolor": WHITE, "legend.labelcolor": INK, "figure.edgecolor": WHITE, "savefig.transparent": False,
      "font.family": "DejaVu Serif", "mathtext.fontset": "custom", "mathtext.rm": "DejaVu Serif", "mathtext.it": "DejaVu Serif:italic",
      "mathtext.bf": "DejaVu Serif:bold", "mathtext.sf": "DejaVu Serif", "mathtext.tt": "DejaVu Sans Mono", "mathtext.cal": "DejaVu Serif:italic",
      "mathtext.fallback": "stixsans", "font.size": MIN_PT,
      "text.color": INK, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
      "xtick.labelcolor": INK, "ytick.labelcolor": INK, "axes.labelsize": MIN_PT, "xtick.labelsize": MIN_PT, "ytick.labelsize": MIN_PT,
      "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlecolor": NAVY, "axes.titlepad": 6,
      "axes.grid": True, "grid.color": PARCH, "grid.linewidth": 0.9, "axes.axisbelow": True, "axes.prop_cycle": matplotlib.cycler(color=[NAVY, RUST, SAGE, ORCHID, GREY, AMBER]),
      "legend.frameon": False, "legend.fontsize": MIN_PT, "pdf.fonttype": 42, "savefig.dpi": 300,
      "figure.autolayout": False, "figure.constrained_layout.use": False}

def apply():
    import matplotlib.pyplot as plt
    plt.rcdefaults(); changed = {}
    for k, v in RC.items():
        if plt.rcParams.get(k) != v: changed[k] = (plt.rcParams.get(k), v); plt.rcParams[k] = v
    return changed

def rc_audit():
    import matplotlib.pyplot as plt
    print("matplotlibrc in effect:", matplotlib.matplotlib_fname())
    print("host values before apply():", {k: plt.rcParams[k] for k in ("figure.facecolor", "axes.facecolor", "xtick.labelcolor", "ytick.labelcolor", "text.color", "font.family")})
    ch = apply(); print("keys changed by apply():", sorted(ch))

def _hex(c):
    """pdfminer reports a colour as a float (gray), a 1-tuple (gray), a 3-tuple (RGB) or a 4-tuple (CMYK); all become #RRGGBB."""
    if c is None: return None
    if isinstance(c, (int, float)): c = (c, c, c)
    try:
        c = tuple(float(v) for v in c)
    except (TypeError, ValueError):
        return None
    if len(c) == 1: c = c * 3
    if len(c) == 4: c = tuple((1 - v) * (1 - c[3]) for v in c[:3])
    if len(c) < 3: return None
    return "#%02X%02X%02X" % tuple(int(round(min(max(v, 0.0), 1.0) * 255)) for v in c[:3])

def audit(paths, verbose=True, gap_pt=2.0):
    import pdfplumber, logging; logging.getLogger("pdfminer").setLevel(logging.ERROR)
    rows = []
    for f in paths:
        with pdfplumber.open(f) as pdf:
            pg = pdf.pages[0]; W, H = pg.width, pg.height
            words = pg.extract_words(extra_attrs=["fontname", "size", "non_stroking_color", "upright"], keep_blank_chars=True)
            up = [w for w in words if w["upright"]]
            fonts = sorted({w["fontname"].split("+")[-1] for w in words})
            small = [(w["text"][:18], round(w["size"], 1)) for w in up if w["size"] < MIN_PT - 0.1 and not re.fullmatch(r"[\d.,\u2212-]+", w["text"].strip()) and len(w["text"].strip()) > 1]
            off = [w["text"][:18] for w in up if w["x0"] < -0.5 or w["top"] < -0.5 or w["x1"] > W + 0.5 or w["bottom"] > H + 0.5]
            coll, tight = [], []
            for a, b in itertools.combinations(up, 2):
                ix = min(a["x1"], b["x1"]) - max(a["x0"], b["x0"]); iy = min(a["bottom"], b["bottom"]) - max(a["top"], b["top"])
                if ix > 1.0 and iy > 1.0: coll.append((a["text"][:18], b["text"][:18]))
                elif abs(a["top"] - b["top"]) < 1.0 and -gap_pt < ix < -0.3 and a["size"] == b["size"]: tight.append   # a real gap under 2 pt; touching spans (ix ~ 0) are one label split by the extractor((a["text"][:18], b["text"][:18], round(-ix, 1)))
            tcol = {_hex(w.get("non_stroking_color")) for w in words} - {None}
            dcol = {}
            for r in pg.rects + pg.curves + pg.lines:
                for k in ("stroking_color", "non_stroking_color"):
                    h = _hex(r.get(k))
                    if h: dcol[h] = dcol.get(h, 0) + 1
            parch = [c for c in dcol if c in ("#EDE6D6", "#F3F3EE", "#F5F0E1", "#FAF6EA")]
            row = dict(fig=f, w_in=round(W / 72, 2), h_in=round(H / 72, 2), fonts=";".join(fonts), sans=any("Sans" in x and "Mono" not in x for x in fonts),
                       cm_or_stix=any(x.startswith(("Cm", "STIX")) for x in fonts), n_small=len(small), n_offpage=len(off), n_collisions=len(coll), n_tight=len(tight),
                       text_colours_off_palette=";".join(sorted(tcol - PALETTE)), parchment=bool(parch))
            rows.append(row)
            if verbose:
                flags = [k for k in ("sans", "cm_or_stix", "parchment") if row[k]] + [f"{k}={row[k]}" for k in ("n_small", "n_offpage", "n_collisions", "n_tight") if row[k]]
                print(f"{f:34s} {row['w_in']}x{row['h_in']} in  fonts={row['fonts']}  {'OK' if not flags and not row['text_colours_off_palette'] else 'FLAG ' + ' '.join(flags)}")
                for lab, v in (("small upright text", small), ("off page", off), ("collisions", coll), ("tick gap < %.0f pt" % gap_pt, tight)):
                    if v: print(f"    {lab}:", v[:6])
                if row["text_colours_off_palette"]: print("    text colours off palette:", row["text_colours_off_palette"])
    return rows

if __name__ == "__main__":
    if "--audit" in sys.argv:
        pats = sys.argv[sys.argv.index("--audit") + 1:] or ["fig_*.pdf"]
        audit(sorted(set(sum([glob.glob(p) for p in pats], []))))
    else:
        rc_audit()
