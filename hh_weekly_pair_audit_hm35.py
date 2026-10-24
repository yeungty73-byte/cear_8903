"""CEAR HM35: matched-hour, joint-block amplitude audit; no manuscript mutation.
HM35.1: paired series use identical timestamps and Dirichlet block weights.
HM35.2: interval = equal-tail posterior interval, not a detectable-effect bound.
HM35.3: compare 1, 2, 4 calendar-week blocks; exchangeability remains an assumption.
HM35.4: projection contribution is not generally the change in fitted slope.
Existing products stay unchanged. NaN, infinite values and duplicate timestamps fail or exclude explicitly.
"""
from pathlib import Path
import argparse, json
import numpy as np
import pandas as pd

def summary(d):
    d=np.asarray(d,float)
    if not np.isfinite(d).all(): raise ValueError('nonfinite posterior draws')
    q=np.quantile(d,[.025,.5,.975]); p=float(np.mean(d>0))
    grade='DEGENERATE' if np.ptp(d)<1e-12 else 'SUPPORTED_POS' if p>=.975 else 'SUPPORTED_NEG' if p<=.025 else 'UNRESOLVED'
    return dict(median=q[1],lo=q[0],hi=q[2],pr_pos=p,grade=grade)

def paired(x,y,wend,block,B=2000,seed=35,min_hours=1):
    x,y=np.asarray(x,float),np.asarray(y,float)
    d=pd.DataFrame(dict(x=x,y=y,wend=np.asarray(wend,bool),block=np.asarray(block)))
    d=d[np.isfinite(d.x)&np.isfinite(d.y)]
    g=d.groupby(['block','wend']).agg(sx=('x','sum'),sy=('y','sum'),n=('x','size')).unstack('wend')
    if not all((a,b) in g for a in ['sx','sy','n'] for b in [False,True]): raise ValueError('both day classes required')
    g=g[(g['n'][False]>=min_hours)&(g['n'][True]>=min_hours)]
    W=len(g)
    if W<4: raise ValueError(f'only {W} eligible blocks')
    rng=np.random.default_rng(seed); weights=rng.dirichlet(np.ones(W),B)
    def amplitude(col,w):
        return (w@g[col][False].to_numpy())/(w@g['n'][False].to_numpy())-(w@g[col][True].to_numpy())/(w@g['n'][True].to_numpy())
    ax,ay=amplitude('sx',weights),amplitude('sy',weights)
    independent=amplitude('sx',rng.dirichlet(np.ones(W),B))-amplitude('sy',rng.dirichlet(np.ones(W),B))
    result=dict(n_blocks=W,n_hours=int(g['n'].sum().sum()),joint_draw_cov=float(np.cov(ax,ay,ddof=1)[0,1]),**summary(ax-ay))
    result.update({'independent_'+k:v for k,v in summary(independent).items()})
    result['paired_sd']=float(np.std(ax-ay,ddof=1)); result['independent_sd']=float(np.std(independent,ddof=1))
    return result,ax-ay

def projection_identity(x,y,cell,weights=None):
    x,y=np.asarray(x,float),np.asarray(y,float)
    w=np.ones(len(x)) if weights is None else np.asarray(weights,float)
    if len(x)!=len(y) or len(x)!=len(w) or not np.isfinite(np.r_[x,y,w]).all() or (w<=0).any(): raise ValueError('invalid projection input')
    code,_=pd.factorize(cell); K=int(code.max()+1)
    if (code<0).any(): raise ValueError('missing cells')
    den=np.bincount(code,weights=w,minlength=K)
    cx=(np.bincount(code,weights=w*x,minlength=K)/den)[code]
    cy=(np.bincount(code,weights=w*y,minlength=K)/den)[code]
    def cov(a,b): return np.average((a-np.average(a,weights=w))*(b-np.average(b,weights=w)),weights=w)
    vx=cov(x,x); vr=cov(x-cx,x-cx)
    if min(vx,vr)<=1e-12: raise ValueError('no full or within-cell variation')
    beta=cov(x,y)/vx; within=cov(x-cx,y-cy)/vr
    contribution=cov(cx,cy)/vx; fraction=cov(cx,cx)/vx
    drop=beta-within; exact=contribution-fraction*within
    return dict(beta=beta,beta_within=within,cell_contribution=contribution,cell_variance_fraction=fraction,slope_drop=drop,exact_drop=exact,identity_error=drop-exact)

