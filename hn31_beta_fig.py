"""HN31 figure: beta posterior (median, 90% interval) per specification, v1.1 legacy vs v2.
Panels by dose (beta scale is dose-specific; no cross-panel comparison of magnitudes)."""
import json, glob, csv
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
DEN, AMB, INK, GREY = '#2C5F8A', '#D4A843', '#1F2430', '#8A8F98'
leg = []
for f in sorted(glob.glob('met/HN_physics_joint_v1/summary_T_*.json')):
    dose = f.split('_')[-1][:-5]; o = json.load(open(f))
    for nu, v in o['fits'].items():
        b = v['beta']; leg.append(dict(dose=dose, label=f"v1.1 row-adjacent, fill0, nu={nu}", m=b['median'], lo=b['q05'], hi=b['q95'], pr=v['Pr_beta_gt_0'], v2=False))
new = []
for r in csv.DictReader(open('met/HN_physics_joint_v2/hn31_v2_table.csv')):
    if r['gate'] != 'True': continue  # ungated cells are not graded or shown
    dose, gaps, mask = r['tag'].split('_')[:3]; nu = r['nu'].replace('inf', 'inf').replace('.0', '')
    new.append(dict(dose=dose, label=f"v2 {'gap-aware' if gaps=='aware' else 'row-adjacent'}, {mask}, nu={nu}", m=float(r['beta_med']), lo=float(r['q05']), hi=float(r['q95']), pr=float(r['pr_gt0']), v2=True))
doses = ['linear', 'log1p', 'rank']
rows = {d: [x for x in leg + new if x['dose'] == d] for d in doses}
h = [max(1, len(rows[d])) for d in doses]
fig, axs = plt.subplots(3, 1, figsize=(7.0, 0.36 * sum(h) + 1.9), gridspec_kw=dict(height_ratios=h))
for ax, d in zip(axs, doses):
    R = rows[d]
    for i, x in enumerate(R):
        y = len(R) - 1 - i; c = AMB if x['v2'] else DEN; mk = 'o' if x['v2'] else 's'
        ax.plot([x['lo'], x['hi']], [y, y], color=c, lw=2.2, solid_capstyle='butt')
        ax.plot(x['m'], y, mk, color=c, mec=INK, mew=0.6, ms=6)
        ax.text(1.01, y, f"Pr(\u03b2>0)={x['pr']:.3f}", transform=ax.get_yaxis_transform(), va='center', fontsize=7.5, color=INK)
    ax.axvline(0, color=GREY, lw=0.8, ls='--')
    ax.set_yticks(range(len(R))); ax.set_yticklabels([x['label'] for x in R][::-1], fontsize=7.5)
    ax.set_title(f"dose = {d}  (\u03b2 per unit of {d} exposure)", fontsize=8.5, loc='left', color=INK)
    ax.tick_params(axis='x', labelsize=7.5); ax.set_ylim(-0.6, len(R) - 0.4)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
axs[-1].set_xlabel('\u03b2 (posterior median, 90% interval)', fontsize=8)
fig.legend(handles=[plt.Line2D([], [], color=DEN, marker='s', lw=2, mec=INK, label='v1.1 (HN-M80): row-adjacent AR(1), missing exposure filled with 0'),
                    plt.Line2D([], [], color=AMB, marker='o', lw=2, mec=INK, label='v2 (HN31): construction as labelled')],
           loc='lower center', ncol=1, fontsize=7.5, frameon=False, bbox_to_anchor=(0.45, 0.0))
fig.tight_layout(rect=(0, 0.07, 0.86, 1))
fig.savefig('fig_HN31_beta_v2.pdf'); fig.savefig('met/HN_physics_joint_v2/fig_HN31_beta_v2.png', dpi=160)
print('wrote fig_HN31_beta_v2.pdf')
