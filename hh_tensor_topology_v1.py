"""hh_tensor_topology_v1.py v1.6 (lane HN, CEAR v1.0.39, 2026-11-01; v1.1 wide-panel loader via patch_tensor_topology_v011)
Topological EDA + Bayesian CP (Zhao, Zhang & Cichocki 2014, FBCP) on the CEAR space-time-variable tensor.
numpy/pandas only.  Rules before runs (directive items 2,4,5,7):
  axes      : site x hour(UTC) x variable; unit = accepted hourly value; entries absent in the panel -> mask 0 (unavailable),
              structural absences (variable not measured at site) -> mask 0 and recorded in axes.json, zeros kept as zeros.
  distance  : (a) geographic haversine km between sites; (b) availability d_A = 1 - Jaccard(A_s, A_t);
              (c) response d_R = 1 - Spearman rho on common hours (exploratory, response-informed).
  filtration: Vietoris-Rips (flag) on each distance; H0 via union-find, H1 via Z2 boundary reduction (n<=80).
  stability : bottleneck distance between H0 diagrams of two filtrations on scale-normalised distances;
              block-bootstrap (7-day blocks) of d_R to separate resampling stability from posterior uncertainty.
Usage:
  python hh_tensor_topology_v1.py --selftest
  python hh_tensor_topology_v1.py --panel hh_hourly_v2.csv --timecol hour_utc --vars pm25,no2,pm25loc,excess --out met/HN_tensor_topology_v1 --fbcp
Self-test result (native, 2026-11-01): H0 deaths = MST weights; H1(unit square) = [1, sqrt2]; bottleneck identities;
  FBCP on 10x10x8 rank-3, 40% missing, SNR 20 dB: eff_rank 3, RSE(missing) 0.050, 90% coverage 0.906, 13 iterations.
"""
import argparse, json, os, sys, itertools, hashlib
import numpy as np, pandas as pd

# ---------- persistence ----------
def h0_union_find(D):
    n = D.shape[0]; parent = list(range(n))
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    edges = sorted((D[i, j], i, j) for i in range(n) for j in range(i + 1, n))
    deaths = []
    for w, i, j in edges:
        ri, rj = find(i), find(j)
        if ri != rj: parent[ri] = rj; deaths.append((0.0, float(w), i, j))
    return deaths  # n-1 finite bars, one infinite bar implied

def rips_h1(D, maxscale=None):
    """Z2 persistent H1 of the Vietoris-Rips flag complex up to 2-simplices (standard column reduction)."""
    n = D.shape[0]; maxscale = np.inf if maxscale is None else maxscale
    simp = [((i,), 0.0) for i in range(n)]
    for i, j in itertools.combinations(range(n), 2):
        if D[i, j] <= maxscale: simp.append(((i, j), float(D[i, j])))
    for i, j, k in itertools.combinations(range(n), 3):
        d = max(D[i, j], D[i, k], D[j, k])
        if d <= maxscale: simp.append(((i, j, k), float(d)))
    simp.sort(key=lambda s: (s[1], len(s[0]), s[0]))
    idx = {s[0]: a for a, s in enumerate(simp)}
    cols = []
    for s, _ in simp:
        if len(s) == 1: cols.append(set()); continue
        cols.append({idx[f] for f in itertools.combinations(s, len(s) - 1)})
    low = {}; pairs = []
    for a, c in enumerate(cols):
        c = set(c)
        while c:
            l = max(c)
            if l in low: c ^= cols[low[l]]
            else: low[l] = a; cols[a] = c; pairs.append((l, a)); break
        else: cols[a] = c
    bars = []
    for b, d in pairs:
        if len(simp[b][0]) == 2 and simp[d][1] > simp[b][1]: bars.append((simp[b][1], simp[d][1]))
    killed = {b for b, _ in pairs}; positive_edges = {a for a, c in enumerate(cols) if len(simp[a][0]) == 2 and not c}
    inf_bars = [(simp[a][1], np.inf) for a in positive_edges if a not in killed and a not in low.values()]
    return bars, inf_bars

