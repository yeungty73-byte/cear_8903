import numpy as np,pandas as pd
from scipy import signal,stats

def prepare(X,k,days):
 X=np.asarray(X,float);days=np.asarray(days,int)
 if X.ndim!=2 or len(days)!=len(X) or not np.isfinite(X).all() or np.any(np.diff(days)<0):raise ValueError('Invalid sorted design')
 U,s,Vt=np.linalg.svd(X,full_matrices=False);r=int((s>s.max()*max(X.shape)*np.finfo(float).eps).sum());Q=U[:,:r];a=Q@(Vt[:r,k]/s[:r]);target=np.eye(X.shape[1])[k]
 if not np.allclose(a@X,target,atol=1e-8,rtol=1e-8):raise ValueError('Target coefficient is not estimable')
 days=days-days.min();D=int(days.max()+1);v=np.bincount(days,weights=a,minlength=D);groups={}
 for L in [1,3,7,14]:
  ids=days//L;starts=np.r_[0,np.flatnonzero(np.diff(ids))+1];groups[L]=starts
 return dict(X=X,k=k,days=days,Q=Q,a=a,D=D,v=v,groups=groups,rank=r)

def score_se(P,resid,L):
 starts=P['groups'][L];G=len(starts)
 if G<2:raise ValueError('Too few clusters')
 z=np.add.reduceat(P['a'][:,None]*resid,starts,axis=0)
 return np.sqrt(G/(G-1)*np.sum(z*z,axis=0))

def innovations(rng,law,shape):
 if law=='normal':return rng.normal(size=shape)
 if law=='t3':return rng.standard_t(3,size=shape)/np.sqrt(3)
 if law=='skew_lognormal':return (rng.lognormal(size=shape)-np.exp(.5))/np.sqrt((np.e-1)*np.e)
 raise ValueError(law)

def experiment(P,R=2000,chunk=100,seed=74,scope='SYNTHETIC_DESIGN',progress=False):
 if R<100:raise ValueError('At least100 independent repetitions')
 rows=[];eta=.8;n=len(P['days']);lags=np.abs(np.arange(P['D'])[:,None]-np.arange(P['D'])[None,:])
 for law_index,law in enumerate(['normal','t3','skew_lognormal']):
  for rho_index,rho in enumerate([0.,.7,.9]):
   if progress:print('Simulation:',law,'daily AR=',rho,flush=True)
   rng=np.random.default_rng(np.random.SeedSequence([seed,law_index,rho_index]));cov=rho**lags
   oracle_sd=np.sqrt(eta*(P['v']@cov@P['v'])+(1-eta)*(P['a']@P['a']))
   counts={str(L):0 for L in P['groups']};counts['oracle']=0;widths={k:0. for k in counts};samples=[]
   for start in range(0,R,chunk):
    B=min(chunk,R-start);z=innovations(rng,law,(P['D']+500,B));g=signal.lfilter([np.sqrt(1-rho*rho)],[1,-rho],z,axis=0)[500:]
    eps=np.sqrt(eta)*g[P['days']]+np.sqrt(1-eta)*innovations(rng,law,(n,B))
    est=P['a']@eps;res=eps-P['Q']@(P['Q'].T@eps);samples.extend(est)
    for L in P['groups']:
     se=score_se(P,res,L);counts[str(L)]+=int((np.abs(est)<=1.96*se).sum());widths[str(L)]+=float((2*1.96*se).sum())
    counts['oracle']+=int((np.abs(est)<=1.96*oracle_sd).sum());widths['oracle']+=2*1.96*oracle_sd*B
   for key,hits in counts.items():
    lo,hi=stats.beta.ppf([.025,.975],hits+1,R-hits+1)
    rows.append(dict(scope=scope,innovation_law=law,rho=rho,method='known_covariance_normal_band' if key=='oracle' else 'CR1_'+key+'day',clusters=None if key=='oracle' else len(P['groups'][int(key)]),repetitions=R,covered=hits,coverage=hits/R,coverage_posterior_lo95=lo,coverage_posterior_hi95=hi,Pr_coverage_below_095=float(stats.beta.cdf(.95,hits+1,R-hits+1)),average_width=widths[key]/R,empirical_estimator_sd=float(np.std(samples,ddof=1)),oracle_sd=oracle_sd,calendar_days=P['D'],observations=n,rank=P['rank']))
 return pd.DataFrame(rows)

def synthetic_design():
 D=140;days=np.repeat(np.arange(D),4);hour=np.tile(np.arange(4),D);post=(days>=D//2).astype(float);port=(((days*11+hour*7)%360)<70).astype(float)
 X=np.column_stack([np.ones(len(days)),post,port,post*port,days/D,np.sin(2*np.pi*days/35),*(hour==h for h in [1,2,3])])
 return X,3,days
