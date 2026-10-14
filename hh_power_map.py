r"""hh_power_map.py v0.3.1 -- 2026-10-14 CEAR v1.0.22. F18 of FIGURE_PROGRAMME_v3_addendum: where the counts can and cannot see a diversion.
v0.3 (TL, 09:06 CDT): the basemap is the repository's own basemap_imagery.(png|jpg) + basemap_roads.(png|jpg) -- the hh_map.py v9 exports
georeferenced to its BBOX (-81.33, 31.95, -80.80, 32.22) -- cropped to this figure's window; no new download, no key. A dedicated export
(basemap_power_*.png, via --fetch) is used first if present. Veil, white-cased markers and ink-on-white labels as in hh_map.py v9.
VQA is part of the run: hh_map-style text-overlap repair on the live figure, then hh_style.audit() on the written PDF; exit 1 on any flag.
Statistic. Station s, window mean \bar H_s, 95% interval [l_s,u_s], n_s weekdays (met/tada_heavy_window_v1.csv):
  sigma_s = sqrt(n_s)(u_s-l_s)/(2 z_{0.975});  rho_s = \bar H_B/sigma_s (B = 051-0107);  rho_s^{(n)} = rho_s sqrt(n_s);  phi_s^min = 2/rho_s^{(n)}.
Outputs: met/hh_power_map_v1.csv, fig_power_map.pdf/.png (7.0 x 2.7 in, hh_style).   --selftest   --fetch   --nofig
"""
import sys, os, numpy as np, pandas as pd
WINDOWS = ("summer2025", "summer2026"); BRAMPTON = "051-0107"; Z = 1.959964
D = os.path.dirname(os.path.abspath(__file__)) + os.sep
P = (32.1300, -81.1450)
BBOX = (-81.27, 32.00, -81.02, 32.22); VEIL = 0.38
WIDE = (-81.33, 31.95, -80.80, 32.22)
SIZE = (2000, 1760)
URL_IMG = f"https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/export?bbox={BBOX[0]},{BBOX[1]},{BBOX[2]},{BBOX[3]}&bboxSR=4326&imageSR=4326&size={SIZE[0]},{SIZE[1]}&format=png32&f=image"
URL_ROAD = f"https://services.arcgisonline.com/ArcGIS/rest/services/Reference/World_Transportation/MapServer/export?bbox={BBOX[0]},{BBOX[1]},{BBOX[2]},{BBOX[3]}&bboxSR=4326&imageSR=4326&size={SIZE[0]},{SIZE[1]}&format=png32&transparent=true&f=image"
APPROACH = {"051-0700", "051-1113", "051-0129"}; LEGACY = {"051-0107", "051-0649"}

def compute(heavy, coords, mdm):
    rows = []
    for w in WINDOWS:
        b = heavy.loc[heavy.site == BRAMPTON, f"{w}_mean"]
        if b.empty or pd.isna(b.iloc[0]): continue
        Bm = float(b.iloc[0])
        for _, r in heavy.iterrows():
            n = r[f"{w}_n"]
            if not (n >= 5) or pd.isna(r[f"{w}_lo"]) or pd.isna(r[f"{w}_hi"]): continue
            sd = np.sqrt(n) * (r[f"{w}_hi"] - r[f"{w}_lo"]) / (2 * Z)
            rows.append(dict(window=w, site=r.site, n=int(n), mean_heavy=r[f"{w}_mean"], sigma_daily=sd, brampton_mean=Bm,
                             rho_day=Bm / sd, rho_window=Bm / sd * np.sqrt(n), brampton_share_of_station=Bm / r[f"{w}_mean"],
                             group="approach" if r.site in APPROACH else "legacy" if r.site in LEGACY else "far"))
    Pw = pd.DataFrame(rows)
    fs = mdm[mdm.coef == "forecast_sd_T"].copy(); fs["site_id"] = fs.node.astype(int)
    fs["post26_mean"] = pd.to_numeric(fs["post26_mean"], errors="coerce")  # live CSV: dict strings in other rows type the column as str
    fs = fs.pivot(index="site_id", columns="delta", values="post26_mean"); fs.columns = [f"mdm_forecast_sd_{d}" for d in fs.columns]
    Pw = Pw.merge(coords[["site_id", "site", "description", "lat", "lon", "dist_P_km", "bearing_from_P"]], on="site", how="left")
    Pw = Pw.merge(fs, left_on="site_id", right_index=True, how="left")
    if "mdm_forecast_sd_0.98" in Pw: Pw["rho_mdm_0.98"] = Pw.brampton_mean / Pw["mdm_forecast_sd_0.98"]
    Pw["visible_one_day"] = Pw.rho_day >= 2; Pw["visible_window"] = Pw.rho_window >= 2; Pw["phi_min_window"] = 2 / Pw.rho_window
    return Pw.sort_values(["window", "rho_day"], ascending=[True, False]).reset_index(drop=True)

