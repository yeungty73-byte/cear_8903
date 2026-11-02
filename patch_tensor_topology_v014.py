"""patch_tensor_topology_v014.py -- lane HN, 2026-11-02 07:50 CST (08:50 ET). hh_tensor_topology_v1.py v1.3 -> v1.4.
Cause: fbcp_noise_check.json at 7a368523 shows residual ACF(1) 0.21-0.79 everywhere and ACF(24) 0.35/0.43 at Tybee PM2.5: the i.i.d. noise
assumption fails at lag 1 universally and at lag 24 at the reference site. Native fixture (3 sites x 2880 h x 2 vars, diurnal x site
amplitude + AR(0.9) day drift, 20 % missing) reproduced the symptom: v1.3 settings recover rank 1 of 2 and leave residual ACF24 = 0.50.
Root cause found: posterior covariance initialised at V = I (Zhao sec. 3.2.5) inflates the first-sweep var_term by R x sum(I_n), so tau
starts far too small and ARD prunes the weaker true component before it can grow. With V = 1e-3 I the fixture recovers rank 2,
rse 0.195 (from 0.255) and residual ACF24 0.18/0.01/0.16 (from 0.50/0.02/0.50). The day x hour-of-day re-shape was also tried on the
fixture and did NOT help (rank 1 in every initialisation, even noise-free): it is shelved, not shipped. Anchored, idempotent."""
import sys
p = 'hh_tensor_topology_v1.py'; s = open(p, encoding='utf-8').read()
if 'vinit' in s: print('already v1.4'); sys.exit(0)
A = '    V = [np.tile(np.eye(R), (I, 1, 1)) for I in dims]\n    lam = np.ones(R); tau = 1.0; M = O.sum()\n'
A2 = "def fbcp(Y, O, R, iters=100, a0=1e-6, tol=1e-6, seed=0, init='svd'):\n"
A3 = '        f = fbcp(Zs, Os, R=a.rank, iters=a.iters, init=a.init)\n'
A4 = "ap.add_argument('--init', default='svd', choices=['svd', 'random'])\n"
B = '    V = [np.tile(vinit * np.eye(R), (I, 1, 1)) for I in dims]   # v1.4: vinit=1e-3; V=I inflated the first-sweep var_term and over-pruned (HN-M12 fixture)\n    lam = np.ones(R); tau = 1.0; M = O.sum()\n'
B2 = "def fbcp(Y, O, R, iters=100, a0=1e-6, tol=1e-6, seed=0, init='svd', vinit=1e-3):\n"
B3 = '        f = fbcp(Zs, Os, R=a.rank, iters=a.iters, init=a.init, vinit=a.vinit)\n'
B4 = "ap.add_argument('--init', default='svd', choices=['svd', 'random']); ap.add_argument('--vinit', type=float, default=1e-3)\n"

for a in (A, A2, A3, A4):
    assert s.count(a) == 1, 'anchor changed: ' + a[:60]
s = s.replace(A, B).replace(A2, B2).replace(A3, B3).replace(A4, B4).replace('hh_tensor_topology_v1.py v1.3 (', 'hh_tensor_topology_v1.py v1.4 (')
open(p, 'w', encoding='utf-8', newline='').write(s); print('patched -> v1.4')
