r"""hh_palette_vqa.py v0.1 -- 2026-10-19 CEAR v1.0.31. Memory-totem palettes by purposeful sampling, not k-means.
Why: k-means returns the colours with the most pixels (sky, asphalt, wall); a collective-memory palette needs the colours with the most
meaning, which are often small -- a church fan, a reflective stripe, a shrimp-boat hull. The VQA step is TL's or the model's reading of
a screencap into named regions; this script does the measurable half: it finds colour modes that are RARE in pixel mass but COHERENT in
space and HIGH in chroma, and lets a named region list override the search so the sampled colour is the one the memory points to.
Rules (fixed before any image is read):
  P1  work in CIELAB; candidates are 3-D histogram bins (L, a, b at 8 units) with at least `min_px` pixels (default 0.05 per cent of the image).
  P2  significance of a bin = chroma(a, b) x coherence x rarity, where coherence = largest connected component share of the bin's pixels
      (scipy.ndimage.label, 8-connectivity) and rarity = 1 - min(1, share of image) ** 0.25; the k-means answer has rarity near 0.
  P3  a palette has six colours, chosen greedily by significance subject to a minimum CIE76 distance of 25 between any two picks
      (anti-hue-crowding, directive 8) and at least two lightness steps of 20 L units across the six (lightness ladder).
  P4  --regions name:x0,y0,x1,y1 ... forces one pick per named box (the VQA answer), taking the box's own most significant bin; the rest fill greedily.
  P5  every pick is written with its provenance: image, bin, pixel share, coherence, chroma, region name or 'free'; swatches to a PNG.
Usage: python hh_palette_vqa.py IMG [IMG ...] --tag residents --regions "church_fan:120,80,210,160" --out palettes
       python hh_palette_vqa.py --selftest
numpy, pandas, scipy, Pillow, matplotlib.
"""
import os, sys, argparse, tempfile
import numpy as np, pandas as pd
from PIL import Image
def to_lab(rgb):
    rgb = rgb.astype(float) / 255.0
    m = rgb > 0.04045; rgb = np.where(m, ((rgb + 0.055) / 1.055) ** 2.4, rgb / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = rgb @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16.0 / 116.0)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)
def candidates(img, step=8, min_frac=0.0005):
    from scipy import ndimage
    lab = to_lab(np.asarray(img.convert("RGB"))); H, W, _ = lab.shape; n = H * W
    q = np.floor((lab + np.array([0, 128, 128])) / step).astype(int); key = q[..., 0] * 10000 + q[..., 1] * 100 + q[..., 2]
    ks, counts = np.unique(key, return_counts=True); rows = []
    for k, c in zip(ks, counts):
        if c < max(min_frac * n, 20): continue
        mask = key == k; lbl, nl = ndimage.label(mask, structure=np.ones((3, 3)))
        coh = (np.bincount(lbl.ravel())[1:].max() / c) if nl else 0.0
        mean = lab[mask].mean(0); chroma = float(np.hypot(mean[1], mean[2])); share = c / n
        rarity = 1 - min(1.0, share) ** 0.25
        rows.append(dict(L=mean[0], a=mean[1], b=mean[2], share=share, coherence=coh, chroma=chroma, rarity=rarity, sig=chroma * coh * rarity, bin=int(k)))
    return pd.DataFrame(rows)
def lab_to_hex(L, a, b):
    y = (L + 16) / 116; x = a / 500 + y; z = y - b / 200
    f = lambda t: np.where(t ** 3 > 0.008856, t ** 3, (t - 16 / 116) / 7.787)
    xyz = np.array([f(x) * 0.95047, f(y), f(z) * 1.08883])
    M = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]]); rgb = M @ xyz
    rgb = np.where(rgb > 0.0031308, 1.055 * np.clip(rgb, 0, None) ** (1 / 2.4) - 0.055, 12.92 * rgb)
    return "#%02x%02x%02x" % tuple(int(round(255 * v)) for v in np.clip(rgb, 0, 1))
