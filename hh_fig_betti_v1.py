"""hh_fig_betti_v1.py v1.0.1 -- lane HN. Betti-0 curves (availability vs response) per variable from met/HN_tensor_topology_v1/persistence.json (v1.5.1+).
v1.0.1: exits with a message when persistence.json has no betti block instead of handing an empty grid to matplotlib."""
import json, sys, os, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'met/HN_tensor_topology_v1/persistence.json'))
vars_ = [v for v in P if P[v].get('betti')]; cols = {'pm25': '#1b4f72', 'no2': '#b9770e', 'pm25loc': '#1e8449', 'excess': '#5b2c6f'}
if not vars_: sys.exit('no betti block in persistence.json: run hh_tensor_topology_v1.py v1.5.1+ first')
fig, axes = plt.subplots(1, len(vars_), figsize=(3.6 * len(vars_), 3.3), dpi=160, squeeze=False)
for ax, v in zip(axes[0], vars_):
    b = P[v]['betti']; g = np.array(b['grid']); c = cols.get(v, '#333333')
    if b['response_band']: ax.fill_between(g, b['response_band']['q05'], b['response_band']['q95'], step='post', color=c, alpha=0.15, lw=0, label='168-h block bootstrap 5-95 %')
    ax.step(g, b['betti_availability'], where='post', color=c, lw=2, alpha=0.5, label='$d_A$ support'); ax.step(g, b['betti_response'], where='post', color=c, lw=2, label='$d_R$ response')
    t = f"{v}: $\\|\\beta_0^A-\\beta_0^R\\|_1$ = {b['l1_avail_vs_resp']:.3f}" + (f" (boot q95 {b['l1_boot']['q95']:.3f})" if b['l1_boot'] else '')
    ax.set_title(t, fontsize=8.5); ax.set_xlabel('$\\epsilon$'); ax.set_ylim(0.5, 4.5); ax.set_yticks([1, 2, 3, 4]); ax.legend(fontsize=6.5, frameon=False); ax.spines[['top', 'right']].set_visible(False)
axes[0, 0].set_ylabel('$\\beta_0(\\epsilon)$'); os.makedirs('figures', exist_ok=True); fig.tight_layout(); fig.savefig('figures/fig_HN_betti0_support_vs_response.png'); print('figures/fig_HN_betti0_support_vs_response.png')