def bottleneck(A, B):
    """Bottleneck distance between finite diagrams A, B (lists of (b,d)); diagonal padding; exact via bipartite matching on threshold."""
    A = [tuple(a) for a in A]; B = [tuple(b) for b in B]
    def cost(p, q): return max(abs(p[0] - q[0]), abs(p[1] - q[1]))
    def diag(p): return (p[1] - p[0]) / 2.0
    cands = sorted({cost(p, q) for p in A for q in B} | {diag(p) for p in A} | {diag(q) for q in B} | {0.0})
    nA, nB = len(A), len(B)
    def feasible(eps):
        L = nA + nB; adj = [[] for _ in range(L)]
        for i, p in enumerate(A):
            for j, q in enumerate(B):
                if cost(p, q) <= eps: adj[i].append(j)
            if diag(p) <= eps: adj[i].append(nB + i)
        for j, q in enumerate(B):
            if diag(q) <= eps: adj[nA + j].append(j)
            for i in range(nA): adj[nA + j].append(nB + i)
        match = [-1] * (nA + nB)
        def dfs(u, seen):
            for v in adj[u]:
                if v in seen: continue
                seen.add(v)
                if match[v] < 0 or dfs(match[v], seen): match[v] = u; return True
            return False
        return all(dfs(u, set()) for u in range(L))
    lo, hi = 0, len(cands) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(cands[mid]): hi = mid
        else: lo = mid + 1
    return cands[lo]

# ---------- distances ----------
def haversine_km(lat, lon):
    R = 6371.0088; la, lo = np.radians(lat), np.radians(lon)
    dla = la[:, None] - la[None, :]; dlo = lo[:, None] - lo[None, :]
    a = np.sin(dla / 2) ** 2 + np.cos(la)[:, None] * np.cos(la)[None, :] * np.sin(dlo / 2) ** 2
    return 2 * R * np.arcsin(np.sqrt(np.clip(a, 0, 1)))

def jaccard_distance(masks):
    n = masks.shape[0]; D = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            u = (masks[i] | masks[j]).sum(); D[i, j] = D[j, i] = 1 - (masks[i] & masks[j]).sum() / u if u else 1.0
    return D

def spearman_distance(Y, M, min_common=200):
    n = Y.shape[0]; D = np.ones((n, n)); C = np.zeros((n, n), int)
    for i in range(n):
        D[i, i] = 0
        for j in range(i + 1, n):
            c = M[i] & M[j]; C[i, j] = C[j, i] = c.sum()
            if c.sum() >= min_common:
                a = pd.Series(Y[i, c]).rank().values; b = pd.Series(Y[j, c]).rank().values
                r = np.corrcoef(a, b)[0, 1]; D[i, j] = D[j, i] = 1 - r
    return D, C

