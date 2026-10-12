"""hh_fig_met_equivalence.py v0.1 -- 2026-10-11 CEAR v1.0.16
Draws fig_met_equivalence.{pdf,png}, the figure environment the TeX has referenced since v7.73 without a file (the Overleaf log's
'fig_met_equivalence ... missing'). Inputs: met/hh_met_equivalence_tv_v1.csv (total-variation distance between window meteorology
distributions on K = 86 sector x speed x stability cells, with the historical consecutive-year band and the sampling-noise floor) and
met/hh_met_equivalence_marginals_v1.csv (window shares of port-sector, onshore, calm and stability-class hours with intervals, plus the
2008-2025 placebo band for port share). Two panels, titles in notation (rule v20): (a) TV(W_a, W_b) on K = 86 with the 2008-2025
consecutive-year interval as a grey band and the noise floor as a dashed line; (b) marginal shares by window with the historical port-share
band. Palette: Denim (indigo 2B3F7A structure, rust 9C3B1E estimand, sage 4A6B3A meteorology, orchid 93286B). Output 7.0 x 2.6 in.
Usage: python hh_fig_met_equivalence.py [outdir]
"""
import sys, os, pandas as pd, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
IND, RUST, SAGE, ORCH, INK = '#2B3F7A', '#9C3B1E', '#4A6B3A', '#93286B', '#14141A'

def main(out='.'):
    tv = pd.read_csv('met/hh_met_equivalence_tv_v1.csv').set_index('pair')
    mg = pd.read_csv('met/hh_met_equivalence_marginals_v1.csv')
    plt.rcParams.update({'font.size': 7.5, 'axes.titlesize': 8, 'axes.edgecolor': INK, 'text.color': INK, 'axes.labelcolor': INK,
                         'xtick.color': INK, 'ytick.color': INK})
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.6), gridspec_kw={'width_ratios': [1, 1.35], 'wspace': 0.38})
    pairs = ['post26_vs_ctrl25', 'post26_vs_pre26', 'pre26_vs_ctrl25']
    lab = {'post26_vs_ctrl25': 'post26, ctrl25', 'post26_vs_pre26': 'post26, pre26', 'pre26_vs_ctrl25': 'pre26, ctrl25'}
    y = np.arange(len(pairs))[::-1]
    h = tv.loc['consecutive_years_2008-2025']; nf = tv.loc['sampling_noise_floor_ctrl25']
    a.axvspan(h.tv_lo, h.tv_hi, color='0.85', lw=0, label=r'$\mathrm{TV}(W_y,W_{y+1})$, 2008--2025')
    a.axvline(h.tv_mean, color='0.55', lw=0.8)
    a.axvline(nf.tv_mean, color=SAGE, ls='--', lw=0.9, label='sampling floor')
    for yi, p in zip(y, pairs):
        r = tv.loc[p]; c = RUST if p == 'post26_vs_ctrl25' else IND
        a.errorbar(r.tv_mean, yi, xerr=[[r.tv_mean - r.tv_lo], [r.tv_hi - r.tv_mean]], fmt='o', color=c, ms=4, capsize=2, lw=1)
        a.text(r.tv_hi + 0.008, yi, f'pct {r.pct_among_all_hist_pairs:.2f}' if pd.notna(r.pct_among_all_hist_pairs) else '', va='center', fontsize=6.5, color=c)
    a.set_yticks(y); a.set_yticklabels([lab[p] for p in pairs]); a.set_xlim(0.05, 0.45)
    a.set_xlabel(r'$\mathrm{TV}(W_a, W_b)$, $K=86$'); a.set_title(r'(a) $\mathrm{TV}(W_a,W_b)$ vs. $\mathrm{TV}(W_y,W_{y+1})$')
    a.legend(loc='lower right', fontsize=6, frameon=False)
    vars_ = ['port', 'onshore_pm', 'calm', 'stab_S', 'stab_N', 'stab_U']
    vlab = {'port': 'Port', 'onshore_pm': 'onshore', 'calm': 'calm', 'stab_S': 'stable', 'stab_N': 'neutral', 'stab_U': 'unstable'}
    wins = ['ctrl25', 'pre26', 'post26']; col = {'ctrl25': IND, 'pre26': ORCH, 'post26': RUST}; off = {'ctrl25': -0.22, 'pre26': 0.0, 'post26': 0.22}
    x = np.arange(len(vars_))
    pb = mg[(mg.window == 'placebo_2008-2025') & (mg['var'] == 'port')].iloc[0]
    b.add_patch(plt.Rectangle((x[0] - 0.42, pb.lo), 0.84, pb.hi - pb.lo, color='0.85', lw=0, zorder=0))
    for w in wins:
        d = mg[(mg.window == w) & (mg['var'].isin(vars_))].set_index('var').loc[vars_]
        b.bar(x + off[w], d.value, width=0.2, color=col[w], label=w, zorder=2)
        b.errorbar(x + off[w], d.value, yerr=[d.value - d.lo, d.hi - d.value], fmt='none', ecolor=INK, lw=0.6, capsize=1.5, zorder=3)
    b.set_xticks(x); b.set_xticklabels([vlab[v] for v in vars_]); b.set_ylabel(r'$\Pr(\cdot \mid W)$'); b.set_ylim(0, 0.62)
    b.set_title(r'(b) $\Pr(\mathrm{Port}),\ \Pr(\mathrm{onshore}),\ \Pr(\mathrm{calm}),\ \Pr(k)$ by $W$'); b.legend(fontsize=6, frameon=False, ncol=3, loc='upper right')
    for ax in (a, b):
        ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    fig.savefig(os.path.join(out, 'fig_met_equivalence.pdf'), bbox_inches='tight'); fig.savefig(os.path.join(out, 'fig_met_equivalence.png'), dpi=200, bbox_inches='tight')
    print('wrote fig_met_equivalence.pdf/png in', out)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
