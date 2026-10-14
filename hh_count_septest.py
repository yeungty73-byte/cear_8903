r"""CEAR count diagnostics v0.2.1, bundle COUNT_NIGHT_REPLACEMENT_v021.
Exploratory conditional covariance intervals, not a calibrated separability test.
Exact business-day lag endpoints remain within one window; holidays not excluded.
Resample calendar-aligned week blocks of lag products, retaining duplicates.
Requires pandas and numpy. No figures or v1 files overwritten.
"""
import argparse, glob, os
import numpy as np
import pandas as pd
HOURS=[f'{h:02d}:00' for h in range(24)]
HEAVY=[f'F{i}' for i in range(8,14)]
WIN={'summer24':('2024-07-15','2024-10-01'),'ctrl25':('2025-07-15','2025-10-01'),
     'pre26':('2026-04-27','2026-07-14'),'post26':('2026-07-15','2026-10-01')}
PAIRS=[('510107','510649'),('510107','511113'),('510649','510129')]
DEFAULT=r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR\drakewell\0000*.csv"

def load_daily(src):
    frames=[]; qa=[]
    for f in sorted(glob.glob(src)):
        d=pd.read_csv(f,dtype=str)
        need=['Site ID','Direction','Statistic','24hr Total']+HOURS+HEAVY
        missing=[c for c in need if c not in d]
        if missing:
            qa.append(dict(file=f,status='schema_missing',detail=';'.join(missing))); continue
        d=d[d.Statistic.str.fullmatch(r'\d{4}-\d{2}-\d{2}',na=False)].copy()
        d['date']=pd.to_datetime(d.Statistic,errors='coerce')
        for c in HOURS+HEAVY+['24hr Total']:
            d[c]=pd.to_numeric(d[c].str.replace(',','',regex=False),errors='coerce')
        d['station']=d['Site ID'].str.extract(r'(\d+)$',expand=False).str.zfill(6).str[-6:]
        d['direction']=d.Direction.str.strip().str.strip('[]')
        h=d[HOURS]; cl=d[HEAVY]; good=d['24hr Total'].gt(0)
        d['hour_ok']=good & h.notna().all(axis=1) & h.ge(0).all(axis=1) & h.sum(axis=1).gt(0)
        d['class_ok']=good & cl.notna().all(axis=1) & cl.ge(0).all(axis=1)
        d['heavy']=cl.sum(axis=1,min_count=6).where(d.class_ok)
        d['hour_sum_minus_total']=h.sum(axis=1,min_count=24)-d['24hr Total']
        qa.append(dict(file=f,status='parsed',detail=f'rows={len(d)};bad_hours={int((~d.hour_ok).sum())};bad_class={int((~d.class_ok).sum())}'))
        frames.append(d[d.date.dt.dayofweek.lt(5)])
    if not frames: raise ValueError(f'No readable daily files match {src!r}')
    D=pd.concat(frames,ignore_index=True)
    if D.duplicated(['station','direction','date']).any(): raise ValueError('Duplicate station/direction/date: duplicate exports must be removed')
    D['window']=''
    for w,(a,b) in WIN.items(): D.loc[D.date.between(a,b),'window']=w
    return D[D.window.ne('')].copy(),pd.DataFrame(qa)

