"""hh_network_mdm_multiprocess.py v0.3.1 -- CEAR v1.0.20, 2026-10-13 (v0.3.1: burn-in row, cumulative BF from 04-27, tau2 first-common-day label, pandas warnings; v0.3: station triple as arguments, fail-fast on empty glob, TAU2 guard; v0.2 -- CEAR v1.0.20, 2026-10-13 (v0.1: v1.0.12, 2026-10-10; v0.2 adds TAU2, the 2026-08-21 approach closure)
Queen & Albers (2009, JASA 104:669-681, s.6) multiprocess MDM test of causal ordering at the merge node,
scored around the opening tau = 2026-07-15. Two linear MDMs with identical conditional-independence structure
and opposite contemporaneous causal arcs between Brampton 510107 (B) and I-516 W of SR25 Conn 510129 (I),
Grange 511113 (G) exogenous to both:
  M1 (flow direction):  p(B_t | G_t) . p(I_t | B_t, G_t)
  M2 (reversed arc):    p(I_t | G_t) . p(B_t | I_t, G_t)
Each factor is a normal-gamma regression DLM (West & Harrison 1997 ch.4) with discount delta; the joint
one-step predictive is the product of the conditional predictives (Queen & Smith 1993, Result 2), so
log BF_t = log p(y_t | D_{t-1}, M1) - log p(y_t | D_{t-1}, M2) is exact and additive over days.
Queen & Albers' finding: orderings are indistinguishable in steady state (ratio ~1) and separate sharply at an
intervention that propagates through the arc (ratio 1.7e30 in their London network). Here the opening is the
intervention; a daily log BF that stays at 0 across tau means the intervention did not propagate through the
B -> I arc at the counters -- i.e. no detectable flow re-routing between Brampton Rd and 510129.
Reads tada_raw/drakewell/0000*.csv (weekday heavy class 8-13, all directions). Output: met/hh_network_mdm_multiprocess_v1.csv
"""
import sys, glob, os, numpy as np, pandas as pd
from scipy import stats
START, END, TAU = '2026-01-05', '2026-10-01', '2026-07-15'
TAU2 = '2026-08-21'   # v0.2: FRA 734163M closure of the Main St--Burnsed approach
TRIPLE = ['510129', '510107', '511113']   # v0.3: (I downstream, B upstream, G exogenous)
def load(f):
    d = pd.read_csv(f)
    if 'F1' not in d.columns or 'Statistic' not in d.columns: return None
    d = d[d.Statistic.astype(str).str.match(r'\d{4}-\d{2}-\d{2}')].copy(); d['date'] = pd.to_datetime(d.Statistic)
    for c in [f'F{i}' for i in range(8, 14)]: d[c] = pd.to_numeric(d[c], errors='coerce')
    d['heavy'] = d[[f'F{i}' for i in range(8, 14)]].sum(axis=1)
    g = d.groupby('date').heavy.sum().loc[START:END]; return g[g.index.dayofweek < 5]
def dlm_lpd(y, X, delta):
    T, p = X.shape; m = np.zeros(p); C = np.eye(p) * 1e6; n = 1.0; S = float(np.var(y)); lpd = np.zeros(T)
    for t in range(T):
        F = X[t]; a = m; R = C / delta; f = F @ a; Q = F @ R @ F + S; e = y[t] - f; A = R @ F / Q
        lpd[t] = stats.t.logpdf(e, df=n, scale=np.sqrt(Q)); n1 = n + 1; S1 = S + (S / n1) * (e * e / Q - 1)
        m = a + A * e; C = (S1 / S) * (R - np.outer(A, A) * Q); S, n = S1, n1
    return lpd
