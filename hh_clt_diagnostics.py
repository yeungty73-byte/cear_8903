r"""hh_clt_diagnostics.py v2 -- finite-sample estimator-distribution check for CEAR Section 7.

Why v2
------
v1 re-fit the full 350--400-column OLS model B times for all 9 specifications: 18,000 SVD decompositions;
no progress printed until the end. That can take hours. v2 uses the exact Frisch--Waugh--Lovell identity of
hh_model.py. It projects y and Port x Post on the fixed nuisance design once, aggregates the two FWL sufficient
statistics by calendar day, and resamples days with replacement. It is a conditional-on-design day-block bootstrap:
all within-day dependence is retained; nuisance coefficients are held fixed. This is the relevant comparison to
CR1/DK inference, which is also conditional on X.

Question answered
-----------------
It does NOT prove a CLT. It checks whether the finite-sample block-bootstrap distribution of delta_hat is close
enough to its normal approximation that the reported tail probability and interval change materially.

Usage: python hh_clt_diagnostics.py [--B 10000] [--seed 8903]
Outputs: hh_clt_site_boot_v2.csv, hh_clt_diagnostics_v2.csv, hh_clt_daily_fwl_v2.csv.
"""
import os, argparse
import numpy as np, pandas as pd
from scipy import stats
import hh_model as HM

SITES, HH = HM.SITES, HM.HH

def design(H,s,x):
    if x=='none': xi=pd.Series(0.,index=H.index)
    elif x=='tybee': xi=H['a_tybee']
    else: xi=H[[f'a_{o}' for o in SITES if o!=s]].mean(axis=1,skipna=True)
    port=(~H.calm_b)&(HM.angdiff(H.drct,HM.bearing(SITES[s],HM.P))<=HM.HALF)
    ok=H[f'pm25_{s}'].notna()&xi.notna()&H.drct.notna()&H.ws_ms.notna(); d=H.loc[ok].copy()
    X=pd.DataFrame({'post':d.post,'portXpost':(port[ok]&(d.post==1)).astype(float),'smoke':d.smoke_b},index=d.index)
    if x!='none': X.insert(0,'xi',xi[ok])
    X=pd.concat([X,pd.get_dummies(d.hod.astype(str)+'_'+d.mon.astype(str),dtype=float),pd.get_dummies(d.met_cell,prefix='m',drop_first=True,dtype=float)],axis=1)
    return d,d[f'pm25_{s}'].to_numpy(float),X.to_numpy(float),list(X.columns)

def fwl_day(d,y,X,k):
    Z=np.delete(X,k,axis=1); P=np.linalg.pinv(Z.T@Z)@Z.T
    ry=y-Z@(P@y); rp=X[:,k]-Z@(P@X[:,k])
    q=pd.DataFrame({'date':pd.to_datetime(np.asarray(d.date)),'xy':ry*rp,'xx':rp*rp}).groupby('date').sum()
    q=q[q.xx>0].reset_index(); q['dhat']=q.xy/q.xx
    return q,float(q.xy.sum()/q.xx.sum())

def qqcorr(x):
    x=np.sort(np.asarray(x)); z=stats.norm.ppf((np.arange(len(x))+.5)/len(x)); return float(np.corrcoef(x,z)[0,1])

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--B',type=int,default=10000);ap.add_argument('--seed',type=int,default=8903);a=ap.parse_args();rng=np.random.default_rng(a.seed);H=HM.load()
    dkpath=HM.D+'hh_hac_se_v1.csv'; DK=pd.read_csv(dkpath) if os.path.exists(dkpath) else pd.DataFrame()
    draws_all=[]; diag=[]; daily=[]
    for s in HH:
      for x in ('none','tybee','loo'):
        d,y,X,names=design(H,s,x); k=names.index('portXpost'); q,delta=fwl_day(d,y,X,k); official=HM.fit_site(H,s,x)
        assert abs(delta-official['delta'])<1e-9,(s,x,delta,official['delta'])
        # B x D multinomial day counts; numerator / denominator gives the conditional FWL day-block bootstrap.
        counts=rng.multinomial(len(q),np.full(len(q),1/len(q)),size=a.B)
        draws=(counts@q.xy.to_numpy())/(counts@q.xx.to_numpy())
        m,sd=draws.mean(),draws.std(ddof=1); qlo,qhi=np.quantile(draws,[.025,.975]); nlo,nhi=m-1.959964*sd,m+1.959964*sd
        rr=DK[(DK.site==s)&(DK.xi==x)]; dk=float(rr.se_DK3.iloc[0]) if len(rr) else np.nan
        diag.append(dict(site=s,xi=x,B=a.B,days=len(q),delta=delta,se_CR1=official['se'],se_DK3=dk,boot_mean=m,boot_sd=sd,boot_skew=stats.skew(draws,bias=False),boot_excess_kurt=stats.kurtosis(draws,fisher=True,bias=False),qq_corr=qqcorr((draws-m)/sd),q025=qlo,q975=qhi,normal_q025=nlo,normal_q975=nhi,q025_ratio=(m-qlo)/(m-nlo),q975_ratio=(qhi-m)/(nhi-m),boot_P_neg=np.mean(draws<0),CR1_lo=delta-1.959964*official['se'],CR1_hi=delta+1.959964*official['se'],DK3_lo=delta-1.959964*dk,DK3_hi=delta+1.959964*dk))
        z=(q.dhat-q.dhat.mean())/q.dhat.std(ddof=1)
        daily.append(dict(site=s,xi=x,days=len(q),daily_FWL_skew=stats.skew(z,bias=False),daily_FWL_excess_kurt=stats.kurtosis(z,fisher=True,bias=False),daily_FWL_qq_corr=qqcorr(z)))
        draws_all.extend({'site':s,'xi':x,'draw':i+1,'delta_boot':v} for i,v in enumerate(draws))
        print(f'  {s:12s} {x:5s} | days={len(q):3d} B={a.B} | boot mean={m:.3f} sd={sd:.3f} skew={stats.skew(draws,bias=False):.3f}')
    pd.DataFrame(draws_all).to_csv(HM.D+'hh_clt_site_boot_v2.csv',index=False)
    pd.DataFrame(diag).to_csv(HM.D+'hh_clt_diagnostics_v2.csv',index=False)
    pd.DataFrame(daily).to_csv(HM.D+'hh_clt_daily_fwl_v2.csv',index=False)
    print('\nDay-block bootstrap / normal-approximation diagnostics');print(pd.DataFrame(diag).round(3).to_string(index=False));print('\nDaily FWL input diagnostics (descriptive; DLM remains a working likelihood)');print(pd.DataFrame(daily).round(3).to_string(index=False));print('\nwrote hh_clt_site_boot_v2.csv, hh_clt_diagnostics_v2.csv, hh_clt_daily_fwl_v2.csv')
if __name__=='__main__':main()