# ---------- FBCP (Zhao et al. 2014, eqs 17, 25, 29, 35) ----------
def fbcp(Y, O, R, iters=100, a0=1e-6, tol=1e-6, seed=0, init='svd', vinit=1e-3):
    """v1.2: init='svd' follows Zhao et al. 2014 sec. 3.2.5 (A(n) = U(n) Sigma(n)^1/2 of the mode-n matricisation); VB reaches a local
    minimum only, and on the real panel random N(0,I) init collapsed every component within three sweeps (fbcp.json of d43fb047)."""
    rng = np.random.default_rng(seed); dims = Y.shape; N = len(dims); Yo = np.where(O, Y, 0.0)
    if init == 'svd':
        A = []
        for n in range(N):
            Mn = np.moveaxis(Yo, n, 0).reshape(dims[n], -1); U, S, _ = np.linalg.svd(Mn, full_matrices=False); k = min(R, len(S))
            An = np.zeros((dims[n], R)); An[:, :k] = U[:, :k] * np.sqrt(S[:k])
            if k < R: An[:, k:] = rng.standard_normal((dims[n], R - k)) * 1e-2
            A.append(An)
    else: A = [rng.standard_normal((I, R)) for I in dims]
    V = [np.tile(vinit * np.eye(R), (I, 1, 1)) for I in dims]   # v1.4: vinit=1e-3; V=I inflated the first-sweep var_term and over-pruned (HN-M12 fixture)
    lam = np.ones(R); tau = 1.0; M = O.sum()
    def khatri(skip):
        K = None
        for k in range(N):
            if k == skip: continue
            K = A[k] if K is None else np.einsum('ir,jr->ijr', K, A[k]).reshape(-1, R)
        return K
    def recon():
        X = A[0]
        for k in range(1, N): X = np.einsum('...r,jr->...jr', X, A[k])
        return X.sum(-1)
    hist = []
    for it in range(iters):
        for n in range(N):
            Yn = np.moveaxis(Yo, n, 0).reshape(dims[n], -1); On = np.moveaxis(O, n, 0).reshape(dims[n], -1)
            others = [k for k in range(N) if k != n]
            B = None
            for k in others:
                Bk = np.einsum('ir,is->irs', A[k], A[k]) + V[k]
                B = Bk if B is None else np.einsum('irs,jrs->ijrs', B, Bk).reshape(-1, R, R)
            K = khatri(n)
            for i in range(dims[n]):
                o = On[i].astype(bool)
                S = tau * B[o].sum(0) + np.diag(lam)
                Vi = np.linalg.inv(S); V[n][i] = Vi
                A[n][i] = tau * Vi @ (K[o].T @ Yn[i, o])
        cM = a0 + 0.5 * sum(dims); dM = a0 + 0.5 * sum((A[n] ** 2).sum(0) + V[n][:, np.arange(R), np.arange(R)].sum(0) for n in range(N))
        lam = cM / dM
        X = recon(); res = ((Yo - X) ** 2)[O].sum()
        var_term = 0.0
        for n in range(N):
            On = np.moveaxis(O, n, 0).reshape(dims[n], -1); K = khatri(n)
            for i in range(dims[n]):
                o = On[i].astype(bool); var_term += np.einsum('jr,rs,js->', K[o], V[n][i], K[o]) / N
        aM = a0 + 0.5 * M; bM = a0 + 0.5 * (res + var_term); tau = aM / bM
        eff_rank = int(((A[0] ** 2).sum(0) > 1e-3 * (A[0] ** 2).sum(0).max()).sum())
        hist.append(dict(it=it, rse_obs=float(np.sqrt(res / max((Yo ** 2)[O].sum(), 1e-12))), tau=float(tau), eff_rank=eff_rank))
        if it > 2 and abs(hist[-1]['rse_obs'] - hist[-2]['rse_obs']) < tol: break
    Xhat = recon()
    pred_var = np.full(dims, bM / aM)
    for n in range(N):
        K = khatri(n); term = np.einsum('jr,irs,js->ij', K, V[n], K)
        pred_var += np.moveaxis(term.reshape([dims[n]] + [dims[k] for k in range(N) if k != n]), 0, n)
    nu = 2 * aM; pred_var *= nu / (nu - 2)
    return dict(A=A, lam=lam, tau=tau, Xhat=Xhat, pred_var=pred_var, hist=hist, nu=nu)

# ---------- window and aggregation verdict (v1.2) ----------
def densest_window(O, w):
    """Start index of the length-w hour window with the most observed entries; returns (start, end, observed fraction)."""
    cnt = O.sum(axis=(0, 2)); cs = np.concatenate([[0], np.cumsum(cnt)]); w = min(w, len(cnt))
    sums = cs[w:] - cs[:-w]; s = int(np.argmax(sums)); return s, s + w, float(sums[s] / (w * O.shape[0] * O.shape[2]))