def fetch():
    import urllib.request
    for url, name in ((URL_IMG, "basemap_power_imagery.png"), (URL_ROAD, "basemap_power_roads.png")):
        print("fetching", name); urllib.request.urlretrieve(url, D + name)
    print("done; re-run without --fetch")

def _find(stem):
    for ext in (".png", ".jpg", ".jpeg"):
        if os.path.exists(D + stem + ext): return D + stem + ext

def _img(path):
    import matplotlib.pyplot as plt
    im = plt.imread(path); return im if im.dtype == np.uint8 else (im * 255).astype(np.uint8)

def _crop(im, box):
    H, W = im.shape[:2]
    x0 = int(round((box[0] - WIDE[0]) / (WIDE[2] - WIDE[0]) * W)); x1 = int(round((box[2] - WIDE[0]) / (WIDE[2] - WIDE[0]) * W))
    y0 = int(round((WIDE[3] - box[3]) / (WIDE[3] - WIDE[1]) * H)); y1 = int(round((WIDE[3] - box[1]) / (WIDE[3] - WIDE[1]) * H))
    x0, x1, y0, y1 = max(0, x0), min(W, x1), max(0, y0), min(H, y1)
    ext = (WIDE[0] + x0 / W * (WIDE[2] - WIDE[0]), WIDE[0] + x1 / W * (WIDE[2] - WIDE[0]), WIDE[3] - y1 / H * (WIDE[3] - WIDE[1]), WIDE[3] - y0 / H * (WIDE[3] - WIDE[1]))
    return im[y0:y1, x0:x1], ext

def _alpha(im):
    if im.shape[2] == 4: return im
    return np.dstack([im[:, :, :3], np.where(im[:, :, :3].min(axis=2) > 235, 0, 255).astype(np.uint8)])

def basemap(ax, hh_style):
    from matplotlib import patches
    got = []
    if os.path.exists(D + "basemap_power_imagery.png"):
        ax.imshow(_img(D + "basemap_power_imagery.png")[:, :, :3], extent=(BBOX[0], BBOX[2], BBOX[1], BBOX[3]), zorder=0, aspect="auto"); got.append("Esri World Imagery")
        if os.path.exists(D + "basemap_power_roads.png"):
            ax.imshow(_alpha(_img(D + "basemap_power_roads.png")), extent=(BBOX[0], BBOX[2], BBOX[1], BBOX[3]), zorder=1, aspect="auto"); got.append("Esri World Transportation")
    else:
        p = _find("basemap_imagery")
        if p: im, ext = _crop(_img(p), BBOX); ax.imshow(im[:, :, :3], extent=ext, zorder=0, aspect="auto"); got.append("Esri World Imagery")
        p = _find("basemap_roads")
        if p: im, ext = _crop(_img(p), BBOX); ax.imshow(_alpha(im), extent=ext, zorder=1, aspect="auto"); got.append("Esri World Transportation")
    if got: ax.add_patch(patches.Rectangle((BBOX[0], BBOX[1]), BBOX[2] - BBOX[0], BBOX[3] - BBOX[1], fc="white", ec="none", alpha=VEIL, zorder=0.5))
    else: ax.set_facecolor(hh_style.PARCH)
    return got

def qa(fig, name):
    import matplotlib, matplotlib.text, matplotlib.transforms
    W, H = fig.bbox.width, fig.bbox.height
    def collect():
        fig.canvas.draw(); r = fig.canvas.get_renderer(); out = []
        leg = {id(t) for ax in fig.axes if ax.get_legend() for t in ax.get_legend().get_texts()}
        for t in fig.findobj(matplotlib.text.Text):
            if not (t.get_visible() and t.get_text().strip()): continue
            if t.axes is None and t not in fig.texts and id(t) not in leg: continue
            out.append((t, matplotlib.text.Text.get_window_extent(t, r)))
        return out
    def area(a, b): return max(0, min(a.x1, b.x1) - max(a.x0, b.x0)) * max(0, min(a.y1, b.y1) - max(a.y0, b.y0))
    def shift(t, dx, dy):
        if isinstance(t, matplotlib.text.Annotation) and t.anncoords == "offset points": ox, oy = t.xyann; t.xyann = (ox + dx, oy + dy)
        else: t.set_transform(matplotlib.transforms.offset_copy(t.get_transform(), fig=fig, x=dx, y=dy, units="points"))
    k72 = 72.0 / fig.dpi
    for _ in range(8):
        texts = collect(); moved = 0
        for ti, bi in texts:
            if ti.get_gid() != "movable" or not any(tj is not ti and area(bi, bj) > 4 for tj, bj in texts): continue
            for k in range(1, 48):
                dx, dy = (6 + 2.5 * k) * np.cos(0.9 * k), (6 + 2.5 * k) * np.sin(0.9 * k)
                b = bi.transformed(matplotlib.transforms.Affine2D().translate(dx / k72, dy / k72))
                if b.x0 < 2 or b.y0 < 2 or b.x1 > W - 2 or b.y1 > H - 2: continue
                if all(area(b, bj) <= 4 for tj, bj in texts if tj is not ti): shift(ti, dx, dy); moved += 1; break
        if moved == 0: break
    texts = collect(); bad = []
    for t, b in texts:
        if b.x0 < -2 or b.y0 < -2 or b.x1 > W + 2 or b.y1 > H + 2: bad.append(f"out-of-figure: {t.get_text()[:40]!r}")
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            if area(texts[i][1], texts[j][1]) > 4: bad.append(f"overlap: {texts[i][0].get_text()[:30]!r} / {texts[j][0].get_text()[:30]!r}")
    for b in bad: print(f"  QA {name}: {b}")
    return len(bad)

