"""hh_conditional_response_v1.py -- lane HN, 2026-11-02 14:30 CST (15:30 ET). Response filtration of the four receptors conditional on
wind sector and stability, from hh_hourly_v2.csv (wide). Conditions: port-sector hours (any mainland fromport_* true, non-smoke), other
sectors (non-smoke), stable PG 6-7, unstable PG 1-3, and the port x stability cells. d_R = 1 - Spearman rho on common hours (>= 200).
Contrast: mainland merge scale (second-smallest pairwise distance among hudson, ogeecheeton, woodville) under port minus other, Bayesian
bootstrap with Dirichlet(1,...,1) weights on 168-h blocks. Run natively 2026-11-02 on the 20 472-h panel; output met/HN_tensor_topology_v1/conditional_response_v1.json.
Rule I1: header printed first. numpy 2 safe (no trapz)."""
import sys, json, numpy as np, pandas as pd
panel = sys.argv[1] if len(sys.argv) > 1 else 'hh_hourly_v2.csv'; out = sys.argv[2] if len(sys.argv) > 2 else 'met/HN_tensor_topology_v1/conditional_response_v1.json'
df = pd.read_csv(panel); print('header:', list(df.columns)[:12], '...')
sites = ['hudson', 'ogeecheeton', 'tybee', 'woodville']; T = len(df)
Y = np.vstack([df[f'pm25_{s}'].values for s in sites]); M = ~np.isnan(Y); Y0 = np.nan_to_num(Y)
anyport = (df.fromport_ogeecheeton | df.fromport_hudson | df.fromport_woodville).values; ns = ~df.smoke.values
cond = {'port-sector, non-smoke': anyport & ns, 'other sectors, non-smoke': ~anyport & ns, 'stable (PG 6-7)': df.pg_class.values >= 6,
        'unstable (PG 1-3)': df.pg_class.values <= 3, 'port & stable': anyport & ns & (df.pg_class.values >= 6), 'port & unstable': anyport & ns & (df.pg_class.values <= 3)}
def h0(D):
    n = D.shape[0]; parent = list(range(n))
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    o = []
    for w, i, j in sorted((D[i, j], i, j) for i in range(n) for j in range(i + 1, n)):
        ri, rj = find(i), find(j)
        if ri != rj: parent[ri] = rj; o.append((round(float(w), 4), sites[i], sites[j]))
    return o
def dR(sel, w=None):
    n = 4; D = np.ones((n, n))
    for i in range(n):
        D[i, i] = 0
        for j in range(i + 1, n):
            c = M[i] & M[j] & sel
            if c.sum() < 200: continue
            a = pd.Series(Y0[i, c]).rank().values; b = pd.Series(Y0[j, c]).rank().values
            if w is None: D[i, j] = D[j, i] = 1 - np.corrcoef(a, b)[0, 1]
            else:
                ww = w[c] / w[c].sum(); ma, mb = (ww * a).sum(), (ww * b).sum()
                D[i, j] = D[j, i] = 1 - (ww * (a - ma) * (b - mb)).sum() / np.sqrt((ww * (a - ma) ** 2).sum() * (ww * (b - mb) ** 2).sum())
    return D
res = {}
for k, sel in cond.items():
    D = dR(sel); res[k] = dict(n_hours=int(sel.sum()), h0=h0(D), rho=dict(og_wo=round(1 - D[1, 3], 3), hu_og=round(1 - D[0, 1], 3), og_ty=round(1 - D[1, 2], 3), hu_wo=round(1 - D[0, 3], 3)))
    print(k, res[k])
rng = np.random.default_rng(3); nb = int(np.ceil(T / 168)); diff = []
def mainland_scale(sel, w):
    D = dR(sel, w); d = sorted(D[i, j] for i in range(4) for j in range(i + 1, 4) if 2 not in (i, j)); return d[1]
for _ in range(300):
    w = np.repeat(rng.dirichlet(np.ones(nb)), 168)[:T] * nb; diff.append(mainland_scale(cond['port-sector, non-smoke'], w) - mainland_scale(cond['other sectors, non-smoke'], w))
diff = np.array(diff); p = float((diff < 0).mean()); grade = 'SUPPORTED' if p >= 0.95 else ('CONTRADICTED' if p <= 0.05 else 'UNRESOLVED')
bb = dict(statistic='mainland merge scale, port-sector minus other sectors', median=float(np.median(diff)), q05=float(np.quantile(diff, .05)), q95=float(np.quantile(diff, .95)), Pr_port_more_coherent=p, grade=grade, draws=300, block_hours=168)
print(bb); json.dump(dict(conditions=res, bayes_bootstrap=bb), open(out, 'w'), indent=1)