def temporal_factor_verdict(At, hours, lam):
    """Fig. 10 aggregation rule. For each retained temporal factor column, regress on harmonics of 24 h, 168 h and 8766 h (annual).
    Share of variance in the annual harmonic vs. diurnal+weekly decides: annual share < 0.1 => within-year structure dominates, annual pooling
    is not licensed; annual share > 0.5 => annual means are admissible summaries. Between: report, no verdict."""
    t = np.arange(len(hours), dtype=float); keep = (At ** 2).sum(0) > 1e-3 * (At ** 2).sum(0).max(); out = []
    H = lambda P: np.column_stack([np.sin(2 * np.pi * t / P), np.cos(2 * np.pi * t / P)])
    X = np.column_stack([np.ones_like(t), H(24), H(168), H(8766)])
    for r in np.where(keep)[0]:
        y = At[:, r]; beta, *_ = np.linalg.lstsq(X, y, rcond=None); tot = ((y - y.mean()) ** 2).sum()
        parts = {'diurnal': X[:, 1:3] @ beta[1:3], 'weekly': X[:, 3:5] @ beta[3:5], 'annual': X[:, 5:7] @ beta[5:7]}
        share = {k: float((v ** 2).sum() / tot) if tot > 0 else 0.0 for k, v in parts.items()}
        resid = float(((y - X @ beta) ** 2).sum() / tot) if tot > 0 else 1.0
        if len(t) < 8766: verdict = 'span shorter than one year: annual share not identifiable'
        elif resid > 0.8: verdict = 'withheld: factor is not periodic (harmonics explain < 20 %); aggregation rule undetermined by harmonics'
        else: verdict = 'annual pooling not licensed' if share['annual'] < 0.1 else ('annual means admissible' if share['annual'] > 0.5 else 'no verdict')
        yc = y - y.mean(); acf = {f'lag_{L}': float(np.corrcoef(yc[:-L], yc[L:])[0, 1]) for L in (1, 24, 168) if len(yc) > L + 10}
        F = np.abs(np.fft.rfft(yc)) ** 2; freqs = np.fft.rfftfreq(len(yc), d=1.0); F[0] = 0.0
        top = np.argsort(F)[::-1][:5]; peaks = [dict(period_hours=float(1 / freqs[k]) if freqs[k] > 0 else float('inf'), power_share=float(F[k] / F.sum())) for k in top]
        months = pd.Series(y, index=pd.DatetimeIndex(hours)).resample('MS').mean(); monthly = {str(k.date()): float(v) for k, v in months.items()}
        bm = pd.Series(y, index=pd.DatetimeIndex(hours)); between_month_share = float(bm.groupby(bm.index.tz_convert(None).to_period('M')).transform('mean').var() / bm.var()) if bm.var() > 0 else 0.0
        out.append(dict(component=int(r), lam=float(lam[r]), share=share, residual_share=resid, acf=acf, periodogram_peaks=peaks, between_month_variance_share=between_month_share,
                        monthly_mean=monthly, span_hours=int(len(t)), verdict=verdict))
    return out

# ---------- Betti-0 curves (v1.5; Ballester et al. 2026 sec. 3.1.8) ----------
def betti0(deaths, grid):
    """beta_0(eps) = number of components alive at eps = 1 + #{finite deaths > eps}."""
    d = np.sort(np.asarray(deaths, float)); return np.array([1 + int((d > e).sum()) for e in grid])

def betti_summary(h0A, h0R, boot_deaths, grid=None):
    """Betti-0 curves of the availability and response H0 diagrams on a common eps grid, their L1 distance, and the block-bootstrap
    band of the response curve (pointwise 5-95 %) with the bootstrap distribution of the L1 distance to the availability curve.
    Resampling stability only; no posterior is attached."""
    grid = np.linspace(0, 1, 201) if grid is None else grid
    bA = betti0([d for _, d, _, _ in h0A], grid); bR = betti0([d for _, d, _, _ in h0R], grid)
    _trap = getattr(np, 'trapezoid', None) or getattr(np, 'trapz')   # v1.5.1: numpy >= 2.0 removed trapz (TL env: numpy 2.5.4)
    l1 = float(_trap(np.abs(bA - bR), grid)); band = None; l1_boot = None
    if boot_deaths:
        B = np.array([betti0(ds, grid) for ds in boot_deaths]); band = dict(q05=np.quantile(B, .05, axis=0).tolist(), q50=np.quantile(B, .5, axis=0).tolist(), q95=np.quantile(B, .95, axis=0).tolist())
        l1b = [float(_trap(np.abs(bA - b), grid)) for b in B]; l1_boot = dict(q05=float(np.quantile(l1b, .05)), q50=float(np.quantile(l1b, .5)), q95=float(np.quantile(l1b, .95)))
    return dict(grid=grid.tolist(), betti_availability=bA.tolist(), betti_response=bR.tolist(), l1_avail_vs_resp=l1, response_band=band, l1_boot=l1_boot)

