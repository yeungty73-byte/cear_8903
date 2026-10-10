"""hh_sigma_theta.py -- CEAR v1.0.12, 2026-10-10. What the 1-minute wind record knows that the hourly record does not.
Input met/ksav_1min_hourly_v1.csv (hh_grab_met_inputs.py v0.3); hours with qc_ok (n_valid >= 30) and U > 0.5 m/s.
Question: the kernel's stability input (Turner class -> Golder L, u*) is a function of hourly variables only (U, hour, month, cloud).
How much of the measured lateral turbulence sigma_theta (Yamartino, 1-min directions) is a function of those hourly variables?
  R^2 of log sigma_theta on log U + hour-of-day + month (OLS); slope on log U alone; within-U-class p10/p50/p90 by day (08-17 LT) / night.
EPA sigma-theta Pasquill assignment (Met. Monitoring Guidance 2000, s6.4.4, simplified night adjustment) reported as shares.
Outputs met/ksav_sigma_theta_v1.csv, fig/fig_sigma_theta.{pdf,png} (VQA-gated).
"""
import os, numpy as np, pandas as pd, statsmodels.api as sm, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
C = dict(navy='#0F121B', crimson='#A8302E', emerald='#3E6B3E', sky='#2E8FB0', gold='#CCA138', parch='#EDE6D6')
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 7.5, 'axes.titlesize': 8, 'pdf.fonttype': 42, 'mathtext.fontset': 'dejavusans'})
def qa_bbox(fig, axes):
    fig.canvas.draw(); W, H = fig.get_size_inches() * fig.dpi; bad = []
    for a_ in axes:
        xlo, xhi = sorted(a_.get_xlim()); ylo, yhi = sorted(a_.get_ylim())
        arts = a_.texts + [a_.title, a_.xaxis.label, a_.yaxis.label] + [t for t in a_.get_xticklabels() if xlo <= t.get_position()[0] <= xhi] + [t for t in a_.get_yticklabels() if ylo <= t.get_position()[1] <= yhi]
        for t in arts:
            if not t.get_text() or not t.get_visible(): continue
            bb = t.get_window_extent()
            if bb.x0 < -1 or bb.x1 > W + 1 or bb.y0 < -1 or bb.y1 > H + 1: bad.append((t.get_text()[:30], int(bb.x0), int(bb.x1), int(W)))
    if bad: raise SystemExit(f'VQA fail -- text outside canvas: {bad}')
    print('VQA ok')
def st_class(s, day, U):
    c = 'A' if s >= 22.5 else 'B' if s >= 17.5 else 'C' if s >= 12.5 else 'D' if s >= 7.5 else 'E' if s >= 3.8 else 'F'
    if not day: c = {'A': 'F', 'B': 'E', 'C': 'D', 'D': 'D', 'E': 'E', 'F': 'F'}[c] if U < 2.9 else {'A': 'D', 'B': 'D', 'C': 'D', 'D': 'D', 'E': 'E', 'F': 'F'}[c]
    return c