def main(src_glob, out_dir):
    H = {}
    for f in sorted(glob.glob(src_glob)):
        g = load(f)
        if g is not None and len(g): H[os.path.basename(f)[6:12]] = g
    if not H: raise SystemExit(f'no Drakewell daily files match {src_glob!r} -- pass the folder that holds the 22 0000*.csv files')
    missing = [s for s in TRIPLE if s not in H]
    if missing: raise SystemExit(f'stations {missing} not among the files found: {sorted(H)}')
    cov = {s: (H[s].index.min().date(), H[s].index.max().date(), int((H[s].index >= TAU).sum())) for s in TRIPLE}
    print('coverage (first, last, weekdays >= tau):', cov)
    df = pd.concat({s: H[s] for s in TRIPLE}, axis=1, sort=True).dropna(); df = df[(df > 0).all(axis=1)]
    one = np.ones(len(df)); I = df[TRIPLE[0]].values; B = df[TRIPLE[1]].values; G = df[TRIPLE[2]].values
    idx = np.arange(len(df)); tau = int(np.where(df.index >= TAU)[0][0])
    has2 = bool((df.index >= TAU2).any()); tau2 = int(np.where(df.index >= TAU2)[0][0]) if has2 else len(df)
    wins = [('burn-in 01-05..04-26 (diffuse prior)', np.asarray(df.index < '2026-04-27')),
            ('pre26 04-27..07-14', np.asarray((df.index >= '2026-04-27') & (df.index < TAU))),
            ('post26 07-15..10-01', np.asarray(df.index >= TAU)),
            ('tau-10..tau-1', (idx >= tau - 10) & (idx < tau)), ('tau..tau+9', (idx >= tau) & (idx < tau + 10)),
            ('tau2-10..tau2-1 (closure)', (idx >= tau2 - 10) & (idx < tau2)), ('tau2..tau2+9 (closure)', (idx >= tau2) & (idx < tau2 + 10)),
            ('07-15..08-20 open, approach open', np.asarray((df.index >= TAU) & (df.index < TAU2))),
            ('08-21..10-01 approach closed', np.asarray(df.index >= TAU2)),
            ('whole series', np.ones(len(df), bool))]
    rows = []
    for d in [0.98, 0.95]:
        M1 = dlm_lpd(B, np.column_stack([one, G]), d) + dlm_lpd(I, np.column_stack([one, B, G]), d)
        M2 = dlm_lpd(I, np.column_stack([one, G]), d) + dlm_lpd(B, np.column_stack([one, I, G]), d)
        lb = M1 - M2
        for lab, sl in wins:
            s = float(lb[sl].sum())
            rows.append(dict(delta=d, window=lab, n=int(sl.sum()), log_BF_M1_vs_M2=round(s, 3),
                             post_prob_M1_equal_prior=round(float(1 / (1 + np.exp(-s))), 4),
                             max_abs_daily_logBF=round(float(np.abs(lb[sl]).max()), 3)))
    out = pd.DataFrame(rows); out.to_csv(os.path.join(out_dir, f'hh_network_mdm_multiprocess_v3_{"_".join(TRIPLE)}.csv'), index=False)
    lb_dated = np.where(np.asarray(df.index >= '2026-04-27'), lb, 0.0)
    cum = pd.Series(np.cumsum(lb_dated), index=df.index); first = cum[cum.abs() >= 2.0]
    print('triple I,B,G =', TRIPLE, 'tau =', df.index[tau].date(), 'TAU2 requested =', TAU2, 'first common day >= TAU2 =', df.index[tau2].date() if has2 else f'none', 'n =', len(df)); print(out.to_string(index=False))
    print('first day |cumulative log BF from 04-27| >= 2 (delta 0.95):', first.index[0].date() if len(first) else 'never')
if __name__ == '__main__':
    if len(sys.argv) > 3: TAU2 = sys.argv[3]
    if len(sys.argv) > 6: TRIPLE = sys.argv[4:7]
    main(sys.argv[1] if len(sys.argv) > 1 else 'tada_raw/drakewell/0000*.csv', sys.argv[2] if len(sys.argv) > 2 else 'met')