# ---------- Bayesian bootstrap over 168-h blocks (v1.6; Rubin 1981) ----------
def weighted_spearman_distance(Y, M, w, min_common=200):
    """d_R under hour weights w (Dirichlet block weights spread to hours): 1 - weighted Pearson correlation of within-pair ranks."""
    n = Y.shape[0]; D = np.ones((n, n))
    for i in range(n):
        D[i, i] = 0
        for j in range(i + 1, n):
            c = M[i] & M[j]
            if c.sum() < min_common: continue
            a = pd.Series(Y[i, c]).rank().values; b = pd.Series(Y[j, c]).rank().values; ww = w[c] / w[c].sum()
            ma, mb = (ww * a).sum(), (ww * b).sum(); cov = (ww * (a - ma) * (b - mb)).sum(); va = (ww * (a - ma) ** 2).sum(); vb = (ww * (b - mb) ** 2).sum()
            D[i, j] = D[j, i] = 1 - cov / np.sqrt(va * vb) if va > 0 and vb > 0 else 1.0
    return D

def bayes_bootstrap_h0(Yv, Mv, sites, h0A, draws=400, block=168, seed=7, ref='tybee', eps_pool=0.30, grid=None):
    """Posterior (Bayesian bootstrap, Dirichlet(1,...,1) weights on 168-h blocks) of three functionals of the response filtration:
    (1) L1 distance of the Betti-0 curves (response vs availability); (2) the reference site merges last (its death is the max death);
    (3) the non-reference sites all merge below eps_pool. Graded by the tab:programme rule (>= 0.95 supported, <= 0.05 contradicted)."""
    rng = np.random.default_rng(seed); T = Mv.shape[1]; nb = int(np.ceil(T / block)); grid = np.linspace(0, 1, 201) if grid is None else grid
    bA = betti0([d for _, d, _, _ in h0A], grid); _trap = getattr(np, 'trapezoid', None) or getattr(np, 'trapz')
    ri = sites.index(ref) if ref in sites else None; L1s, last, pool = [], [], []
    for _ in range(draws):
        wb = rng.dirichlet(np.ones(nb)); w = np.repeat(wb, block)[:T] * nb
        dR = weighted_spearman_distance(Yv, Mv, w); h0 = h0_union_find(dR); deaths = [(d, i, j) for _, d, i, j in h0]
        L1s.append(float(_trap(np.abs(bA - betti0([d for d, _, _ in deaths], grid)), grid)))
        if ri is not None:
            dmax, i, j = max(deaths); last.append(ri in (i, j)); pool.append(max(d for d, i2, j2 in deaths if ri not in (i2, j2)) < eps_pool if len(deaths) > 1 else False)
    def grade(p): return 'SUPPORTED' if p >= 0.95 else ('CONTRADICTED' if p <= 0.05 else 'UNRESOLVED')
    out = dict(draws=draws, block_hours=block, n_blocks=nb, L1_q05=float(np.quantile(L1s, .05)), L1_q50=float(np.quantile(L1s, .5)), L1_q95=float(np.quantile(L1s, .95)), Pr_L1_gt_0p25=float(np.mean(np.array(L1s) > 0.25)))
    out['grade_L1_gt_0p25'] = grade(out['Pr_L1_gt_0p25'])
    if ri is not None:
        out.update(reference=ref, Pr_reference_merges_last=float(np.mean(last)), grade_reference_last=grade(float(np.mean(last))), eps_pool=eps_pool, Pr_nonreference_pool_below_eps=float(np.mean(pool)), grade_pool=grade(float(np.mean(pool))))
    return out

# ---------- IO / orchestration ----------
def sha(p):
    h = hashlib.sha256(); h.update(open(p, 'rb').read()); return h.hexdigest()

def build_tensor(panel, sitecol, timecol, vars_):
    df = pd.read_csv(panel); df[timecol] = pd.to_datetime(df[timecol], utc=True)
    sites = sorted(df[sitecol].unique()); hours = pd.date_range(df[timecol].min().floor('h'), df[timecol].max().floor('h'), freq='h')
    T = np.full((len(sites), len(hours), len(vars_)), np.nan)
    hi = {h: k for k, h in enumerate(hours)}
    for s_i, s in enumerate(sites):
        sub = df[df[sitecol] == s]
        for v_i, v in enumerate(vars_):
            if v not in sub: continue
            g = sub.groupby(sub[timecol].dt.floor('h'))[v].mean()
            for h, val in g.items():
                if h in hi and pd.notna(val): T[s_i, hi[h], v_i] = val
    structural = {v: [s for s_i, s in enumerate(sites) if np.isnan(T[s_i, :, vars_.index(v)]).all()] for v in vars_}
    return sites, hours, T, structural

