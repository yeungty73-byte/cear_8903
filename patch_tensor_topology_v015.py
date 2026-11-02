"""patch_tensor_topology_v015.py -- lane HN, 2026-11-02 10:05 CST (11:05 ET). hh_tensor_topology_v1.py v1.4 -> v1.5.
Adds the Betti-0 vectorisation of the H0 diagrams (Ballester et al. 2026 sec. 3.1.8: 'persistence diagrams are not used directly for
data analysis ... persistence summaries are used'): beta_0(eps) for d_A and d_R on a common grid, their L1 distance, the 168-h block-bootstrap
band of the response curve and the bootstrap distribution of the L1 distance. Native check on persistence.json of d43fb047: L1 = 0.457 (pm25),
0.548 (no2), 0.405 (excess). Figure script: hh_fig_betti_v1.py. Anchored, idempotent."""
import sys
p = 'hh_tensor_topology_v1.py'; s = open(p, encoding='utf-8').read()
if 'def betti_summary' in s: print('already v1.5'); sys.exit(0)
A1 = '            dRb, _ = spearman_distance(Yv[:, idx], Mv[:, idx]); bns.append(bottleneck([(b, d) for b, d, _, _ in h0R], [(b, d) for b, d, _, _ in h0_union_find(dRb)]))\n'
B1 = '            dRb, _ = spearman_distance(Yv[:, idx], Mv[:, idx]); h0b = h0_union_find(dRb); boot_deaths.append([d for _, d, _, _ in h0b]); bns.append(bottleneck([(b, d) for b, d, _, _ in h0R], [(b, d) for b, d, _, _ in h0b]))\n'
A2 = '        rng = np.random.default_rng(1); nb = Mv.shape[1] // 168; bns = []\n'
B2 = '        rng = np.random.default_rng(1); nb = Mv.shape[1] // 168; bns = []; boot_deaths = []\n'
A3 = '                      common_hours=C.tolist())\n'
B3 = '                      common_hours=C.tolist(), betti=betti_summary(h0A, h0R, boot_deaths))\n'
A4 = '# ---------- IO / orchestration ----------\n'
B4 = '# ---------- Betti-0 curves (v1.5; Ballester et al. 2026 sec. 3.1.8) ----------\ndef betti0(deaths, grid):\n    """beta_0(eps) = number of components alive at eps = 1 + #{finite deaths > eps}."""\n    d = np.sort(np.asarray(deaths, float)); return np.array([1 + int((d > e).sum()) for e in grid])\n\ndef betti_summary(h0A, h0R, boot_deaths, grid=None):\n    """Betti-0 curves of the availability and response H0 diagrams on a common eps grid, their L1 distance, and the block-bootstrap\n    band of the response curve (pointwise 5-95 %) with the bootstrap distribution of the L1 distance to the availability curve.\n    Resampling stability only; no posterior is attached."""\n    grid = np.linspace(0, 1, 201) if grid is None else grid\n    bA = betti0([d for _, d, _, _ in h0A], grid); bR = betti0([d for _, d, _, _ in h0R], grid)\n    l1 = float(np.trapz(np.abs(bA - bR), grid)); band = None; l1_boot = None\n    if boot_deaths:\n        B = np.array([betti0(ds, grid) for ds in boot_deaths]); band = dict(q05=np.quantile(B, .05, axis=0).tolist(), q50=np.quantile(B, .5, axis=0).tolist(), q95=np.quantile(B, .95, axis=0).tolist())\n        l1b = [float(np.trapz(np.abs(bA - b), grid)) for b in B]; l1_boot = dict(q05=float(np.quantile(l1b, .05)), q50=float(np.quantile(l1b, .5)), q95=float(np.quantile(l1b, .95)))\n    return dict(grid=grid.tolist(), betti_availability=bA.tolist(), betti_response=bR.tolist(), l1_avail_vs_resp=l1, response_band=band, l1_boot=l1_boot)\n\n# ---------- IO / orchestration ----------\n'

for a in (A1, A2, A3, A4):
    assert s.count(a) == 1, 'anchor changed: ' + a[:60]
s = s.replace(A1, B1).replace(A2, B2).replace(A3, B3).replace(A4, B4).replace('hh_tensor_topology_v1.py v1.4 (', 'hh_tensor_topology_v1.py v1.5 (')
open(p, 'w', encoding='utf-8', newline='').write(s); print('patched -> v1.5')
