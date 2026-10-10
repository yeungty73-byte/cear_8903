#!/usr/bin/env python
"""hh_delta_regime.py v0.1 (2026-10-10, CEAR v1.0.10)
Shape test of delta_s against the near-road hypothesis, on hh_hourly_v2.csv alone.
Site model of eq:site (hour x calendar-month gamma, 13x3x3 met lookup f_s, common post shift,
smoke dummy, optional Tybee anomaly xi) reproduced here: og none -1.24 / ty -0.79 (tab:model: -1.26 / -0.80).
Then delta_s is allowed to differ by (a) wind-speed class U<2, 2-4, >=4 m/s, (b) Turner/PG group
unstable 1-3, neutral 4, stable 5-7, (c) flow angle relative to the I-516 axis (bearing ROAD deg;
parallel <30, oblique 30-60, crosswind >60 from the axis).  CR1 SEs clustered by local day; Wald test of
homogeneity across strata.  A removed near-road line source would concentrate delta in low-U, stable,
near-parallel hours (RLINE: concentration ~ 1/U_e, sigma_z collapses in stable flow; Snyder et al. 2013).
Also: gamma specification robustness (hour x calendar-month vs hour x year-month).
Writes met/hh_delta_by_regime_v1.csv and met/hh_delta_gamma_robustness_v1.csv.
"""
import sys, re, warnings, numpy as np, pandas as pd, statsmodels.formula.api as smf
warnings.filterwarnings('ignore')
SRC = sys.argv[1] if len(sys.argv)>1 else 'hh_hourly_v2.csv'
ROAD = 175.0  # I-516 axis near the receptors (510129 -> Ford Ave), degrees; port sector is 320-020
TAU = pd.Timestamp('2026-07-15 04:00', tz='UTC')
d = pd.read_csv(SRC, parse_dates=['hour_utc'])
loc = d.hour_utc.dt.tz_convert('America/New_York')
d['hour_local']=loc.dt.hour; d['mo']=loc.dt.month; d['ym']=loc.dt.strftime('%Y-%m')
d['calm']=d.calm.fillna(False).astype(bool); d['smk']=d.smoke.fillna(False).astype(int)
d['post']=(d.hour_utc>=TAU).astype(int)
d['sec12']=np.where(d.calm,12,(d.drct.fillna(0)//30).astype(int))
d['vcls']=pd.cut(d.ws_ms.fillna(0),[-1,3,5,99],labels=[0,1,2]).astype(int)
d['kcls']=pd.cut(d.pg_class.fillna(4),[0,2,4,7],labels=[0,1,2]).astype(int)
d['metcell']=d.sec12.astype(str)+'_'+d.vcls.astype(str)+'_'+d.kcls.astype(str)
d['hm2']=d.hour_local.astype(str)+'_'+d.mo.astype(str); d['hm']=d.hour_local.astype(str)+'_'+d.ym
d['a_ty2']=d.pm25_tybee-d.groupby('hm2').pm25_tybee.transform('mean')
d['a_ty']=d.pm25_tybee-d.groupby('hm').pm25_tybee.transform('mean')
th=np.abs(((d.drct-ROAD)+90)%180-90)
d['flow']=pd.cut(th,[-1,30,60,90],labels=['parallel','oblique','crosswind']).astype(object); d.loc[d.calm,'flow']='calm'
d['ucls']=pd.cut(d.ws_ms.fillna(0),[-1,2,4,99],labels=['U<2','2-4','U>=4']).astype(object)
d['stab3']=pd.cut(d.pg_class,[0,3,4,7],labels=['unstable','neutral','stable']).astype(object)
SITES={'ogeecheeton':'og','woodville':'wv','hudson':'hh'}
def fit(site,hmcol='hm2',xi='ty',strat=None):
    y=f'pm25_{site}'; dd=d.dropna(subset=[y,'drct']).copy(); dd['port']=dd[f'fromport_{site}'].astype(int)
    aty='a_ty2' if hmcol=='hm2' else 'a_ty'; rhs=f'C({hmcol})+C(metcell)+post+smk'
    if xi=='ty': dd=dd.dropna(subset=[aty]); rhs+=f'+{aty}'
    rhs+= '+post:port' if strat is None else f'+post:port:C({strat})+post:C({strat})'
    m=smf.ols(f'{y}~{rhs}',data=dd).fit(cov_type='cluster',cov_kwds={'groups':dd.date_local}); return m,dd
rows=[]
for s,ab in SITES.items():
    for strat in ['ucls','stab3','flow']:
        for xi in ['none','ty']:
            m,dd=fit(s,'hm2',xi,strat); names=[n for n in m.params.index if n.startswith('post:port:C(')]
            idx=[list(m.params.index).index(n) for n in names]; R=np.zeros((len(names)-1,len(m.params)))
            for i in range(len(names)-1): R[i,idx[0]]=1; R[i,idx[i+1]]=-1
            p=float(m.wald_test(R,scalar=True).pvalue)
            for n in names:
                lvl=re.search(r'\[T?\.?([^\]]+)\]',n).group(1); nh=int(((dd.post==1)&(dd.port==1)&(dd[strat]==lvl)).sum())
                if nh==0: continue
                lo,hi=m.conf_int().loc[n]
                rows.append(dict(site=ab,stratum=strat,level=lvl,xi=xi,post_port_hours=nh,delta=round(m.params[n],3),lo=round(lo,3),hi=round(hi,3),se=round(m.bse[n],3),wald_p_homog=round(p,3)))
pd.DataFrame(rows).to_csv('met/hh_delta_by_regime_v1.csv',index=False)
rb=[]
for s,ab in SITES.items():
    for xi in ['none','ty']:
        for hm in ['hm2','hm']:
            m,_=fit(s,hm,xi); lo,hi=m.conf_int().loc['post:port']
            rb.append(dict(site=ab,xi=xi,gamma='hour x calendar-month' if hm=='hm2' else 'hour x year-month',delta=round(m.params['post:port'],2),lo=round(lo,2),hi=round(hi,2),R2=round(m.rsquared,2),n=int(m.nobs)))
pd.DataFrame(rb).to_csv('met/hh_delta_gamma_robustness_v1.csv',index=False)
print(pd.DataFrame(rows).to_string()); print(pd.DataFrame(rb).to_string())