def build_tensor_wide(panel, timecol, vars_):
    """Wide layout: one row per hour, columns <var>_<site>. Sites = union of suffixes over the requested variables."""
    df = pd.read_csv(panel)
    tcol = timecol if timecol in df else ('hour_utc' if 'hour_utc' in df else None)
    if tcol is None: raise SystemExit(f'no time column: tried {timecol!r} and hour_utc; header = {list(df.columns)[:12]} ...')
    df[tcol] = pd.to_datetime(df[tcol], utc=True)
    cols = {v: {c[len(v) + 1:]: c for c in df.columns if c.startswith(v + '_')} for v in vars_}
    sites = sorted(set().union(*[set(d) for d in cols.values()]))
    if not sites: raise SystemExit(f'no <var>_<site> columns for {vars_}; header = {list(df.columns)}')
    hours = pd.date_range(df[tcol].min().floor('h'), df[tcol].max().floor('h'), freq='h'); hi = {h: k for k, h in enumerate(hours)}
    T = np.full((len(sites), len(hours), len(vars_)), np.nan)
    g = df.groupby(df[tcol].dt.floor('h'))
    for v_i, v in enumerate(vars_):
        for s_i, s in enumerate(sites):
            c = cols[v].get(s)
            if c is None: continue
            m = g[c].mean(); k = np.array([hi[h] for h in m.index]); T[s_i, k, v_i] = m.values
    structural = {v: [s for s in sites if s not in cols[v]] for v in vars_}
    return sites, hours, T, structural

