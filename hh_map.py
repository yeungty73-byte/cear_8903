"""
hh_map.py -- Fig. 5: the study geography on satellite imagery, with measured and pending layers.

Run locally (needs internet, geopandas, contextily; osmnx optional):
    python hh_map.py                 -> fig5_study_map.pdf / .png beside this file
Layers
  base      Esri World Imagery (contextily); OpenTopoMap with BASEMAP="topo"; parchment fallback offline.
  roads     from hpms_geo_2024bts.gpkg in the repo (HPMS 2024, Chatham): SR 307, SR 21, SR 17 / Jimmy DeLoach,
            I-516, SR 25 / US 17, I-16, I-95, drawn amber (measured corridors, AADT known) ...
  connector Brampton Road Connector: osmnx query if available (opened 2026-07-15, may be absent from 2024 HPMS),
            else a dashed amber line Gate 3 -> I-16 labelled "approximate alignment".
  measured  receptors (teal), Tybee (emerald), terminal P (amber star), 30-degree port sector wedges per receptor,
            TEMPO Delta^P_c field (diverging teal/crimson), dominant PM2.5 anomaly direction arrows (WSW-W, Table 6).
  pending   hatched grey buffers on each corridor = H_{r,t} truck-hours (GDOT counts, GPA gate series); grey gate
            glyph at P = turn-time / queue series; both labelled with their DATA_REQUESTS.md row.
Every pending element is grey + hatched; every measured element is a palette colour.  No road geometry is invented:
if a route is not found in the HPMS layer it is listed in the panel note as "not drawn".
"""
import os, sys, re, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

D = os.path.dirname(os.path.abspath(__file__)) + os.sep
BASEMAP = "imagery"
INK, TEAL, CRIM, EMER, AMBER, PARCH, GREY = "#14141A", "#1F6F8B", "#A8302E", "#3E6B3E", "#8A6A14", "#EDE6D6", "#8C8C86"
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223), "tybee": (31.994675, -80.84849)}
LABEL = {"ogeecheeton": "Ogeecheeton", "hudson": "Hudson Hill", "woodville": "Woodville", "tybee": "Tybee (background)"}
P = (32.1300, -81.1450)                      # Garden City Terminal, approximate (same constant as hh_model.py)
I16_JCT = (32.084, -81.235)                  # I-16 / SR 307 area, approximate; used ONLY for the dashed fallback
ROUTES = {"I-16": r"\bI[- ]?16\b", "I-95": r"\bI[- ]?95\b", "I-516": r"\bI[- ]?516\b", "SR 307": r"\b(SR|GA|STATE RTE?)[- ]?307\b|DEAN FOREST",
          "SR 21": r"\b(SR|GA|STATE RTE?)[- ]?21\b|AUGUSTA R", "SR 17 / Jimmy DeLoach": r"\b(SR|GA)[- ]?17\b|DELOACH", "SR 25 / US 17": r"\b(SR|GA)[- ]?25\b|\bUS[- ]?17\b"}
BBOX = (-81.33, 31.95, -80.80, 32.22)        # W, S, E, N
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 8, "text.color": INK, "axes.edgecolor": INK, "figure.facecolor": "white", "pdf.fonttype": 42})
DIVERGE = LinearSegmentedColormap.from_list("tc", [TEAL, "#F4F1EA", CRIM])

def load_roads():
    try:
        import geopandas as gpd
    except ImportError:
        print("  geopandas missing: roads not drawn"); return None, list(ROUTES)
    f = D + "hpms_geo_2024bts.gpkg"
    if not os.path.exists(f): print("  hpms_geo_2024bts.gpkg not found: roads not drawn"); return None, list(ROUTES)
    g = gpd.read_file(f).to_crs(4326)
    g = g.cx[BBOX[0]:BBOX[2], BBOX[1]:BBOX[3]]
    cols = [c for c in g.columns if re.search(r"route|name|road|rte|sign", c, re.I)]
    text = g[cols].astype(str).agg(" ".join, axis=1).str.upper() if cols else pd.Series("", index=g.index)
    found, missing = {}, []
    for k, pat in ROUTES.items():
        m = text.str.contains(pat, regex=True)
        if m.any(): found[k] = g[m]
        else: missing.append(k)
    print("  roads found:", list(found), "| not drawn:", missing)
    return found, missing

def connector():
    try:
        import osmnx as ox
        gdf = ox.features_from_place("Garden City, Georgia, USA", {"name": "Brampton Road Connector"})
        if len(gdf): print("  connector from OSM"); return gdf.to_crs(4326), True
    except Exception as e:
        print("  osmnx unavailable or no OSM way yet:", type(e).__name__)
    return None, False