def draw(Pw, out="fig_power_map"):
    import hh_style, matplotlib; matplotlib.use("Agg"); hh_style.apply()
    import matplotlib.pyplot as plt
    S = Pw[Pw.window == "summer2026"].dropna(subset=["lat"]).copy()
    COL = {"approach": hh_style.RUST, "legacy": hh_style.NAVY, "far": hh_style.GREY}
    OFF = {"051-0700": (-8, 6, "right"), "051-1113": (-8, -9, "right"), "051-0107": (8, 4, "left"), "051-0129": (8, -8, "left"), "051-0649": (8, 2, "left"),
           "051-9828": (8, 4, "left"), "051-9216": (8, -4, "left"), "051-0138": (8, 2, "left"), "051-0509": (8, 6, "left"), "051-0334": (-8, -6, "right")}
    BOX = dict(fc="white", ec=hh_style.INK, lw=0.4, pad=1.4, boxstyle="round,pad=0.18")
    fig = plt.figure(figsize=(7.0, 2.7))
    a = fig.add_axes([0.075, 0.175, 0.375, 0.70]); b = fig.add_axes([0.615, 0.175, 0.375, 0.70])
    got = basemap(a, hh_style); a.grid(False)
    a.set_xlim(BBOX[0], BBOX[2]); a.set_ylim(BBOX[1], BBOX[3]); a.set_aspect(1 / np.cos(np.radians(32.1)))
    near = S[(S.lon > BBOX[0]) & (S.lon < BBOX[2]) & (S.lat > BBOX[1]) & (S.lat < BBOX[3])]
    for _, r in near.iterrows():
        a.scatter(r.lon, r.lat, s=12 + 6 * min(r.rho_day, 12), c=COL[r.group], edgecolors="white", linewidths=0.8, zorder=5)
        dx, dy, ha = OFF.get(r.site, (6, 4, "left"))
        a.annotate(f"{r.site[-4:]}  {r.rho_day:.2f}" if r.rho_day < 10 else f"{r.site[-4:]}  {r.rho_day:.0f}", (r.lon, r.lat), (dx, dy), textcoords="offset points",
                   fontsize=hh_style.MIN_PT, color=hh_style.INK, ha=ha, va="center", gid="movable", zorder=12, bbox=BOX,
                   arrowprops=dict(arrowstyle="-", color=hh_style.INK, lw=0.5, shrinkA=0, shrinkB=2))
    a.plot(P[1], P[0], marker="*", ms=9, color=hh_style.AMBER, mec=hh_style.INK, mew=0.6, zorder=10)
    a.annotate("Gate 3", (P[1], P[0]), (-7, 7), textcoords="offset points", fontsize=hh_style.MIN_PT, ha="right", va="center", gid="movable", bbox=BOX, zorder=12)
    a.set_title(r"(a) $\rho_s$ at the counters, $d_s \leq 15$ km", loc="left")
    a.set_xlabel("longitude; basemap: " + (", ".join(got) if got else "none, offline render")); a.set_ylabel("latitude")
    a.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(0.1)); a.yaxis.set_major_locator(matplotlib.ticker.MultipleLocator(0.1))
    S = S.sort_values("rho_day")
    b.barh(S.site, S.rho_day, color=[COL[g] for g in S.group], height=0.7, zorder=3)
    k = S.dropna(subset=["rho_mdm_0.98"]) if "rho_mdm_0.98" in S else S.iloc[0:0]
    b.scatter(k["rho_mdm_0.98"], k.site, marker="|", s=80, color=hh_style.INK, zorder=4, label=r"$\rho_s$ on the MDM forecast sd, $\delta$ = 0.98")
    b.axvline(2, color=hh_style.INK, lw=0.8, ls="--", zorder=2); b.text(2.2, len(S) - 0.95, r"$\rho_s = 2$", fontsize=hh_style.MIN_PT, va="top", zorder=12)
    b.set_xscale("log"); b.set_xlim(0.3, 60); b.set_ylim(-0.8, len(S) - 0.4)
    b.set_xlabel(r"$\rho_s$, log scale, summer 2026"); b.set_title(r"(b) $\rho_s$ ranked", loc="left"); b.legend(loc="lower right")
    n = qa(fig, out)
    for ext in ("pdf", "png"): fig.savefig(f"{D}{out}.{ext}")
    plt.close(fig)
    rows = hh_style.audit([f"{D}{out}.pdf"], verbose=True)
    flags = sum(r["n_collisions"] + r["n_offpage"] + r["n_small"] for r in rows) + n
    print(f"VQA: live-text violations {n}; pdf audit collisions/offpage/small {rows[0]['n_collisions']}/{rows[0]['n_offpage']}/{rows[0]['n_small']}; basemap {got or 'none'}")
    return out, flags

