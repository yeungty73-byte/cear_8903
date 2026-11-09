"""Exact normal-gamma reference under a fixed hourly Gaussian AR coefficient.
Numerical comparator only: no source attribution or automatic inferential grade.
"""
import numpy as np
import pandas as pd
from scipy.stats import t as student_t

def whiten(y,X,times,phi):
    y=np.asarray(y,float);X=np.asarray(X,float);times=pd.DatetimeIndex(times)
    if times.tz is None or times.has_duplicates or times.hasnans or not times.is_monotonic_increasing:raise ValueError('Unique increasing timezone-aware times required')
    if len(y)!=len(times) or X.shape[0]!=len(y) or not np.isfinite(y).all() or not np.isfinite(X).all():raise ValueError('Invalid design')
    if not 0<=phi<1:raise ValueError('Reference phi must be in [0,1)')
    dt=np.diff(times.as_unit('ns').asi8)/3.6e12
    if (dt<=0).any() or not np.allclose(dt,np.round(dt)):raise ValueError('Integer hourly grid required')
    a=np.power(phi,dt);c=(1-a*a)/(1-phi*phi)
    yw=y.copy();Xw=X.copy();yw[0]*=np.sqrt(1-phi*phi);Xw[0]*=np.sqrt(1-phi*phi)
    yw[1:]=(y[1:]-a*y[:-1])/np.sqrt(c);Xw[1:]=(X[1:]-a[:,None]*X[:-1])/np.sqrt(c)[:,None]
    return yw,Xw

def posterior(y,X,times,phi,prior_precision=1e-4,a0=2.,b0=1.):
    if min(prior_precision,a0,b0)<=0:raise ValueError('Proper positive priors required')
    yw,Xw=whiten(y,X,times,phi)
    precision=Xw.T@Xw+prior_precision*np.eye(Xw.shape[1]);V=np.linalg.inv(precision);mean=np.linalg.solve(precision,Xw.T@yw)
    residual=yw-Xw@mean;an=a0+len(yw)/2;bn=b0+.5*(residual@residual+prior_precision*(mean@mean))
    scale=np.sqrt(bn/an*np.diag(V));q=student_t.ppf([.05,.95],2*an)
    return {'mean':mean,'lower':mean+q[0]*scale,'upper':mean+q[1]*scale,'Pr_positive':student_t.cdf(mean/scale,2*an),'posterior_scale':scale,'df':2*an}