def main():
    F = pd.read_csv(D + "hh_tempo_field_v2.csv"); g = F[(F.source == "P") & (F.win == "all")]
    fig, ax = plt.subplots(figsize=(10.5, 7.2), constrained_layout=True)
    ax.set_xlim(BBOX[0], BBOX[2]); ax.set_ylim(BBOX[1], BBOX[3]); ax.set_aspect(1 / np.cos(np.radians(32.1))); ax.grid(color=PARCH, lw=0.8); ax.set_axisbelow(True)
    has = False
    try:
        import contextily as cx
        cx.add_basemap(ax, crs="EPSG:4326", source=cx.providers.Esri.WorldImagery if BASEMAP == "imagery" else cx.providers.OpenTopoMap, alpha=0.7, attribution_size=5); has = True
    except Exception as e:
        print("  basemap unavailable:", type(e).__name__)
    norm = TwoSlopeNorm(vcenter=0, vmin=-0.4, vmax=1.6)
    sc = ax.scatter(g.lon, g.lat, c=g.delta, cmap=DIVERGE, norm=norm, s=70, marker="s", linewidths=0, alpha=0.45, zorder=2)
    cb = fig.colorbar(sc, ax=ax, fraction=0.03, pad=0.01); cb.set_label("measured: TEMPO NO$_2$ excess under flow from $P$, $10^{15}$ molec cm$^{-2}$", fontsize=7); cb.set_ticks([0, 0.5, 1, 1.5])
    roads, missing = load_roads()
    if roads:
        for k, r in roads.items():
            r.plot(ax=ax, color=AMBER, lw=2.2, zorder=4, alpha=0.95)
            try: r.buffer(0.012).plot(ax=ax, fc="none", ec=GREY, hatch="////", lw=0.6, zorder=3, alpha=0.6)
            except Exception: pass
            c = r.geometry.unary_union.representative_point(); ax.annotate(k, (c.x, c.y), (4, 4), textcoords="offset points", fontsize=6.5, color=AMBER, bbox=dict(fc="white", ec="none", alpha=0.7, pad=1))
    con, real = connector()
    if con is not None: con.plot(ax=ax, color=AMBER, lw=3, zorder=5); ax.annotate("Brampton Road Connector (OSM)", (con.geometry.unary_union.centroid.x, con.geometry.unary_union.centroid.y), (6, 6), textcoords="offset points", fontsize=7, color=AMBER, fontweight="bold")
    else:
        ax.plot([P[1], I16_JCT[1]], [P[0], I16_JCT[0]], color=AMBER, lw=2.5, ls=(0, (4, 2)), zorder=5)
        ax.annotate("Brampton Road Connector\n(approximate alignment; OSM way not fetched)", ((P[1] + I16_JCT[1]) / 2, (P[0] + I16_JCT[0]) / 2), (0, 10), textcoords="offset points", fontsize=6.5, color=AMBER, ha="center")
    ax.plot(P[1], P[0], marker="*", ms=16, color=AMBER, mec=INK, mew=0.6, zorder=7); ax.annotate("Garden City Terminal, Gate 3", (P[1], P[0]), (10, 8), textcoords="offset points", fontsize=7.5, color=AMBER, fontweight="bold")
    ax.add_patch(patches.Rectangle((P[1] + 0.004, P[0] - 0.014), 0.02, 0.009, fc="white", ec=GREY, hatch="////", lw=0.8, zorder=7))
    ax.annotate("pending: gate counts, turn time, queue (GPA R002587-100226)", (P[1] + 0.025, P[0] - 0.01), fontsize=6.3, color=GREY, va="center")
    for s, (la, lo) in SITES.items():
        col = TEAL if s != "tybee" else EMER
        ax.plot(lo, la, "o", ms=9, color=col, mec="white", mew=1, zorder=8)
        ax.annotate(LABEL[s], (lo, la), (8, -4), textcoords="offset points", fontsize=7.5, color=INK, fontweight="bold", bbox=dict(fc="white", ec="none", alpha=0.75, pad=1))
        if s != "tybee":
            b = {"ogeecheeton": 350, "hudson": 333, "woodville": 357}[s]
            ax.add_patch(patches.Wedge((lo, la), 0.05 / np.cos(np.radians(32.1)) * 0.75, 90 - b - 30, 90 - b + 30, fc=TEAL, alpha=0.15, ec=TEAL, lw=0.6, zorder=3))
        # dominant PM2.5 anomaly direction (Table 6): air arriving from WSW-W => arrow pointing ENE into the site
        th = np.radians(255); ax.annotate("", (lo, la), (lo - 0.035 * np.sin(th) * 1.2, la - 0.035 * np.cos(th)), arrowprops=dict(arrowstyle="-|>", color=CRIM, lw=1.4), zorder=6)
    ax.text(0.01, 0.01, "\n".join(["measured now:  teal receptors, teal 60\u00b0 port-sector wedges (Port_s), crimson arrows = dominant PM$_{2.5}$ anomaly direction (WSW\u2013W, Table 6),",
            "               field = TEMPO NO$_2$ excess under flow from $P$ (Obs. 4), amber = corridors with HPMS AADT (2024).",
            "pending (grey, hatched):  corridor buffers = truck-hours $H_{r,t}$ (GDOT hourly classification counts); gate glyph = turn-time / queue (GPA).",
            "basemap: " + ("Esri World Imagery" if has else "none (offline render)") + ((";  routes not drawn: " + ", ".join(missing)) if missing else "")]),
            transform=ax.transAxes, fontsize=6.4, va="bottom", bbox=dict(fc="white", ec=PARCH, alpha=0.92))
    ax.set_title("Fig. 5  Study geography: terminal, connector, carrier corridors, the three Harambee House receptors and Tybee background", fontsize=10, color=INK, fontweight="bold", loc="left")
    ax.set_xlabel("longitude", fontsize=7); ax.set_ylabel("latitude", fontsize=7); ax.tick_params(labelsize=6.5)
    fig.savefig(D + "fig5_study_map.pdf"); fig.savefig(D + "fig5_study_map.png", dpi=300); print("wrote fig5_study_map")

if __name__ == "__main__":
    main()
