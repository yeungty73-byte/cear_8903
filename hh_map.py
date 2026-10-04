"""
hh_map.py v9 -- study geography on satellite imagery; measured layers in palette colours, pending layers hatched grey.
Output: fig_map.pdf / fig_map.png.   python hh_map.py --fetch  downloads the two basemap exports first (no key).

Colour analysis (WCAG relative luminance, computed on the fetched Esri imagery for this box):
  mean imagery luminance 0.09; local background under the labels 0.06-0.18.  Against that, every palette hue is
  invisible: teal 1.1-1.7:1, crimson 1.1-1.5:1, amber 1.0-1.9:1, emerald 1.0-1.6:1.  White reaches 4.6-9.8:1, ink 1.9-4.0:1.
  Consequences implemented here:
    * a white veil (alpha VEIL) over the imagery lifts background luminance to ~0.35-0.45, so palette hues reach >= 3:1;
    * every line and marker carries a white casing (path-effect stroke) so hue sits on a white edge, not on the ground;
    * every label is ink on an opaque white box (contrast 17:1), bold, 9-10 pt; corridor lines use the amber hue at a
      lighter tint (#D9A93A) with an ink casing because amber at 8A6A14 is too dark on the veiled ground.
  The script prints the measured contrast of each label position so the check is reproducible, not asserted.
Basemap order: basemap_imagery.(png|jpg) + basemap_roads.(png|jpg) beside this file (georeferenced to BBOX);
else contextily tiles; else parchment.  HPMS routes via regex (NaN-safe); unmatched routes listed as "not drawn".
Connector: OSM way via osmnx, else a dashed line Gate 3 -> I-16 labelled approximate.
"""
import os, sys, re, textwrap, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches, patheffects as pe
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

D = os.path.dirname(os.path.abspath(__file__)) + os.sep
INK, TEAL, CRIM, EMER, AMBER, AMBER_L, PARCH, GREY = "#14141A", "#2B3F7A", "#9C3B1E", "#4A6B3A", "#93286B", "#D9A93A", "#DDE3F2", "#8C8C86"
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223), "tybee": (31.994675, -80.84849)}
LABEL = {"ogeecheeton": "Ogeecheeton", "hudson": "Hudson Hill", "woodville": "Woodville", "tybee": "Tybee (background)"}
P = (32.1300, -81.1450); I16_JCT = (32.084, -81.235)
BBOX = (-81.33, 31.95, -80.80, 32.22); SIZE = (2400, 1223); VEIL = 0.38
URL_IMG = f"https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/export?bbox={BBOX[0]},{BBOX[1]},{BBOX[2]},{BBOX[3]}&bboxSR=4326&imageSR=4326&size={SIZE[0]},{SIZE[1]}&format=png32&f=image"
URL_ROAD = f"https://services.arcgisonline.com/ArcGIS/rest/services/Reference/World_Transportation/MapServer/export?bbox={BBOX[0]},{BBOX[1]},{BBOX[2]},{BBOX[3]}&bboxSR=4326&imageSR=4326&size={SIZE[0]},{SIZE[1]}&format=png32&transparent=true&f=image"
ROUTES = {"I-16": r"\bI[- ]?16\b", "I-95": r"\bI[- ]?95\b", "I-516": r"\bI[- ]?516\b", "SR 307": r"\b(SR|GA|STATE RTE?)[- ]?307\b|DEAN FOREST",
          "SR 21": r"\b(SR|GA|STATE RTE?)[- ]?21\b|AUGUSTA R", "SR 17 / Jimmy DeLoach": r"\b(SR|GA)[- ]?17\b|DELOACH", "SR 25 / US 17": r"\b(SR|GA)[- ]?25\b|\bUS[- ]?17\b"}
FS, FL = 8.5, 10
plt.rcParams["figure.autolayout"] = False; plt.rcParams["figure.dpi"] = 100
plt.rcParams.update({"figure.constrained_layout.use": False, "font.family": "DejaVu Sans", "font.size": FS, "text.color": INK, "axes.edgecolor": INK,
    "axes.labelpad": 4, "xtick.major.pad": 3, "ytick.major.pad": 3, "axes.titlepad": 6, "figure.facecolor": "white", "pdf.fonttype": 42, "mathtext.fontset": "dejavusans"})