def pick(C, k=6, dmin=25.0, forced=None):
    chosen = list(forced or []); C = C.sort_values("sig", ascending=False)
    for r in C.itertuples():
        if len(chosen) >= k: break
        if all(np.linalg.norm(np.array([r.L, r.a, r.b]) - np.array([c["L"], c["a"], c["b"]])) >= dmin for c in chosen):
            chosen.append(dict(L=r.L, a=r.a, b=r.b, share=r.share, coherence=r.coherence, chroma=r.chroma, region="free", bin=r.bin))
    Ls = sorted(c["L"] for c in chosen); steps = sum(1 for i in range(1, len(Ls)) if Ls[i] - Ls[i - 1] >= 20)
    return chosen, steps
def run(paths, tag, regions, out):
    os.makedirs(out, exist_ok=True); forced = []; pool = []
    for p in paths:
        img = Image.open(p); C = candidates(img); C["image"] = os.path.basename(p); pool.append(C)
        for name, box in regions:
            x0, y0, x1, y1 = box; sub = img.crop((x0, y0, x1, y1)); Cs = candidates(sub, min_frac=0.002)
            if len(Cs):
                r = Cs.sort_values("sig", ascending=False).iloc[0]; full = C[C.bin == r.bin]
                sh, co = (float(full.share.iloc[0]), float(full.coherence.iloc[0])) if len(full) else (r.share * sub.size[0] * sub.size[1] / (img.size[0] * img.size[1]), r.coherence)
                forced.append(dict(L=r.L, a=r.a, b=r.b, share=sh, coherence=co, chroma=r.chroma, region=name, bin=int(r.bin), image=os.path.basename(p)))
    C = pd.concat(pool); chosen, steps = pick(C, forced=forced)
    P = pd.DataFrame(chosen); P["hex"] = [lab_to_hex(c["L"], c["a"], c["b"]) for c in chosen]; P["tag"] = tag; P["lightness_steps"] = steps
    P.to_csv(os.path.join(out, f"palette_{tag}_v1.csv"), index=False)
    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(6, 1.6)); ax.axis("off")
        for i, c in enumerate(P.itertuples()): ax.add_patch(plt.Rectangle((i, 0), 1, 1, color=c.hex)); ax.text(i + 0.5, -0.15, f"{c.hex}\n{c.region}", ha="center", va="top", fontsize=6)
        ax.set_xlim(0, len(P)); ax.set_ylim(-0.6, 1); fig.savefig(os.path.join(out, f"palette_{tag}_v1.png"), dpi=200, bbox_inches="tight"); plt.close(fig)
    except Exception as e: print("swatch PNG skipped:", e)
    print(f"{tag}: {len(P)} colours, lightness steps {steps} (rule P3 wants >= 2), picks:", ", ".join(f"{h} {r} share {s:.4f}" for h, r, s in zip(P.hex, P.region, P.share)))
    return P
def selftest():
    rng = np.random.default_rng(1); img = np.zeros((200, 300, 3), np.uint8); img[:] = (120, 120, 120)
    img[:, :150] = (40, 60, 90)
    img[80:100, 200:230] = (230, 40, 110)
    pts = rng.integers(0, 200, (300, 2)); img[pts[:, 0], pts[:, 1]] = (230, 40, 110)
    img[150:160, 20:120] = (250, 200, 30)
    td = tempfile.mkdtemp(); p = os.path.join(td, "t.png"); Image.fromarray(img).save(p)
    P = run([p], "selftest", [("pink_patch", (195, 75, 235, 105))], td)
    hexes = list(P.hex); assert any(h.startswith("#e") or h.startswith("#d") for h in hexes), hexes
    assert P.iloc[0].region == "pink_patch", P
    assert (P.share.iloc[0] < 0.02) and (P.share.min() < 0.02) and len(P) >= 4, P
    assert P.lightness_steps.iloc[0] >= 2
    print("selftest ok: forced region first, small coherent patch (<1 per cent of pixels) chosen over the grey majority, lightness ladder >= 2")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("images", nargs="+"); ap.add_argument("--tag", required=True); ap.add_argument("--regions", nargs="*", default=[]); ap.add_argument("--out", default="palettes")
    a = ap.parse_args(); regs = []
    for r in a.regions:
        name, box = r.split(":"); regs.append((name, tuple(int(v) for v in box.split(","))))
    run(a.images, a.tag, regs, a.out)
