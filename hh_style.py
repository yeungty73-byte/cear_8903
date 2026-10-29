r"""hh_style.py v0.3.1 (glyph-level VQA: letter-spaced runs by median em gap, glyph overlap, prose walls; --gate exits 1 on any flag; the v0.2.1
tick-gap test, whose append had been swallowed by a trailing comment, restored) -- v0.2.1 -- 2026-10-12 CEAR v1.0.19. The one figure style for the repository (Palette 20 Denim).
audit(paths) is the print-side VQA on finished PDFs: fonts, upright glyphs under 7.5 pt, text colours off the palette, words outside
the page, pairwise word collisions, tick-label gaps under 2 pt on a shared baseline, parchment ground, letter-spaced runs (median
inter-glyph gap > 0.12 em), glyph overlap (< -0.06 em), prose walls (> 12 words on one baseline). Run before Overleaf.
Lightness rule (Bertin's `value' variable): one hue family in lightness steps = one kind of thing at different weights; grey = the
comparator or history against which the measured series is read; a hue-opposed pair = two states of one variable (day/night).
Usage: import hh_style; hh_style.apply()   python hh_style.py --audit fig_*.pdf   python hh_style.py --gate fig_*.pdf   python hh_style.py (rc audit)
"""
import sys, glob, itertools, re
import matplotlib
WHITE, INK, PARCH = "#FFFFFF", "#14141A", "#DDE3F2"
NAVY, RUST, SAGE, ORCHID, TEAL, GREY, AMBER = "#2B3F7A", "#9C3B1E", "#4A6B3A", "#93286B", "#0A6458", "#8C8C86", "#B4763C"
PALE, PALECRIM, PALESAT = "#DCE9D3", "#F3DED6", "#EFD6EA"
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

def _lin(c):
    c = c / 255.0; return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
def luminance(hexcol):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5)); return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)
def contrast(a, b):
    """WCAG 2 contrast ratio between two #RRGGBB colours (>= 3:1 is the non-text graphics floor, 1.4.11)."""
    la, lb = luminance(a), luminance(b); la, lb = max(la, lb), min(la, lb); return (la + 0.05) / (lb + 0.05)