def run_panel(a):
    os.makedirs(a.out, exist_ok=True); vars_ = a.vars.split(',')
    header = list(pd.read_csv(a.panel, nrows=0).columns); print('header:', header)
    if a.sitecol in header: sites, hours, T, structural = build_tensor(a.panel, a.sitecol, a.timecol, vars_)
    else: print(f'--sitecol {a.sitecol!r} absent -> wide layout'); sites, hours, T, structural = build_tensor_wide(a.panel, a.timecol, vars_)
    M = ~np.isnan(T)
    axes = dict(sites=sites, hours_first=str(hours[0]), hours_last=str(hours[-1]), n_hours=len(hours), variables=vars_,
                structural_absence=structural, mask_rule='NaN after hourly mean -> unavailable; zero kept as zero', panel_sha256=sha(a.panel))
    json.dump(axes, open(os.path.join(a.out, 'axes.json'), 'w'), indent=1)
    out = {}
    for v_i, v in enumerate(vars_):
        Mv = M[:, :, v_i]; Yv = np.nan_to_num(T[:, :, v_i])
        dA = jaccard_distance(Mv); dR, C = spearman_distance(Yv, Mv)
        h0A = h0_union_find(dA); h0R = h0_union_find(dR); h1R, h1Rinf = rips_h1(dR)
        bn = bottleneck([(b, d) for b, d, _, _ in h0A], [(b, d) for b, d, _, _ in h0R])
        rng = np.random.default_rng(1); nb = Mv.shape[1] // 168; bns = []; boot_deaths = []
        for _ in range(a.boot):
            blocks = rng.integers(0, nb, nb); idx = np.concatenate([np.arange(b * 168, (b + 1) * 168) for b in blocks])
            dRb, _ = spearman_distance(Yv[:, idx], Mv[:, idx]); h0b = h0_union_find(dRb); boot_deaths.append([d for _, d, _, _ in h0b]); bns.append(bottleneck([(b, d) for b, d, _, _ in h0R], [(b, d) for b, d, _, _ in h0b]))
        out[v] = dict(h0_availability=h0A, h0_response=h0R, h1_response=h1R, h1_response_infinite=h1Rinf, bottleneck_h0_avail_vs_resp=bn,
                      block_bootstrap_bottleneck_q50_q95=[float(np.quantile(bns, .5)), float(np.quantile(bns, .95))] if bns else None,
                      common_hours=C.tolist(), betti=betti_summary(h0A, h0R, boot_deaths))
        pd.DataFrame(dA, index=sites, columns=sites).to_csv(os.path.join(a.out, f'dist_availability_{v}.csv'))
        pd.DataFrame(dR, index=sites, columns=sites).to_csv(os.path.join(a.out, f'dist_response_{v}.csv'))
    json.dump(out, open(os.path.join(a.out, 'persistence.json'), 'w'), indent=1, default=float)
    if a.bb > 0:
        bb = {}
        for v_i, v in enumerate(vars_):
            Mv = M[:, :, v_i]; Yv = np.nan_to_num(T[:, :, v_i]); h0A = out[v]['h0_availability']
            bb[v] = bayes_bootstrap_h0(Yv, Mv, sites, h0A, draws=a.bb, ref=a.ref, eps_pool=a.eps_pool)
            print(f"BB {v}: Pr(L1>0.25)={bb[v]['Pr_L1_gt_0p25']:.3f} {bb[v]['grade_L1_gt_0p25']}; Pr({a.ref} last)={bb[v].get('Pr_reference_merges_last', float('nan')):.3f} {bb[v].get('grade_reference_last','')}; Pr(pool<{a.eps_pool})={bb[v].get('Pr_nonreference_pool_below_eps', float('nan')):.3f} {bb[v].get('grade_pool','')}")
        json.dump(bb, open(os.path.join(a.out, 'bayes_bootstrap.json'), 'w'), indent=1, default=float)
    if a.fbcp:
        Z = T.copy()
        for v_i in range(len(vars_)):
            mu, sd = np.nanmean(T[:, :, v_i]), np.nanstd(T[:, :, v_i]); Z[:, :, v_i] = (T[:, :, v_i] - mu) / (sd if sd else 1)
        s0, s1, frac = densest_window(M, a.max_hours); sub = slice(s0, s1); Zs = np.nan_to_num(Z[:, sub, :]); Os = M[:, sub, :]
        print(f'FBCP window: hours[{s0}:{s1}] = {hours[s0]} .. {hours[s1 - 1]}, observed fraction {frac:.3f}')
        f = fbcp(Zs, Os, R=a.rank, iters=a.iters, init=a.init, vinit=a.vinit)
        status = 'COLLAPSED' if f['hist'][-1]['rse_obs'] > 0.95 or f['hist'][-1]['eff_rank'] == 0 else 'FITTED'
        agg = temporal_factor_verdict(f['A'][1], hours[sub], f['lam'])
        json.dump(dict(status=status, init=a.init, window=[int(s0), int(s1)], window_first=str(hours[s0]), window_last=str(hours[s1 - 1]), observed_fraction=frac,
                       hist=f['hist'], lam=f['lam'].tolist(), tau=f['tau'], nu=f['nu'], hours_used=int(Os.shape[1]), temporal_factor_verdict=agg),
                  open(os.path.join(a.out, 'fbcp.json'), 'w'), indent=1, default=float)
        np.save(os.path.join(a.out, 'fbcp_A_site.npy'), f['A'][0]); np.save(os.path.join(a.out, 'fbcp_A_time.npy'), f['A'][1]); np.save(os.path.join(a.out, 'fbcp_A_var.npy'), f['A'][2])
        np.save(os.path.join(a.out, 'fbcp_Xhat.npy'), f['Xhat']); np.save(os.path.join(a.out, 'fbcp_predvar.npy'), f['pred_var'])
        # v1.3 noise check (assumption i): residual ACF on observed cells, per site x variable series, lags 1 and 24; rule: ACF24 > 0.3 -> re-shape to site x day x hour-of-day x variable
        Rz = np.where(Os, Zs - f['Xhat'], np.nan); noise = {}
        for s_i, s in enumerate(sites):
            for v_i, v in enumerate(vars_):
                r = Rz[s_i, :, v_i]
                def acf(L):
                    a_, b_ = r[:-L], r[L:]; m = ~np.isnan(a_) & ~np.isnan(b_)
                    return float(np.corrcoef(a_[m], b_[m])[0, 1]) if m.sum() > 100 else None
                noise[f'{v}_{s}'] = dict(acf1=acf(1), acf24=acf(24), n=int((~np.isnan(r)).sum()), sd=float(np.nanstd(r)))
        flag = [k for k, d in noise.items() if d['acf24'] is not None and d['acf24'] > 0.3]
        json.dump(dict(residual_acf=noise, acf24_over_0p3=flag, action='re-shape to site x day x hour-of-day x variable if any flagged' if flag else 'none required'),
                  open(os.path.join(a.out, 'fbcp_noise_check.json'), 'w'), indent=1)
        print('noise check: flagged', flag)
        np.save(os.path.join(a.out, 'fbcp_Xhat.npy'), f['Xhat']); np.save(os.path.join(a.out, 'fbcp_predvar.npy'), f['pred_var'])
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != 'common_hours'} for k, v in out.items()}, indent=1, default=float))

