"""HN31: tabulate every v2 fit from met/HN_physics_joint_v2/log_*.txt into one CSV."""
import glob, json, csv, sys, os
rows=[]
for f in sorted(glob.glob('met/HN_physics_joint_v2/log_*.txt')):
    tag=os.path.basename(f)[4:-4]
    for l in open(f):
        k,_,j=l.partition(' ')
        if not j.startswith('{"nu"'): continue
        o=json.loads(j); b=o['beta']
        rows.append(dict(tag=tag,nu=o['nu'],beta_med=b['median'],q05=b['q05'],q95=b['q95'],
            pr_gt0=o['Pr_beta_gt_0'],grade=o['grade'],gate=o['gate_all_params'],
            worst_rhat=o['worst_rhat'],min_ess=o['min_ess'],
            phi=';'.join(f"{s}:{v['median']:.3f}" for s,v in o['phi'].items()),
            kurt=';'.join(f"{s}:{v:.2f}" for s,v in o.get('kurtosis_excess_scaled_innovations_post_mean',{}).items()),
            seconds=o.get('seconds')))
out='met/HN_physics_joint_v2/hn31_v2_table.csv'
w=csv.DictWriter(open(out,'w',newline=''),fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for r in rows: print(r['tag'],r['nu'],f"{r['beta_med']:.4f} ({r['q05']:.4f},{r['q95']:.4f}) Pr={r['pr_gt0']:.3f} {r['grade']} gate={r['gate']} R={r['worst_rhat']:.4f} ESS={r['min_ess']:.0f} phi {r['phi']} kurt {r['kurt']}")
