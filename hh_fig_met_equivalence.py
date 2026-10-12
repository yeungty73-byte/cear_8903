"""hh_fig_met_equivalence.py v0.2 -- 2026-10-11 CEAR v1.0.17
Draws fig_met_equivalence.{pdf,png}: (a) TV(W_a, W_b) on K = 86 sector x speed x stability cells for the three window pairs, against the
2008-2025 consecutive-year band (grey) and the sampling floor (dashed); (b) marginal shares Pr(Port), Pr(onshore), Pr(calm), Pr(k) by
window with the 2008-2025 port-share band. Inputs met/hh_met_equivalence_tv_v1.csv, met/hh_met_equivalence_marginals_v1.csv.
v0.2: window colours follow the repository convention of hh_figures.py v3.8 (fig_field, fig_dlm): ctrl25 = sage (the 2025 control),
post26 = rust (post-opening), pre26 = indigo; in (a) each pair takes the colour of its later window, with a square marker for the
post26-pre26 pair so the two rust pairs are told apart; historical bands and floors are grey. Style (white ground, wash grid, serif) is
hh_style, applied on import; the _run wrapper adds the rc audit. Titles are notation; the sentence belongs in the TeX caption.
Usage: python hh_fig_met_equivalence.py [outdir]
"""
import sys, os, pandas as pd, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
try:
    import hh_style; hh_style.apply()
except ImportError:
    pass
IND, RUST, SAGE, ORCH, INK, GREY = '#2B3F7A', '#9C3B1E', '#4A6B3A', '#93286B', '#14141A', '#8C8C86'
WCOL = {'ctrl25': SAGE, 'pre26': IND, 'post26': RUST}
PCOL = {'post26_vs_ctrl25': RUST, 'post26_vs_pre26': RUST, 'pre26_vs_ctrl25': IND}
PMK = {'post26_vs_ctrl25': 'o', 'post26_vs_pre26': 's', 'pre26_vs_ctrl25': 'o'}

def main(out='.'):
    tv = pd.read_csv('met/hh_met_equivalence_tv_v1.csv').set_index('pair')
    mg = pd.read_csv('met/hh_met_equivalence_marginals_v1.csv')
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.6), gridspec_kw={'width_ratios': [1, 1.35], 'wspace': 0.38})
    pairs = ['post26_vs_ctrl25', 'post26_vs_pre26', 'pre26_vs_ctrl25']
    lab = {'post26_vs_ctrl25': 'post26, ctrl25', 'post26_vs_pre26': 'post26, pre26', 'pre26_vs_ctrl25': 'pre26, ctrl25'}
    y = np.arange(len(pairs))[::-1]
    h = tv.loc['consecutive_years_2008-2025']; nf = tv.loc['sampling_noise_floor_ctrl25']
    a.axvspan(h.tv_lo, h.tv_hi, color='0.86', lw=0, label=r'$\mathrm{TV}(W_y,W_{y+1})$, 2008--2025', zorder=0)
    a.axvline(h.tv_mean, color=GREY, lw=0.8, zorder=1)
    a.axvline(nf.tv_mean, color=GREY, ls='--', lw=0.9, label='sampling floor', zorder=1)
    for yi, p in zip(y, pairs):
        r = tv.loc[p]; c = PCOL[p]
        a.errorbar(r.tv_mean, yi, xerr=[[r.tv_mean - r.tv_lo], [r.tv_hi - r.tv_mean]], fmt=PMK[p], color=c, mec='white', mew=0.6, ms=5, capsize=2, lw=1.1, zorder=3)
        if pd.notna(r.pct_among_all_hist_pairs):
            a.text(r.tv_hi + 0.008, yi, f'pct {r.pct_among_all_hist_pairs:.2f}', va='center', fontsize=6.5, color=c)
    a.set_yticks(y); a.set_yticklabels([lab[p] for p in pairs]); a.set_xlim(0.05, 0.45); a.set_ylim(-0.7, len(pairs) - 0.3)
    a.set_xlabel(r'$\mathrm{TV}(W_a, W_b)$, $K=86$'); a.set_title(r'(a) $\mathrm{TV}(W_a,W_b)$ vs. $\mathrm{TV}(W_y,W_{y+1})$')
    a.legend(loc='lower right', fontsize=6)
    vars_ = ['port', 'onshore_pm', 'calm', 'stab_S', 'stab_N', 'stab_U']
    vlab = {'port': 'Port', 'onshore_pm': 'onshore', 'calm': 'calm', 'stab_S': 'stable', 'stab_N': 'neutral', 'stab_U': 'unstable'}
    wins = ['ctrl25', 'pre26', 'post26']; off = {'ctrl25': -0.22, 'pre26': 0.0, 'post26': 0.22}
    x = np.arange(len(vars_))
    pb = mg[(mg.window == 'placebo_2008-2025') & (mg['var'] == 'port')].iloc[0]
    b.add_patch(plt.Rectangle((x[0] - 0.42, pb.lo), 0.84, pb.hi - pb.lo, color='0.86', lw=0, zorder=0, label=r'$\Pr(\mathrm{Port})$, 2008--2025'))
    for w in wins:
        d = mg[(mg.window == w) & (mg['var'].isin(vars_))].set_index('var').loc[vars_]
        b.bar(x + off[w], d.value, width=0.2, color=WCOL[w], label=w, zorder=2)
        b.errorbar(x + off[w], d.value, yerr=[d.value - d.lo, d.hi - d.value], fmt='none', ecolor=INK, lw=0.6, capsize=1.5, zorder=3)
    b.set_xticks(x); b.set_xticklabels([vlab[v] for v in vars_]); b.set_ylabel(r'$\Pr(\cdot \mid W)$'); b.set_ylim(0, 0.64)
    b.set_title(r'(b) $\Pr(\mathrm{Port}),\ \Pr(\mathrm{onshore}),\ \Pr(\mathrm{calm}),\ \Pr(k)$ by $W$'); b.legend(fontsize=6, ncol=4, loc='upper right')
    for ax in (a, b):
        ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    os.makedirs(out, exist_ok=True)
    fig.savefig(os.path.join(out, 'fig_met_equivalence.pdf'), bbox_inches='tight'); fig.savefig(os.path.join(out, 'fig_met_equivalence.png'), dpi=300, bbox_inches='tight')
    plt.close(fig); print('wrote fig_met_equivalence.pdf/png in', out)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