def selftest():
    rng=np.random.default_rng(35); W=60; n=W*168
    week=np.repeat(np.arange(W),168); day=np.tile(np.repeat(np.arange(7),24),W); wend=day>=5
    effect=rng.normal(0,2,W); shared=np.where(wend,-.5,.5)*effect[week]+rng.normal(0,.2,n)
    r,d=paired(shared,shared,wend,week,4000)
    assert np.max(np.abs(d))<1e-12 and r['independent_sd']>.1
    shifted=shared+np.where(wend,-.2,.3)
    r2,d2=paired(shifted,shared,wend,week,2000)
    assert np.max(np.abs(d2-.5))<1e-12
    masked=shared.copy(); masked[week==7]=np.nan
    r3,_=paired(masked,shared,wend,week,1000)
    assert r3['n_blocks']==59 and r3['n_hours']==59*168
    cell=np.tile(np.repeat(np.arange(4),4),30)
    c=cell.astype(float)-1.5; residual=np.tile([-1.,1.,-1.,1.],120)
    x=c+residual; y=.8*c+.6*residual
    z=projection_identity(x,y,cell)
    assert abs(z['identity_error'])<1e-12 and abs(z['slope_drop']-z['cell_contribution'])>.2
    maxerr=0.
    for _ in range(50):
        z1=projection_identity(x,y,cell,np.exp(rng.normal(size=len(x))))
        maxerr=max(maxerr,abs(z1['identity_error']))
    assert maxerr<1e-12
    report=dict(identical_pair=r,known_half_unit_contrast=summary(d2),missing_week=r3,nonzero_within_slope=z,max_weighted_identity_error=maxerr)
    print(json.dumps(report,indent=2)); return report

def run(a):
    h=pd.read_csv(a.hourly); idx=pd.to_datetime(h['hour_utc'],utc=True,errors='raise')
    if idx.duplicated().any(): raise ValueError('duplicate hour_utc')
    h.index=pd.DatetimeIndex(idx); h=h.sort_index()
    if 'smoke' in h:
        s=h.smoke.astype(str).str.lower(); valid={'true','false','1','0','1.0','0.0'}
        if not set(s).issubset(valid): raise ValueError('unknown smoke encoding')
        h=h.loc[s.isin(['false','0','0.0'])]
    from hh_weekly_amplitude import ab_mask
    sites={'og':'ogeecheeton','wv':'woodville','hh':'hudson','ty':'tybee'}
    vals={}; mask=[]
    loc=h.index.tz_convert('America/New_York')
    for key,site in sites.items():
        col='excess_'+site
        if col in h: v=h[col].astype(float).copy()
        elif key=='ty' and 'pm25_tybee' in h:
            v=h.pm25_tybee.astype(float).copy(); v-=v.groupby([loc.month,loc.hour]).transform('mean')
        else: continue
        ac,bc='pm25a_'+site,'pm25b_'+site
        if ac not in h or bc not in h: raise ValueError(f'missing A-B channels for {site}; no silent unfiltered reference')
        ok=ab_mask(h[ac].to_numpy(),h[bc].to_numpy()); present=np.isfinite(v.to_numpy())
        mask.append(dict(series=key,available_hours=int(present.sum()),accepted_hours=int((present&ok).sum())))
        vals[key]=v.where(ok).to_numpy()
    if 'ty' not in vals: raise ValueError('Tybee reference unavailable')
    epoch=pd.Timestamp('1970-01-05'); dates=loc.tz_localize(None).normalize(); weeks=np.asarray((dates-epoch).days//7)
    rows=[]; wend=np.asarray(loc.dayofweek>=5)
    for k in ['og','wv','hh']:
        if k not in vals: continue
        for bw in [1,2,4]:
            try:
                r,d=paired(vals[k],vals['ty'],wend,weeks//bw,a.B,a.seed,a.min_hours)
                rows.append(dict(contrast=k+' - ty',block_weeks=bw,status='COMPUTED_CONDITIONAL',**r))
            except ValueError as e: rows.append(dict(contrast=k+' - ty',block_weeks=bw,status=str(e)))
    out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    pd.DataFrame(rows).to_csv(out/'weekly_paired_HM35.csv',index=False)
    pd.DataFrame(mask).to_csv(out/'weekly_channel_coverage_HM35.csv',index=False)
    print(pd.DataFrame(rows).to_string(index=False))
    print('Conditional common-hour contrasts; different coverage from legacy E3. Block sensitivity is not proof of exchangeability. No causal attribution. No manuscript changes.')

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--selftest',action='store_true'); p.add_argument('--hourly',default='hh_hourly_v2.csv'); p.add_argument('--out',default='met'); p.add_argument('--B',type=int,default=2000); p.add_argument('--seed',type=int,default=35); p.add_argument('--min-hours',type=int,default=1); a=p.parse_args()
    if a.B<100 or a.min_hours<1: p.error('B >= 100 and min-hours >= 1 required')
    selftest() if a.selftest else run(a)