def block_labels(dates,weeks):
    return ((pd.DatetimeIndex(dates)-pd.Timestamp('1970-01-05')).days//(7*weeks)).to_numpy()

def block_means(values,labels,B=600,seed=11,picks=None):
    v=np.asarray(values,float)
    if v.ndim==1: v=v[:,None]
    labels=np.asarray(labels); levels=np.unique(labels)
    if not len(levels): raise ValueError('Empty block population')
    sums=np.vstack([v[labels==k].sum(axis=0) for k in levels])
    sizes=np.array([(labels==k).sum() for k in levels])
    if picks is None: picks=np.random.default_rng(seed).integers(len(levels),size=(B,len(levels)))
    return sums[picks].sum(axis=1)/sizes[picks].sum(axis=1)[:,None]

def lag_rows(x,y,h):
    a=x.index.intersection(y.index); b=a+pd.offsets.BDay(h)
    return pd.DataFrame({'x0':x.reindex(a).to_numpy(),'y0':y.reindex(a).to_numpy(),
                         'xh':x.reindex(b).to_numpy(),'yh':y.reindex(b).to_numpy()},index=a).dropna()

def standardized(q,mode):
    v=q.to_numpy(float); n=len(v)
    if mode=='weekday_linear':
        dow=q.index.dayofweek.to_numpy(); time=(q.index-q.index.min()).days.to_numpy(float)
        X=np.column_stack([np.ones(n),time-time.mean()]+[(dow==k).astype(float) for k in range(1,5)])
        if n<=X.shape[1]+3: return q*np.nan
        v=v-X@np.linalg.lstsq(X,v,rcond=None)[0]
    else: v=v-v.mean()
    sd=np.sqrt(np.mean(v*v))
    return pd.Series(v/sd if sd>1e-12 else v*np.nan,index=q.index)

def statistics(m):
    r0,aa,bb,ab,ba=np.atleast_2d(m).T; den=r0*(aa+bb)/2
    k=np.divide((ab+ba)/2,den,out=np.full_like(den,np.nan),where=np.abs(den)>=0.05)
    return dict(rho0=r0,rho_a_lag=aa,rho_b_lag=bb,rho_ab_lag=ab,rho_ba_lag=ba,
                separability_residual_a=ab-r0*aa,separability_residual_b=ab-r0*bb,
                temporal_mismatch=aa-bb,crosscov_asymmetry=ab-ba,kappa_guarded=k)

def compute(D,B=600):
    rows=[]
    for w,g in D.groupby('window'):
        ss={}
        for s,q in g.groupby('station'):
            dirs=set(D[D.station.eq(s)].direction); vals={}
            for date,z in q.groupby('date'):
                vals[date]=z.heavy.sum() if set(z.direction)==dirs and z.class_ok.all() else np.nan
            ss[s]=pd.Series(vals).dropna().sort_index()
        for a,b in PAIRS:
            if a not in ss or b not in ss: continue
            for mode in ['window_mean','weekday_linear']:
                x=standardized(ss[a],mode); y=standardized(ss[b],mode)
                for h in [1,3,7]:
                    z=lag_rows(x,y,h)
                    if len(z)<20: continue
                    x0,y0,xh,yh=z.to_numpy().T
                    products=np.column_stack([(x0*y0+xh*yh)/2,x0*xh,y0*yh,x0*yh,y0*xh])
                    point=statistics(products.mean(axis=0))
                    for weeks in [1,2,4]:
                        labels=block_labels(z.index,weeks); boot=statistics(block_means(products,labels,B))
                        for name,p in point.items():
                            v=boot[name]; v=v[np.isfinite(v)]
                            lo,hi=np.quantile(v,[.025,.975]) if len(v) else (np.nan,np.nan)
                            rows.append(dict(window=w,pair=a+'-'+b,residualization=mode,lag_business_days=h,
                                             block_weeks=weeks,n_pairs=len(z),n_blocks=len(np.unique(labels)),
                                             diagnostic=name,estimate=p[0],lo=lo,hi=hi,valid_draws=len(v),
                                             interpretation='conditional_exploratory_not_causal'))
    return pd.DataFrame(rows)

def selftest():
    b=block_means([1,3,10],[0,0,1],picks=np.array([[0,0],[0,1],[1,1]]))[:,0]
    assert np.allclose(b,[2,14/3,10])
    dates=pd.bdate_range('2026-07-15',periods=8)
    x=pd.Series(np.arange(8.),index=dates).drop(dates[3]); z=lag_rows(x,x,1)
    assert dates[2] not in z.index and dates[-1] not in z.index
    assert np.isclose(statistics([.7,.5,.5,.35,.35])['kappa_guarded'][0],1)
    assert np.isnan(statistics([0,.5,.5,.1,.1])['kappa_guarded'][0])
    print('selftest passed: repeated-block weights; exact lag dates; window endpoints; ratio guard',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('src',nargs='?',default=DEFAULT)
    p.add_argument('--selftest',action='store_true'); p.add_argument('--replicates',type=int,default=600); a=p.parse_args()
    if a.selftest: selftest()
    else:
        print('COUNT v0.2.1: loading '+a.src,flush=True)
        D,Q=load_daily(a.src); print(f'Loaded {len(D)} weekday window rows',flush=True); R=compute(D,a.replicates)
        if R.empty: raise SystemExit('Insufficient valid lag pairs; no covariance results written')
        os.makedirs('met',exist_ok=True); R.to_csv('met/hh_count_covdiagnostics_v2.csv',index=False)
        Q.to_csv('met/hh_count_input_qa_v2.csv',index=False)
        print(R[R.diagnostic.isin(['crosscov_asymmetry','separability_residual_a','kappa_guarded'])].round(4).to_string(index=False))