def main(src='met/ksav_1min_hourly_v1.csv'):
    h = pd.read_csv(src, parse_dates=['hour']); h = h[(h.n_valid >= 30) & (h.ws_scalar < 60)].copy()
    h['lt'] = h['hour'].dt.tz_convert('America/New_York'); h['hod'] = h['lt'].dt.hour; h['month'] = h['lt'].dt.month
    h['day'] = h.hod.between(8, 17); h['U'] = h.ws_vector * 0.5144; h = h[h.U > 0.5].copy()
    h['pg_st'] = [st_class(s, d, u) for s, d, u in zip(h.sigma_theta, h.day, h.U)]
    X = pd.get_dummies(h[['hod', 'month']].astype('category'), drop_first=True).astype(float); X['logU'] = np.log(h.U); X = sm.add_constant(X)
    y = np.log(h.sigma_theta.clip(lower=0.5)); m = sm.OLS(y, X).fit(); m2 = sm.OLS(y, sm.add_constant(np.log(h.U))).fit()
    h['Ucls'] = pd.cut(h.U, [0.5, 1.5, 3, 5, 100], labels=['0.5-1.5', '1.5-3', '3-5', '>5'])
    sp = h.groupby(['Ucls', 'day'], observed=True).sigma_theta.quantile([.1, .5, .9]).unstack().reset_index(); sp.columns = ['U_class', 'day', 'p10', 'p50', 'p90']; sp['p90_p10'] = sp.p90 / sp.p10
    summ = pd.DataFrame([dict(U_class='ALL', day='', n_hours=len(h), R2_logU_hod_month=round(m.rsquared, 3), R2_logU=round(m2.rsquared, 3), slope_logU=round(m2.params.iloc[1], 3),
                              **{f'share_{k}': round(v, 3) for k, v in h.pg_st.value_counts(normalize=True).sort_index().items()})])
    os.makedirs('met', exist_ok=True); pd.concat([sp.round(2), summ], ignore_index=True).to_csv('met/ksav_sigma_theta_v1.csv', index=False)
    fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.6), gridspec_kw=dict(width_ratios=[1.35, 1])); d = h[h.day]; n_ = h[~h.day]
    ax[0].scatter(n_.U, n_.sigma_theta, s=2, alpha=.25, color=C['navy'], lw=0, label='night (18-07 LT)'); ax[0].scatter(d.U, d.sigma_theta, s=2, alpha=.25, color=C['gold'], lw=0, label='day (08-17 LT)')
    for thr, lab in [(22.5, 'A|B'), (17.5, 'B|C'), (12.5, 'C|D'), (7.5, 'D|E'), (3.8, 'E|F')]: ax[0].axhline(thr, color=C['parch'], lw=.8); ax[0].text(0.52, thr, lab, fontsize=5.5, va='bottom', color=C['navy'])
    ax[0].set_xscale('log'); ax[0].set_yscale('log'); ax[0].set_xlim(0.5, 15); ax[0].set_ylim(1, 110)
    ax[0].set_xlabel(r'$U$ (m s$^{-1}$, hourly vector mean, log)'); ax[0].set_ylabel(r'$\sigma_\theta$ (deg, Yamartino, log)')
    ax[0].set_title(r'$\log\sigma_\theta\sim\log U$+hod+month: $R^2$=%.2f; $\sigma_\theta\propto U^{%.2f}$' % (m.rsquared, m2.params.iloc[1])); ax[0].legend(fontsize=6, loc='upper right', frameon=False, markerscale=4)
    med = h.groupby(['Ucls', 'day'], observed=True).sigma_theta.quantile([.1, .5, .9]).unstack(); cls = ['0.5-1.5', '1.5-3', '3-5', '>5']; x = np.arange(4)
    for dy, col, lab in [(True, C['gold'], 'day'), (False, C['navy'], 'night')]:
        mm = med.xs(dy, level='day').reindex(cls); ax[1].errorbar(x + (-0.12 if dy else 0.12), mm[.5], yerr=[mm[.5] - mm[.1], mm[.9] - mm[.5]], fmt='o', ms=4, color=col, capsize=2, lw=1.2, label=f'{lab}: median, p10-p90')
    ax[1].set_xticks(x); ax[1].set_xticklabels(cls); ax[1].set_xlabel(r'$U$ class (m s$^{-1}$)'); ax[1].set_yscale('log'); ax[1].set_ylim(2, 100); ax[1].set_ylabel(r'$\sigma_\theta$ (deg)')
    r = sp.p90_p10; ax[1].set_title(r'within-class p90/p10 = %.1f-%.1f' % (r.min(), r.max())); ax[1].legend(fontsize=6, frameon=False, loc='upper right')
    for a_ in ax: a_.tick_params(labelsize=7); a_.grid(axis='y', color=C['parch'], lw=.6)
    fig.tight_layout(); qa_bbox(fig, ax); os.makedirs('fig', exist_ok=True); fig.savefig('fig/fig_sigma_theta.pdf'); fig.savefig('fig/fig_sigma_theta.png', dpi=170)
    print(pd.read_csv('met/ksav_sigma_theta_v1.csv').to_string(index=False))
if __name__ == '__main__': main()
