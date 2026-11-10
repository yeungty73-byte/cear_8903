import numpy as np,json
from pathlib import Path

def ess_step(f,chol,loglike,rng):
    nu=chol@rng.standard_normal(len(f));cut=loglike(f)+np.log(rng.random())
    theta=rng.uniform(0,2*np.pi);lo=theta-2*np.pi;hi=theta
    while True:
        candidate=f*np.cos(theta)+nu*np.sin(theta)
        if loglike(candidate)>cut:return candidate
        if theta<0:lo=theta
        else:hi=theta
        theta=rng.uniform(lo,hi)

def run_oracle():
    t=np.array([0.,1.,2.,5.,6.,12.,13.,24.,25.,48.,49.,72.])
    K=np.exp(-np.abs(t[:,None]-t[None,:])/12)+np.eye(len(t))*1e-8
    H=np.zeros((8,12));H[:6,:6]=np.eye(6);H[6,6:9]=1/3;H[7,9:]=1/3
    y=np.array([.3,.5,.4,-.1,0.,.2,.1,-.2]);sigma=.4
    V=H@K@H.T+sigma**2*np.eye(len(y));mean=K@H.T@np.linalg.solve(V,y)
    cov=K-K@H.T@np.linalg.solve(V,H@K);chol=np.linalg.cholesky(K)
    ll=lambda f:-.5*np.sum((y-H@f)**2)/sigma**2
    chains=[]
    for c in range(4):
        rng=np.random.default_rng(1040+c);f=chol@rng.standard_normal(12);draw=[]
        for i in range(7000):
            f=ess_step(f,chol,ll,rng)
            if i>=1000:draw.append(f.copy())
        chains.append(draw)
    draws=np.asarray(chains);flat=draws.reshape(-1,12)
    contrast=np.zeros(12);contrast[6:9]=1/3;contrast[9:]=-1/3
    z=flat@contrast;mu=float(contrast@mean);sd=float(np.sqrt(contrast@cov@contrast))
    from scipy.special import ndtr
    # Batch means give an approximate MC error check, not full sampler SBC.
    batches=draws.reshape(4,60,100,12).mean(axis=2).reshape(-1,12)
    mcse=batches.std(axis=0,ddof=1)/np.sqrt(len(batches))
    maxz=float(np.max(np.abs(flat.mean(0)-mean)/mcse))
    assert maxz<5
    assert np.max(np.abs(flat.var(0)-np.diag(cov)))<.04
    rowK=np.exp(-np.abs(np.arange(12)[:,None]-np.arange(12)[None,:])/12)+np.eye(12)*1e-8
    rowmean=rowK@H.T@np.linalg.solve(H@rowK@H.T+sigma**2*np.eye(8),y)
    result={'scope':'Gaussian posterior oracle on declared irregular times and linear observation supports; synthetic, not CEAR refit','iterations_per_chain':7000,'warmup':1000,'chains':4,'max_mean_error_in_batch_mcse':maxz,'exact_contrast_mean':mu,'sample_contrast_mean':float(z.mean()),'exact_contrast_sd':sd,'sample_contrast_sd':float(z.std()),'exact_Pr_contrast_positive':float(ndtr(mu/sd)),'sample_Pr_contrast_positive':float(np.mean(z>0)),'row_clock_contrast_mean':float(contrast@rowmean),'elapsed_times_hours':t.tolist(),'limits':'Conditional on fixed Gaussian covariance and known noise; hyperparameter mixing, MNAR selection and full model adequacy not tested.'}
    return result,draws
if __name__=='__main__':
    result,draws=run_oracle();Path('ess_irregular_oracle.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