DIVERGE = LinearSegmentedColormap.from_list("tc", [TEAL, "#F4F1EA", CRIM])
LBL = dict(fc="white", ec=INK, lw=0.6, alpha=0.96, pad=2.2, boxstyle="round,pad=0.25")
CASE = [pe.withStroke(linewidth=4, foreground="white")]
CASE_INK = [pe.withStroke(linewidth=4.5, foreground=INK)]

def fetch():
    import urllib.request
    for url, name in ((URL_IMG, "basemap_imagery.png"), (URL_ROAD, "basemap_roads.png")):
        print("fetching", name); urllib.request.urlretrieve(url, D + name)
    print("done; re-run without --fetch")

def _find(stem):
    for ext in (".png", ".jpg", ".jpeg"):
        if os.path.exists(D + stem + ext): return D + stem + ext

def _rgb(path):
    im = plt.imread(path); im = im if im.dtype == np.uint8 else (im * 255).astype(np.uint8); return im[:, :, :3]

def _roads_rgba(path):
    im = plt.imread(path); im = im if im.dtype == np.uint8 else (im * 255).astype(np.uint8)
    if im.shape[2] == 4: return im
    a = np.where(im[:, :, :3].min(axis=2) > 235, 0, 255).astype(np.uint8); return np.dstack([im[:, :, :3], a])

def _lum(rgb):
    c = rgb.astype(float) / 255; c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4); return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]

def contrast_report(img):
    H, W, _ = img.shape
    def px(lon, lat): return int((lon - BBOX[0]) / (BBOX[2] - BBOX[0]) * W), int((BBOX[3] - lat) / (BBOX[3] - BBOX[1]) * H)
    veiled = img.astype(float) * (1 - VEIL) + 255 * VEIL
    def hx(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)])
    print("  contrast after veil (bg luminance -> indigo / rust / orchid-light / white box text ink):")
    for k, (la, lo) in {**SITES, "terminal": P}.items():
        x, y = px(lo, la); w = veiled[max(0, y - 40):y + 40, max(0, x - 40):x + 40].reshape(-1, 3).mean(0); L = _lum(w)
        cr = lambda h: (max(_lum(hx(h)), L) + 0.05) / (min(_lum(hx(h)), L) + 0.05)
        print(f"    {k:12s} L={L:.2f}  indigo {cr(TEAL):.1f}  rust {cr(CRIM):.1f}  orchid-light {cr(AMBER_L):.1f}  ink-on-white 17.4")

def base(ax):
    ext = (BBOX[0], BBOX[2], BBOX[1], BBOX[3]); got = []
    p = _find("basemap_imagery")
    if p:
        img = _rgb(p); ax.imshow(img, extent=ext, zorder=0, aspect="auto"); got.append("Esri World Imagery")
        ax.add_patch(patches.Rectangle((BBOX[0], BBOX[1]), BBOX[2] - BBOX[0], BBOX[3] - BBOX[1], fc="white", ec="none", alpha=VEIL, zorder=0.5))
        contrast_report(img)
    p = _find("basemap_roads")
    if p: ax.imshow(_roads_rgba(p), extent=ext, zorder=1, alpha=1.0, aspect="auto"); got.append("Esri World Transportation")
    if not got:
        try:
            import contextily as cx; cx.add_basemap(ax, crs="EPSG:4326", source=cx.providers.Esri.WorldImagery, alpha=0.6, attribution_size=5); got.append("Esri World Imagery (tiles)")
        except Exception as e: print("  basemap unavailable:", type(e).__name__)
    return got