def selftest():
    heavy = pd.DataFrame([dict(site=BRAMPTON, summer2025_n=34, summer2025_mean=250.0, summer2025_lo=240.0, summer2025_hi=260.0, summer2026_n=34, summer2026_mean=250.0, summer2026_lo=240.0, summer2026_hi=260.0),
                          dict(site="999-0001", summer2025_n=34, summer2025_mean=5000.0, summer2025_lo=5000 - Z * 25 / np.sqrt(34), summer2025_hi=5000 + Z * 25 / np.sqrt(34),
                               summer2026_n=34, summer2026_mean=5000.0, summer2026_lo=5000 - Z * 25 / np.sqrt(34), summer2026_hi=5000 + Z * 25 / np.sqrt(34)),
                          dict(site="999-0002", summer2025_n=2, summer2025_mean=1, summer2025_lo=0, summer2025_hi=2, summer2026_n=0, summer2026_mean=np.nan, summer2026_lo=np.nan, summer2026_hi=np.nan)])
    coords = pd.DataFrame(dict(site_id=[510107, 9990001], site=[BRAMPTON, "999-0001"], description=["B", "X"], lat=[32.1, 32.0], lon=[-81.1, -81.2], dist_P_km=[2, 5], bearing_from_P=[160, 200]))
    mdm = pd.DataFrame(dict(node=[9990001], parents=["x"], n=[34], delta=[0.98], coef=["forecast_sd_T"], pre26_mean=[np.nan], pre26_sd=[np.nan], post26_mean=[50.0], post26_sd=[np.nan]))
    Pw = compute(heavy, coords, mdm); x = Pw[(Pw.site == "999-0001") & (Pw.window == "summer2026")].iloc[0]
    assert abs(x.rho_day - 10.0) < 1e-6 and abs(x["rho_mdm_0.98"] - 5.0) < 1e-9 and x.visible_one_day, x
    assert abs(x.rho_window - 10 * np.sqrt(34)) < 1e-6 and abs(x.phi_min_window - 2 / x.rho_window) < 1e-12
    assert "999-0002" not in set(Pw.site)
    im = np.zeros((530, 1060, 3), np.uint8); sub, ext = _crop(im, BBOX)
    assert sub.shape[0] > 0 and abs(ext[0] - BBOX[0]) < 1e-3 and abs(ext[3] - BBOX[3]) < 1e-3, (sub.shape, ext)
    print("selftest passed"); return 0

if __name__ == "__main__":
    if "--selftest" in sys.argv: sys.exit(selftest())
    if "--fetch" in sys.argv: fetch(); sys.exit(0)
    heavy = pd.read_csv(D + "met/tada_heavy_window_v1.csv"); coords = pd.read_csv(D + "met/tada_station_coords_v1.csv"); mdm = pd.read_csv(D + "met/hh_network_mdm_v1.csv")
    Pw = compute(heavy, coords, mdm); Pw.to_csv(D + "met/hh_power_map_v1.csv", index=False)
    S = Pw[Pw.window == "summer2026"]
    print(f"{len(S)} stations, summer 2026; rho_day>=2 at {int(S.visible_one_day.sum())}; rho_window>=2 at {int(S.visible_window.sum())}")
    print(S[["site", "group", "n", "mean_heavy", "sigma_daily", "rho_day", "rho_window", "phi_min_window", "rho_mdm_0.98", "dist_P_km"]].round(3).to_string(index=False))
    if "--nofig" not in sys.argv:
        out, flags = draw(Pw); print("wrote", out, "| VQA flags:", flags); sys.exit(1 if flags else 0)