def composite(fg, alpha, bg=WHITE):
    """#RRGGBB of fg at opacity alpha over bg -- what the eye sees of a wash."""
    f = [int(fg[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(bg[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(int(round(alpha * x + (1 - alpha) * y)) for x, y in zip(f, b))
def wash_choice(marks, candidates=(PARCH, PALE, PALESAT, PALECRIM), alphas=(0.35, 0.5, 0.65, 0.8), grid=PARCH, floor=3.0):
    """Pick the (wash, alpha) whose composite keeps every mark colour at >= floor contrast and stays distinguishable from the grid
    (contrast to grid >= 1.08); among those, the highest minimum mark contrast. Returns (wash, alpha, composite, table)."""
    rows = []
    for w in candidates:
        for a in alphas:
            comp = composite(w, a); cs = {m: contrast(m, comp) for m in marks}
            rows.append((w, a, comp, min(cs.values()), contrast(comp, grid), cs))
    ok = [r for r in rows if r[3] >= floor and r[4] >= 1.08]
    best = max(ok, key=lambda r: (round(r[3], 1), r[4])) if ok else max(rows, key=lambda r: r[3])
    return best[0], best[1], best[2], rows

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

def kerning(pg, em_wide=0.12, em_tight=-0.06, wall_words=12, chain_em=0.6):
    """v0.3 glyph-level VQA. Chars on one baseline are chained into runs (gap < chain_em); inside a run every inter-glyph gap is
    measured in em of its font size. Word spaces stay inside a run, so the MEDIAN gap is the statistic: wide = a run whose median gap
    exceeds em_wide (letter-spaced / tracked text); tight = any gap below em_tight (glyph overlap); walls = baselines carrying more than
    wall_words alphabetic words (prose in a figure that belongs in the caption). Returns (wide, tight, walls) as lists of (text, measure)."""
    ch = sorted([c for c in pg.chars if c.get("upright", True) and c["text"].strip()], key=lambda c: (round(c["top"], 1), c["x0"]))
    runs, cur = [], []
    for c in ch:
        if cur and abs(c["top"] - cur[-1]["top"]) < 0.6 and -0.5 * c["size"] <= c["x0"] - cur[-1]["x1"] < chain_em * c["size"]: cur.append(c)
        else:
            if len(cur) >= 4: runs.append(cur)
            cur = [c]
    if len(cur) >= 4: runs.append(cur)
    wide, tight = [], []
    for r in runs:
        gaps = [(b["x0"] - a["x1"]) / max(a["size"], 1e-6) for a, b in zip(r, r[1:])]
        txt = "".join(c["text"] for c in r)[:18]
        med = sorted(gaps)[len(gaps) // 2]
        if med > em_wide: wide.append((txt, round(med, 3)))
        if min(gaps) < em_tight: tight.append((txt, round(min(gaps), 3)))
    lines = {}
    for w in pg.extract_words(keep_blank_chars=False):
        if re.search(r"[A-Za-z]{2,}", w["text"]): lines.setdefault(round(w["top"]), []).append(w["text"])   # numeric tick rows are not prose
    walls = [(" ".join(v)[:40], len(v)) for v in lines.values() if len(v) > wall_words]
    return wide, tight, walls

def audit(paths, verbose=True, gap_pt=2.0):
    import pdfplumber, logging; logging.getLogger("pdfminer").setLevel(logging.ERROR)
    paths = list(paths)
    if not paths: raise ValueError('No PDFs selected for audit')
    rows = []
    for f in paths:
        with pdfplumber.open(f) as pdf:
            for page_number, pg in enumerate(pdf.pages, 1):
                W, H = pg.width, pg.height
                words = pg.extract_words(extra_attrs=["fontname", "size", "non_stroking_color", "upright"], keep_blank_chars=True)
                up = [w for w in words if w["upright"]]
                wide, overlap, walls = kerning(pg)
                fonts = sorted({w["fontname"].split("+")[-1] for w in words})
                small = [(w["text"][:18], round(w["size"], 1)) for w in up if w["size"] < MIN_PT - 0.1 and not re.fullmatch(r"[\d.,\u2212-]+", w["text"].strip()) and len(w["text"].strip()) > 1]
                off = [w["text"][:18] for w in up if w["x0"] < -0.5 or w["top"] < -0.5 or w["x1"] > W + 0.5 or w["bottom"] > H + 0.5]
                coll, tight = [], []
                for a, b in itertools.combinations(up, 2):
                    ix = min(a["x1"], b["x1"]) - max(a["x0"], b["x0"]); iy = min(a["bottom"], b["bottom"]) - max(a["top"], b["top"])
                    if ix > 1.0 and iy > 1.0: coll.append((a["text"][:18], b["text"][:18]))
                    elif abs(a["top"] - b["top"]) < 1.0 and -gap_pt < ix < -0.3 and a["size"] == b["size"]: tight.append((a["text"][:18], b["text"][:18], round(-ix, 1)))
                tcol = {_hex(w.get("non_stroking_color")) for w in words} - {None}
                dcol = {}
                for r in pg.rects + pg.curves + pg.lines:
                    for k in ("stroking_color", "non_stroking_color"):
                        h = _hex(r.get(k))
                        if h: dcol[h] = dcol.get(h, 0) + 1
                parch = [c for c in dcol if c in ("#EDE6D6", "#F3F3EE", "#F5F0E1", "#FAF6EA")]
                row = dict(fig=f, page=page_number, w_in=round(W / 72, 2), h_in=round(H / 72, 2), fonts=";".join(fonts), sans=any("Sans" in x and "Mono" not in x for x in fonts),
                           cm_or_stix=any(x.startswith(("Cm", "STIX")) for x in fonts), n_small=len(small), n_offpage=len(off), n_collisions=len(coll), n_tight=len(tight),
                           n_wide=len(wide), n_overlap=len(overlap), n_walls=len(walls), text_colours_off_palette=";".join(sorted(tcol - PALETTE)), parchment=bool(parch))
                rows.append(row)
                if verbose:
                    flags = [k for k in ("sans", "cm_or_stix", "parchment") if row[k]] + [f"{k}={row[k]}" for k in ("n_small", "n_offpage", "n_collisions", "n_tight", "n_wide", "n_overlap", "n_walls") if row[k]]
                    print(f"{f:34s} {row['w_in']}x{row['h_in']} in  fonts={row['fonts']}  {'OK' if not flags and not row['text_colours_off_palette'] else 'FLAG ' + ' '.join(flags)}")
                    for lab, v in (("small upright text", small), ("off page", off), ("collisions", coll), ("tick gap < %.0f pt" % gap_pt, tight), ("letter-spaced runs (em)", wide), ("glyph overlap (em)", overlap), ("prose walls (words)", walls)):
                        if v: print(f"    {lab}:", v[:6])
                    if row["text_colours_off_palette"]: print("    text colours off palette:", row["text_colours_off_palette"])
    return rows
def flagged(row):
    return bool(row["sans"] or row["cm_or_stix"] or row["parchment"] or row["text_colours_off_palette"] or any(row[x] for x in ("n_small", "n_offpage", "n_collisions", "n_tight", "n_wide", "n_overlap", "n_walls")))

def save_checked(fig, stem, dpi=300):
    'Automated print QA precedes PDF/PNG replacement; not human visual QA.'
    from pathlib import Path
    import os, tempfile
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.figure_candidate_', dir=stem.parent) as td:
        pdf = Path(td) / (stem.name + '.pdf')
        png = Path(td) / (stem.name + '.png')
        fig.savefig(pdf)
        fig.savefig(png, dpi=dpi)
        rows = audit([str(pdf)])
        if not rows or any(flagged(row) for row in rows):
            raise ValueError('Automated PDF QA failed; existing figure retained: ' + str(stem))
        os.replace(pdf, stem.parent / (stem.name + '.pdf'))
        os.replace(png, stem.parent / (stem.name + '.png'))
    return rows

if __name__ == "__main__":
    if "--audit" in sys.argv or "--gate" in sys.argv:
        key = "--audit" if "--audit" in sys.argv else "--gate"; pats = [p for p in sys.argv[sys.argv.index(key) + 1:] if not p.startswith("--")] or ["fig_*.pdf"]
        rows = audit(sorted(set(sum([glob.glob(p) for p in pats], [])))); bad = [r["fig"] for r in rows if flagged(r)]
        print("VQA:", "clean" if not bad else "FLAGGED " + ", ".join(bad))
        if "--gate" in sys.argv and bad: sys.exit(1)
    else:
        rc_audit()
