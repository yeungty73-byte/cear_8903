"""hh_network_mdm.py -- CEAR v1.0.12, 2026-10-10
Multiregression dynamic model (Queen & Smith 1993, JRSS-B 55:849) on the Drakewell weekday heavy
(FHWA class 8-13, all directions summed) daily series, 2026-01-05..2026-10-01.  The count network is a DAG;
each child node is a conjugate normal-gamma regression DLM on its observed parents (West & Harrison 1997,
ch. 4, 10), state evolution by discount factor delta in {1.00 (static), 0.98, 0.95}; nodes are conditionally
independent given parents, so the joint model is the product of the node DLMs and forecasting is exact.
Nodes and parents (tada_site_coordinates_v1 ids):
  510129 I-516 W of SR25 Conn        <- 510107 Brampton Rd E of Main + 511113 Grange Rd
  510649 Louisville Rd E of I-516     <- 510107 Brampton Rd E of Main
  510138 I-516 S of SR204            <- 510129 + 510649
Reported per node, delta, coefficient: filtered posterior mean and sd averaged over pre26 (04-27..07-14) and
post26 (07-15..10-01); terminal forecast sd sqrt(S_T); mean standardised one-step forecast error by window; and the
log Bayes factor of the time-varying model against the static one, summed within each window (West & Harrison 11.4).
Identification reading: the Brampton coefficient at 510129 is not determined (sd ~ coefficient, sign flips with
delta) because Brampton heavy/day (~237) is ~1.2 x the daily forecast sd at 510129 (~197); a complete diversion of
Brampton traffic would lie within one forecast sd.  Script reads tada_raw/drakewell/0000*.csv by default.
Outputs: met/hh_network_mdm_v1.csv
"""
import sys, glob, os, numpy as np, pandas as pd
from scipy import stats
START, END = '2026-01-05', '2026-10-01'
PRE = ('2026-04-27', '2026-07-14'); POST = ('2026-07-15', '2026-10-01')
NODES = [('510129', ['510107', '511113']), ('510649', ['510107']), ('510138', ['510129', '510649'])]
def load(f):
    d = pd.read_csv(f)
    if 'F1' not in d.columns or 'Statistic' not in d.columns: return None
    d = d[d.Statistic.astype(str).str.match(r'\d{4}-\d{2}-\d{2}')].copy(); d['date'] = pd.to_datetime(d.Statistic)
    for c in [f'F{i}' for i in range(8, 14)]: d[c] = pd.to_numeric(d[c], errors='coerce')
    d['heavy'] = d[[f'F{i}' for i in range(8, 14)]].sum(1)
    g = d.groupby('date').heavy.sum().loc[START:END]
    return g[g.index.dayofweek < 5]
def dlm_reg(y, X, delta):
    T, p = X.shape; m = np.zeros(p); C = np.eye(p) * 1e6; n = 1.0; S = float(np.var(y))
    M = np.zeros((T, p)); Cs = np.zeros((T, p)); lpd = np.zeros(T); es = np.zeros(T)
    for t in range(T):
        F = X[t]; a = m; R = C / delta; f = F @ a; Q = F @ R @ F + S; e = y[t] - f; A = R @ F / Q
        lpd[t] = stats.t.logpdf(e, df=n, scale=np.sqrt(Q)); es[t] = e / np.sqrt(Q)
        n1 = n + 1; S1 = S + (S / n1) * (e * e / Q - 1)
        m = a + A * e; C = (S1 / S) * (R - np.outer(A, A) * Q); S, n = S1, n1
        M[t] = m; Cs[t] = np.sqrt(np.diag(C))
    return M, Cs, S, lpd, es
def main(src_glob, out_dir):
    H = {}
    for f in sorted(glob.glob(src_glob)):
        g = load(f)
        if g is not None and len(g): H[os.path.basename(f)[6:12]] = g
    rows = []
    for child, parents in NODES:
        df = pd.concat({s: H[s] for s in [child] + parents}, axis=1).dropna(); df = df[(df > 0).all(axis=1)]
        X = np.column_stack([np.ones(len(df))] + [df[p].values for p in parents]); y = df[child].values
        pre = (df.index >= PRE[0]) & (df.index <= PRE[1]); post = df.index >= POST[0]
        R = {}
        for d in [1.0, 0.98, 0.95]:
            M, Cs, S, lpd, es = dlm_reg(y, X, d); R[d] = lpd
            for j, p in enumerate(['intercept'] + parents):
                rows.append(dict(node=child, parents='+'.join(parents), n=len(df), delta=d, coef=p,
                                 pre26_mean=round(M[pre, j].mean(), 3), pre26_sd=round(Cs[pre, j].mean(), 3),
                                 post26_mean=round(M[post, j].mean(), 3), post26_sd=round(Cs[post, j].mean(), 3)))
            rows.append(dict(node=child, parents='+'.join(parents), n=len(df), delta=d, coef='forecast_sd_T',
                             pre26_mean='', pre26_sd='', post26_mean=round(float(np.sqrt(S)), 1), post26_sd=''))
            rows.append(dict(node=child, parents='+'.join(parents), n=len(df), delta=d, coef='mean_std_forecast_error',
                             pre26_mean=round(es[pre].mean(), 2), pre26_sd=round(es[pre].std(), 2),
                             post26_mean=round(es[post].mean(), 2), post26_sd=round(es[post].std(), 2)))
        for d in [0.98, 0.95]:
            lb = R[d] - R[1.0]
            rows.append(dict(node=child, parents='+'.join(parents), n=len(df), delta=d, coef='logBF_vs_static',
                             pre26_mean=round(lb[pre].sum(), 2), pre26_sd='', post26_mean=round(lb[post].sum(), 2), post26_sd=''))
        rows.append(dict(node=child, parents='+'.join(parents), n=len(df), delta='', coef='window_means_heavy_per_day',
                         pre26_mean=str(df[pre].mean().round(0).to_dict()), pre26_sd='', post26_mean=str(df[post].mean().round(0).to_dict()), post26_sd=''))
    out = pd.DataFrame(rows); out.to_csv(os.path.join(out_dir, 'hh_network_mdm_v1.csv'), index=False); print(out.to_string(index=False))
if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'tada_raw/drakewell/0000*.csv', sys.argv[2] if len(sys.argv) > 2 else 'met')