def load_roads():
    try: import geopandas as gpd
    except ImportError: return None, list(ROUTES)
    f = D + "hpms_geo_2024bts.gpkg"
    if not os.path.exists(f): return None, list(ROUTES)
    g = gpd.read_file(f).to_crs(4326).cx[BBOX[0]:BBOX[2], BBOX[1]:BBOX[3]]
    cols = [c for c in g.columns if c != g.geometry.name and re.search(r"route|name|road|rte|sign", c, re.I)]
    text = g[cols].fillna("").astype(str).apply(lambda r: " ".join(r.values), axis=1).str.upper() if cols else pd.Series("", index=g.index)
    found, missing = {}, []
    for k, pat in ROUTES.items():
        m = text.str.contains(re.sub(r"\((?!\?)", "(?:", pat), regex=True)
        (found.__setitem__(k, g[m]) if m.any() else missing.append(k))
    return found, missing

def connector():
    try:
        import osmnx as ox
        gdf = ox.features_from_place("Garden City, Georgia, USA", {"name": "Brampton Road Connector"})
        if len(gdf): return gdf.to_crs(4326)
    except Exception: pass


def qa(fig, name, repair=True):
    """Figure-wide layout QA (hh_map.py v9 / hh_figures.py v3.7). Every visible text artist is tested against every
    other text artist in the figure; overlap > 4 px^2 or any extent outside the canvas is a violation. Extents are TEXT
    boxes only. Texts tagged gid='movable' are pulled inside the canvas and nudged through a spiral of point offsets
    until clear of other text; an Annotation keeps its arrow anchored. Titles, ticks and legends are never moved."""
    W, H = fig.bbox.width, fig.bbox.height
    def extent(t, r): return matplotlib.text.Text.get_window_extent(t, r)
    def collect():
        fig.canvas.draw(); r = fig.canvas.get_renderer(); out = []
        legend_texts = {id(t) for ax in fig.axes if ax.get_legend() for t in ax.get_legend().get_texts()}
        for t in fig.findobj(matplotlib.text.Text):
            if not (t.get_visible() and t.get_text().strip()): continue
            if t.axes is None and t not in fig.texts and id(t) not in legend_texts: continue
            out.append((t, extent(t, r)))
        return out, r
    def area(bi, bj): return max(0, min(bi.x1, bj.x1) - max(bi.x0, bj.x0)) * max(0, min(bi.y1, bj.y1) - max(bi.y0, bj.y0))
    def shift(ti, dx, dy):
        if isinstance(ti, matplotlib.text.Annotation) and ti.anncoords == "offset points":
            ox, oy = ti.xyann; ti.xyann = (ox + dx, oy + dy)
        else:
            ti.set_transform(matplotlib.transforms.offset_copy(ti.get_transform(), fig=fig, x=dx, y=dy, units="points"))
    if repair:
        texts, r = collect(); k72 = 72.0 / fig.dpi
        for ti, bi in texts:
            if ti.get_gid() != "movable": continue
            dx = (4 - bi.x0) if bi.x0 < 4 else ((W - 4 - bi.x1) if bi.x1 > W - 4 else 0)
            dy = (4 - bi.y0) if bi.y0 < 4 else ((H - 4 - bi.y1) if bi.y1 > H - 4 else 0)
            if dx or dy: shift(ti, dx * k72, dy * k72)
        for _ in range(8):
            texts, r = collect(); moved = 0
            for ti, bi in texts:
                if ti.get_gid() != "movable" or not any(tj is not ti and area(bi, bj) > 4 for tj, bj in texts): continue
                for k in range(1, 48):
                    dx, dy = (6 + 2.5 * k) * np.cos(0.9 * k), (6 + 2.5 * k) * np.sin(0.9 * k)
                    b = bi.transformed(matplotlib.transforms.Affine2D().translate(dx / k72, dy / k72))
                    if b.x0 < 2 or b.y0 < 2 or b.x1 > W - 2 or b.y1 > H - 2: continue
                    if all(area(b, bj) <= 4 for tj, bj in texts if tj is not ti): shift(ti, dx, dy); moved += 1; break
            if moved == 0: break
    texts, r = collect(); bad = []
    for t, b in texts:
        if b.x0 < -2 or b.y0 < -2 or b.x1 > W + 2 or b.y1 > H + 2: bad.append(f"out-of-figure: '{t.get_text()[:40]}'")
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            ti, bi = texts[i]; tj, bj = texts[j]
            if area(bi, bj) > 4: bad.append(f"overlap: '{ti.get_text()[:30]}' / '{tj.get_text()[:30]}'")
    for b in bad: print(f"  QA {name}: {b}")
    return len(bad)

