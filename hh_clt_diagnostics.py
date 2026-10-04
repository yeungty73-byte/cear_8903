"""Day-block bootstrap check of finite-sample normal approximations in CEAR Section 7.
This tests material agreement between bootstrap, CR1/DK3, and normal-approximation intervals; it does not prove a CLT.
Usage: python hh_clt_diagnostics.py [--B 2000] [--seed 8903]
Outputs: hh_clt_site_boot_v1.csv, hh_clt_diagnostics_v1.csv, hh_clt_daily_fwl_v1.csv.
"""
import os,sys,argparse
import numpy as np, pandas as pd
from scipy import stats
import hh_model as HM

def design(H,s,x):
    if x=='none': xi=pd.Series(0.,index=H.index)
    elif x=='tybee': xi=H['a_tybee']
    else: xi=H[[f'a_{o}' for o in HM.SITES if o!=s]].mean(axis=1,skipna=True)
    port=(~H.calm_b)&(HM.angdiff(H.drct,HM.bearing(HM.SITES[s],HM.P))<=HM.HALF)
    ok=H[f'pm25_{s}'].notna()&xi.notna()&H.drct.notna()&H.ws_ms.notna(); d=H[ok].copy()
    X=pd.DataFrame({'post':d.post,'portXpost':(port[ok]&(d.post==1)).astype(float),'smoke':d.smoke_b},index=d.index)
    if x!='none': X.insert(0,'xi',xi[ok])
    X=pd.concat([X,pd.get_dummies(d.hod.astype(str)+'_'+d.mon.astype(str),dtype=float),pd.get_dummies(d.met_cell,prefix='m',drop_first=True,dtype=float)],axis=1)
    return d,d[f'pm25_{s}'].to_numpy(float),X.to_numpy(float),list(X.columns)

def cr1(d,y,X,k):
    b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; A=np.linalg.pinv(X.T@X)
    gs=pd.Series(np.arange(len(d))).groupby(np.asarray(d.date)).apply(np.array); a=np.array([A[k]@(X[ix].T@e[ix]) for ix in gs.values]); G=len(gs)
    return b[k],float(np.sqrt(G/(G-1)*np.sum(a*a))),e

def qqcorr(x):
    x=np.sort(x); z=stats.norm.ppf((np.arange(len(x))+.5)/len(x)); return float(np.corrcoef(x,z)[0,1])

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--B',type=int,default=2000);ap.add_argument('--seed',type=int,default=8903);a=ap.parse_args();rng=np.random.default_rng(a.seed);H=HM.load()
    draws_out=[]; diags=[]; daily=[]; dkf=HM.D+'hh_hac_se_v1.csv'; DK=pd.read_csv(dkf) if os.path.exists(dkf) else pd.DataFrame()
    for s in HM.HH:
      for x in ('none','tybee','loo'):
        d,y,X,names=design(H,s,x); k=names.index('portXpost'); delta,se,e=cr1(d,y,X,k); official=HM.fit_site(H,s,x)
        assert abs(delta-official['delta'])<1e-9 and abs(se-official['se'])<1e-9,(s,x,delta,official)
        day=np.asarray(d.date); u=np.unique(day); idx={q:np.flatnonzero(day==q) for q in u}; draws=np.empty(a.B)
        for b in range(a.B):
          ix=np.concatenate([idx[q] for q in rng.choice(u,len(u),replace=True)]); draws[b]=np.linalg.lstsq(X[ix],y[ix],rcond=None)[0][k]
        for b,z in enumerate(draws): draws_out.append({'site':s,'xi':x,'draw':b+1,'delta_boot':z})
        m,sd=draws.mean(),draws.std(ddof=1);qlo,qhi=np.quantile(draws,[.025,.975]);nlo,nhi=m-1.959964*sd,m+1.959964*sd
        rr=DK[(DK.site==s)&(DK.xi==x)];dk=float(rr.se_DK3.iloc[0]) if len(rr) else np.nan
        diags.append({'site':s,'xi':x,'B':a.B,'delta':delta,'se_CR1':se,'se_DK3':dk,'boot_mean':m,'boot_sd':sd,'boot_skew':stats.skew(draws,bias=False),'boot_excess_kurt':stats.kurtosis(draws,fisher=True,bias=False),'qq_corr':qqcorr((draws-m)/sd),'q025':qlo,'q975':qhi,'normal_q025':nlo,'normal_q975':nhi,'q025_ratio':(m-qlo)/(m-nlo),'q975_ratio':(qhi-m)/(nhi-m),'boot_P_neg':np.mean(draws<0),'CR1_lo':delta-1.959964*se,'CR1_hi':delta+1.959964*se,'DK3_lo':delta-1.959964*dk,'DK3_hi':delta+1.959964*dk})
        Z=np.delete(X,k,axis=1);P=np.linalg.pinv(Z.T@Z)@Z.T;ry=y-Z@(P@y);rp=X[:,k]-Z@(P@X[:,k]);q=pd.DataFrame({'date':pd.to_datetime(day),'xy':ry*rp,'xx':rp*rp}).groupby('date').sum();q=q[q.xx>0];dh=q.xy/q.xx;z=(dh-dh.mean())/dh.std(ddof=1)
        daily.append({'site':s,'xi':x,'days':len(q),'daily_FWL_skew':stats.skew(z,bias=False),'daily_FWL_excess_kurt':stats.kurtosis(z,fisher=True,bias=False),'daily_FWL_qq_corr':qqcorr(z)})
    pd.DataFrame(draws_out).to_csv(HM.D+'hh_clt_site_boot_v1.csv',index=False);pd.DataFrame(diags).to_csv(HM.D+'hh_clt_diagnostics_v1.csv',index=False);pd.DataFrame(daily).to_csv(HM.D+'hh_clt_daily_fwl_v1.csv',index=False)
    print('Day-block bootstrap / normal-approximation diagnostics');print(pd.DataFrame(diags).round(3).to_string(index=False));print('\nDaily FWL input diagnostics (descriptive; DLM is a working likelihood)');print(pd.DataFrame(daily).round(3).to_string(index=False));print('\nwrote hh_clt_site_boot_v1.csv, hh_clt_diagnostics_v1.csv, hh_clt_daily_fwl_v1.csv')
if __name__=='__main__':main()
