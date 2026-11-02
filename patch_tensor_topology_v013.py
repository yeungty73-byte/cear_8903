"""patch_tensor_topology_v013.py -- lane HN, 2026-11-01 22:05 CST. hh_tensor_topology_v1.py v1.2.1 -> v1.3.
Restores fbcp_Xhat.npy / fbcp_predvar.npy (dropped by v1.2) and adds the assumption-(i) noise check promised in HN-M8:
residual ACF at lags 1 and 24 h on observed cells per site x variable; ACF24 > 0.3 at any series triggers the day x hour-of-day re-shape.
Anchored, idempotent."""
import sys
p = 'hh_tensor_topology_v1.py'; s = open(p, encoding='utf-8').read()
if 'fbcp_noise_check.json' in s: print('already v1.3'); sys.exit(0)
A = "        np.save(os.path.join(a.out, 'fbcp_A_site.npy'), f['A'][0]); np.save(os.path.join(a.out, 'fbcp_A_time.npy'), f['A'][1]); np.save(os.path.join(a.out, 'fbcp_A_var.npy'), f['A'][2])\n"
B = "        np.save(os.path.join(a.out, 'fbcp_A_site.npy'), f['A'][0]); np.save(os.path.join(a.out, 'fbcp_A_time.npy'), f['A'][1]); np.save(os.path.join(a.out, 'fbcp_A_var.npy'), f['A'][2])\n        np.save(os.path.join(a.out, 'fbcp_Xhat.npy'), f['Xhat']); np.save(os.path.join(a.out, 'fbcp_predvar.npy'), f['pred_var'])\n        # v1.3 noise check (assumption i): residual ACF on observed cells, per site x variable series, lags 1 and 24; rule: ACF24 > 0.3 -> re-shape to site x day x hour-of-day x variable\n        Rz = np.where(Os, Zs - f['Xhat'], np.nan); noise = {}\n        for s_i, s in enumerate(sites):\n            for v_i, v in enumerate(vars_):\n                r = Rz[s_i, :, v_i]\n                def acf(L):\n                    a_, b_ = r[:-L], r[L:]; m = ~np.isnan(a_) & ~np.isnan(b_)\n                    return float(np.corrcoef(a_[m], b_[m])[0, 1]) if m.sum() > 100 else None\n                noise[f'{v}_{s}'] = dict(acf1=acf(1), acf24=acf(24), n=int((~np.isnan(r)).sum()), sd=float(np.nanstd(r)))\n        flag = [k for k, d in noise.items() if d['acf24'] is not None and d['acf24'] > 0.3]\n        json.dump(dict(residual_acf=noise, acf24_over_0p3=flag, action='re-shape to site x day x hour-of-day x variable if any flagged' if flag else 'none required'),\n                  open(os.path.join(a.out, 'fbcp_noise_check.json'), 'w'), indent=1)\n        print('noise check: flagged', flag)\n"

assert s.count(A) == 1, 'anchor changed'
s = s.replace(A, B).replace('hh_tensor_topology_v1.py v1.2.1 (', 'hh_tensor_topology_v1.py v1.3 (')
open(p, 'w', encoding='utf-8', newline='').write(s); print('patched -> v1.3')