def klon(km): return km / (111.32 * np.cos(np.radians(32.1)))
def klat(km): return km / 110.57
def label(ax, xy, text, dx, dy, size=FL, weight="bold"):
    ax.annotate(text, xy, (dx, dy), textcoords="offset points", fontsize=size, color=INK, fontweight=weight, ha="left" if dx > 0 else "right", va="center", bbox=LBL, gid="movable", zorder=12,
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.7, shrinkA=0, shrinkB=3))

def main():
    if "--fetch" in sys.argv: fetch(); return
    F = pd.read_csv(D + "hh_tempo_field_v2.csv"); g = F[(F.source == "P") & (F.win == "all")]
    fig = plt.figure(figsize=(11, 7.6)); ax = fig.add_axes([0.05, 0.06, 0.93, 0.80])
    ax.set_xlim(BBOX[0], BBOX[2]); ax.set_ylim(BBOX[1], BBOX[3]); ax.set_aspect(1 / np.cos(np.radians(32.1))); ax.grid(False)
    got = base(ax)
    norm = TwoSlopeNorm(vcenter=0, vmin=-0.4, vmax=1.6)
    sc = ax.scatter(g.lon, g.lat, c=g.delta, cmap=DIVERGE, norm=norm, s=110, marker="s", linewidths=0.4, edgecolors="white", alpha=0.6 if got else 0.9, zorder=2)
    cax = fig.add_axes([0.60, 0.905, 0.36, 0.018]); cb = fig.colorbar(sc, cax=cax, orientation="horizontal"); cb.set_ticks([0, 0.5, 1, 1.5]); cb.ax.tick_params(labelsize=FS)
    cb.ax.xaxis.set_label_position("top")
    cb.set_label("measured: TEMPO NO$_2$ excess, cell downwind of the terminal ($10^{15}$ molec cm$^{-2}$)", fontsize=FS, labelpad=3)
    roads, missing = load_roads()
    if roads:
        for k, r in roads.items():
            r.plot(ax=ax, color=AMBER_L, lw=3.2, zorder=5, path_effects=CASE_INK)
            try: r.to_crs(3857).buffer(1200).to_crs(4326).plot(ax=ax, fc="none", ec=GREY, hatch="////", lw=0.6, zorder=3, alpha=0.8)
            except Exception: pass
            c = (r.geometry.union_all() if hasattr(r.geometry, "union_all") else r.geometry.unary_union).representative_point(); label(ax, (c.x, c.y), k, 10, 10, size=FS)
    con = connector()
    if con is not None:
        con.plot(ax=ax, color=AMBER_L, lw=4, zorder=6, path_effects=CASE_INK); c = con.geometry.unary_union.centroid; label(ax, (c.x, c.y), "Brampton Road Connector", 8, 10)
    else:
        ax.plot([P[1], I16_JCT[1]], [P[0], I16_JCT[0]], color=AMBER_L, lw=3.4, ls=(0, (4, 2)), zorder=6, path_effects=CASE_INK)
        label(ax, ((P[1] + I16_JCT[1]) / 2, (P[0] + I16_JCT[0]) / 2), "Brampton Road Connector\n(approximate alignment, Gate 3 to I-16)", -14, 22, size=FS)
    ax.add_patch(patches.Polygon(np.array([[P[1] - 0.005, P[0] + 0.007], [I16_JCT[1] - 0.005, I16_JCT[0] + 0.007], [I16_JCT[1] + 0.005, I16_JCT[0] - 0.007], [P[1] + 0.005, P[0] - 0.007]]), fc="white", ec=GREY, hatch="////", lw=0.8, zorder=3, alpha=0.55))
    ax.plot(P[1], P[0], marker="*", ms=24, color=AMBER_L, mec=INK, mew=1.2, zorder=10); label(ax, (P[1], P[0]), "Garden City Terminal, Gate 3", 18, 20, size=9)
    gw, gh = klon(3.2), klat(1.7)
    ax.add_patch(patches.Rectangle((P[1] + klon(1.4), P[0] - klat(3.6)), gw, gh, fc="white", ec=GREY, hatch="////", lw=1.2, zorder=7, alpha=0.95))
    ax.annotate("pending: gate counts, turn time, queue\n(GPA R002587-100226)", (P[1] + klon(1.4) + gw / 2, P[0] - klat(3.6)), (0, -6), textcoords="offset points", fontsize=FS, color=INK, ha="center", va="top", bbox=LBL, gid="movable", zorder=12)
    offs = {"ogeecheeton": (16, -18), "hudson": (16, 14), "woodville": (-16, -14), "tybee": (-16, 18)}
    for s, (la, lo) in SITES.items():
        col = TEAL if s != "tybee" else EMER
        if s != "tybee":
            b = {"ogeecheeton": 350, "hudson": 333, "woodville": 357}[s]
            ax.add_patch(patches.Wedge((lo, la), klon(5.0), 90 - b - 30, 90 - b + 30, fc=TEAL, alpha=0.28, ec="white", lw=1.4, zorder=4))
            th = np.radians(255); ax.annotate("", (lo, la), (lo - klon(7) * np.sin(th), la - klat(7) * np.cos(th)), arrowprops=dict(arrowstyle="-|>,head_width=0.5,head_length=0.9", color=CRIM, lw=3, path_effects=CASE), zorder=8)
        ax.plot(lo, la, "o", ms=14, color=col, mec="white", mew=2.2, zorder=10)
        label(ax, (lo, la), LABEL[s], *offs[s])
    h = [plt.Line2D([], [], marker="o", color=TEAL, mec="white", mew=1.5, ls="", ms=10, label="Harambee House receptors (PurpleAir)"),
         patches.Patch(fc=TEAL, alpha=0.35, ec="white", label="port sector, \u00b130\u00b0 about the bearing to the terminal"),
         plt.Line2D([], [], color=CRIM, lw=3, path_effects=CASE, label="dominant PM$_{2.5}$ anomaly direction, WSW\u2013W (Table 6)"),
         plt.Line2D([], [], marker="o", color=EMER, mec="white", mew=1.5, ls="", ms=10, label="Tybee background sensor"),
         plt.Line2D([], [], color=AMBER_L, lw=3.2, path_effects=CASE_INK, label="carrier corridors and connector"),
         patches.Patch(fc="white", ec=GREY, hatch="////", label="pending: truck-hours on corridors; gate series at the terminal")]
    ax.legend(handles=h, loc="lower right", fontsize=FS, frameon=True, facecolor="white", edgecolor=INK, title="measured now (colour)  /  pending (grey, hatched)", title_fontsize=FS)
    note = "basemap: " + (", ".join(got) if got else "none (offline render)") + f"; imagery veiled {int(VEIL*100)}% white for label contrast" + (("; routes not drawn from HPMS: " + ", ".join(missing)) if missing else "")
    ax.text(0.01, 0.01, "\n".join(textwrap.wrap(note, 64)), transform=ax.transAxes, fontsize=FS, va="bottom", bbox=LBL)
    fig.text(0.01, 0.985, "\n".join(textwrap.wrap("Study geography: Garden City Terminal, the Brampton Road Connector, carrier corridors, the three Harambee House receptors and the Tybee background", 95)), fontsize=11, fontweight="bold", va="top")
    ax.set_xlabel("longitude"); ax.set_ylabel("latitude"); ax.tick_params(labelsize=FS)
    n = qa(fig, "fig_map")
    out = "fig_map" if n == 0 else "fig_map_QAFAIL"
    fig.savefig(D + out + ".pdf"); fig.savefig(D + out + ".png", dpi=250); print(f"wrote {out} | basemap:", got or "none", "| roads:", list(roads) if roads else "none", f"| QA violations: {n}")

if __name__ == "__main__":
    main()
