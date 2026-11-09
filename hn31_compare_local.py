"""HN31: compare a local re-fit (tag local_linear_aware_strict) with the sandbox fit (tag linear_aware_strict), nu=3.
PASS if |median diff| < 0.25 * (q95-q05) of the sandbox fit and Pr(beta>0) differs by < 0.05 (Monte Carlo tolerance, different RNG streams)."""
import json, sys
def get(tag):
    for l in open(f'met/HN_physics_joint_v2/log_{tag}.txt'):
        k, _, j = l.partition(' ')
        if j.startswith('{"nu"'):
            o = json.loads(j)
            if o['nu'] == 3.0: return o
    sys.exit(f'no nu=3 fit in log_{tag}.txt')
s, l = get('linear_aware_strict'), get('local_linear_aware_strict')
w = s['beta']['q95'] - s['beta']['q05']; dm = abs(s['beta']['median'] - l['beta']['median']); dp = abs(s['Pr_beta_gt_0'] - l['Pr_beta_gt_0'])
ok = dm < 0.25 * w and dp < 0.05 and l['gate_all_params']
print(f"sandbox beta {s['beta']['median']:.4f} Pr {s['Pr_beta_gt_0']:.3f} | local beta {l['beta']['median']:.4f} Pr {l['Pr_beta_gt_0']:.3f} gate {l['gate_all_params']} | |dmed| {dm:.4f} (tol {0.25*w:.4f}) |dPr| {dp:.3f} (tol 0.05) -> {'PASS' if ok else 'FAIL'}")
open('met/HN_physics_joint_v2/local_compare_HN31.txt', 'w').write(('PASS' if ok else 'FAIL') + '\n')