def selftest():
    rng = np.random.default_rng(3)
    D = np.array([[0, 1, 4, 5], [1, 0, 3, 6], [4, 3, 0, 2], [5, 6, 2, 0]], float)
    deaths = sorted(d for _, d, _, _ in h0_union_find(D)); assert deaths == [1.0, 2.0, 3.0], deaths
    P = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float); Dq = np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1))
    bars, inf_ = rips_h1(Dq); assert len(bars) == 1 and abs(bars[0][0] - 1) < 1e-9 and abs(bars[0][1] - np.sqrt(2)) < 1e-9, (bars, inf_)
    assert bottleneck([(0, 1)], [(0, 1)]) == 0 and abs(bottleneck([(0, 1)], [(0, 1.1)]) - 0.1) < 1e-12 and abs(bottleneck([(0, 1)], []) - 0.5) < 1e-12
    dims = (10, 10, 8); Rt = 3; A = [rng.standard_normal((I, Rt)) for I in dims]
    X = np.einsum('ir,jr,kr->ijk', *A); noise = rng.standard_normal(dims) * X.std() * 0.1; Y = X + noise
    O = rng.random(dims) > 0.4
    f = fbcp(Y, O, R=8, iters=60)
    rse_miss = np.sqrt(((f['Xhat'] - X) ** 2)[~O].sum() / (X ** 2)[~O].sum())
    assert f['hist'][-1]['eff_rank'] == Rt, f['hist'][-1]
    assert rse_miss < 0.15, rse_miss
    sd = np.sqrt(f['pred_var']); z = 1.645 * sd
    cov = ((Y >= f['Xhat'] - z) & (Y <= f['Xhat'] + z))[~O].mean()
    import tempfile
    d = tempfile.mkdtemp(); fp = os.path.join(d, 'wide.csv'); hrs = pd.date_range('2025-01-01', periods=48, freq='h', tz='UTC')
    W = pd.DataFrame({'hour_utc': hrs, 'pm25_a': np.arange(48.0), 'pm25_b': np.arange(48.0) * 2, 'no2_a': np.ones(48), 'ws_ms': 3.0})
    W.loc[5, 'pm25_b'] = np.nan; W.to_csv(fp, index=False)
    sites_w, hours_w, T_w, struct_w = build_tensor_wide(fp, 'time_utc', ['pm25', 'no2'])
    assert sites_w == ['a', 'b'] and T_w.shape == (2, 48, 2) and np.isnan(T_w[1, 5, 0]) and struct_w == {'pm25': [], 'no2': ['b']}, (sites_w, T_w.shape, struct_w)
    print(json.dumps(dict(status='SELFTEST_PASSED', wide_fixture=dict(sites=sites_w, shape=list(T_w.shape), structural=struct_w), h0_deaths=deaths, h1_square=bars, fbcp_eff_rank=f['hist'][-1]['eff_rank'], fbcp_rse_missing=float(rse_miss), fbcp_cov90_missing=float(cov), iters=len(f['hist']))))

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--panel'); ap.add_argument('--sitecol', default='site')
    ap.add_argument('--timecol', default='time_utc'); ap.add_argument('--vars', default='pm25'); ap.add_argument('--out', default='met/HN_tensor_topology_v1')
    ap.add_argument('--boot', type=int, default=200); ap.add_argument('--fbcp', action='store_true'); ap.add_argument('--rank', type=int, default=8)
    ap.add_argument('--iters', type=int, default=80); ap.add_argument('--max-hours', dest='max_hours', type=int, default=4000); ap.add_argument('--init', default='svd', choices=['svd', 'random']); ap.add_argument('--vinit', type=float, default=1e-3); ap.add_argument('--bb', type=int, default=0); ap.add_argument('--ref', default='tybee'); ap.add_argument('--eps-pool', dest='eps_pool', type=float, default=0.30)
    a = ap.parse_args(); selftest() if a.selftest else run_panel(a)
