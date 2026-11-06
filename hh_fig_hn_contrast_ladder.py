"""hh_fig_hn_contrast_ladder.py v1.0 -- lane HN, CEAR v1.0.39, 2026-11-05 18:40 CST (19:40 ET).
Figure: every stratified response-filtration contrast of the HN lane on one axis (median and 90 % Bayesian-bootstrap band of a contrast in
d_R = 1 - rho_S), read from the published JSONs in met/HN_tensor_topology_v1/ at 26e45afd; rows whose JSON lacks the numbers are omitted, never guessed.
Purpose in the manuscript (HN-M45): to show that the stratified programme reached its support ceiling -- bands of +/-0.1 at 250-350 h -- so the
reader sees why the unified model (hh_physics_joint_v1) replaces it. Style: hh_style palette; navy = Hudson/mainland contrast, rust = SUPPORTED,
grey = og-wo control; shaded = HN-M25 sector negative-control band (-0.029, 0.039). Native VQA (hh_style.audit) 2026-11-05 on the eleven published
contrasts: offpage 0, collisions 0, walls 0 (glyph-level: tight 1, wide 1, overlap 2 -- tick-label kerning, recorded).
Usage: python hh_fig_hn_contrast_ladder.py  -> fig_hn_contrast_ladder.pdf/.png + met/HN_tensor_topology_v1/contrast_ladder_table.csv
"""
import json, os, sys, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, os.getcwd()); import hh_style as HS; HS.apply()
D = 'met/HN_tensor_topology_v1'
def J(n):
    p = os.path.join(D, n); return json.load(open(p)) if os.path.exists(p) else None
rows = []
c = J('conditional_response_v1.json')
if c: b = c['bayes_bootstrap']; rows.append(("HN-M25 sector: port - other (mainland scale)", b['median'], b['q05'], b['q95'], b['Pr_port_more_coherent'], b['grade'], f"{c['conditions']['port-sector, non-smoke']['n_hours']} vs {c['conditions']['other sectors, non-smoke']['n_hours']} h"))
for n, lab in (('traffic_tertile_withinhod_heavy_v1.json', 'HN-M36 heavy (allocated) tertile: high - low, within hour'), ('traffic_tertile_withinhod_volume_v1.json', 'HN-M36 volume tertile: high - low, within hour')):
    t = J(n)
    if t: b = t['bayes_bootstrap']; rows.append((lab, b['median'], b['q05'], b['q95'], b['Pr_high_more_coherent'], b['grade'], f"min common {t['min_common_mainland_hours']} h"))
s = J('stability_by_hour_v1.json')
if s:
    bb = s.get('bayes_bootstrap') or s.get('bb') or {}
    if 'median' in bb: rows.append(("HN-M38 stable - unstable, 15-19 h", bb['median'], bb['q05'], bb['q95'], bb.get('Pr_stable_less_coherent', bb.get('Pr_gt_0', float('nan'))), bb.get('grade', 'UNRESOLVED'), "612 stable h"))
L = J('lowwind_afternoon_v11.json')
if L:
    for k, r in L['rungs'].items():
        I = r.get('interaction_I', {})
        if 'median' in I: rows.append((f"HN-M43 {k}: I (Hudson, low - high wind){' [REPORTED]' if r['role']=='REPORTED' else ''}", I['median'], I['q05'], I['q95'], I['Pr_gt_0'], I['grade'], f"min common {r['min_common']} h" + ("; og-wo control SUPPORTED" if r.get('negative_control_og_wo_interaction', {}).get('grade') == 'SUPPORTED' else "")))
V = J('lowwind_afternoon_v1.json')
if V:
    for d in ('volume', 'dilution'):
        I = V[d]['negative_control_og_wo_interaction']
        if 'median' in I: rows.append((f"HN-M40 v1.0 og-wo control: I ({d})", I['median'], I['q05'], I['q95'], I['Pr_gt_0'], I['grade'] + ' (control)', f"{V[d]['min_common_hudson_mainland_hours']} h Hudson cells; control pair full"))
if not rows: sys.exit('no contrast JSONs found under ' + D)
pd.DataFrame(rows, columns=['contrast', 'median', 'q05', 'q95', 'Pr', 'grade', 'support']).to_csv(os.path.join(D, 'contrast_ladder_table.csv'), index=False)
fig, ax = plt.subplots(figsize=(7.4, 0.42 * len(rows) + 0.9)); y = np.arange(len(rows))[::-1]
for yi, (lab, m, lo, hi, pr, g, sup) in zip(y, rows):
    col = HS.RUST if g == 'SUPPORTED' else (HS.GREY if 'control' in g else HS.NAVY)
    ax.plot([lo, hi], [yi, yi], color=col, lw=1.6, solid_capstyle='butt'); ax.plot(m, yi, 'o', color=col, ms=4.5, mec=HS.INK, mew=0.4)
    ax.text(0.20, yi, f"Pr {pr:.2f}", va='center', ha='left', fontsize=7.5, color=HS.INK); ax.text(0.26, yi, sup.split(';')[0], va='center', ha='left', fontsize=7.5, color=HS.INK)
ax.axvline(0, color=HS.INK, lw=0.6); ax.axvspan(-0.029, 0.039, color=HS.PARCH, alpha=0.6, lw=0, zorder=0)
ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows], fontsize=7.5); ax.set_xlim(-0.17, 0.45); ax.set_xticks([-0.1, 0, 0.1])
ax.set_xlabel(r"contrast in $d_R = 1-\rho_S$ (median, 90 % band)", fontsize=8); ax.set_title("HN stratified contrasts, 2026-11-02 to 11-05", fontsize=9, loc='left')
for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig('fig_hn_contrast_ladder.pdf'); fig.savefig('fig_hn_contrast_ladder.png', dpi=200); print(HS.audit(['fig_hn_contrast_ladder.pdf'], verbose=False)); print(len(rows), 'rows')
