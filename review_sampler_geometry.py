"""Inspect existing sampler draws;no refit,no likelihood evaluation,no manuscript edit."""
from pathlib import Path
import argparse,hashlib,json
import numpy as np,pandas as pd
from scipy.special import expit
ROOT=Path(__file__).resolve().parent
PARAMS=['sigma','tau_cool','c','A','alpha','b','tau_warm']

def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def transform(z):
 z=np.asarray(z);s=np.exp(z[:,0]);return np.column_stack([s,np.exp(z[:,1]),np.exp(z[:,2])/s**2,np.exp(z[:,3]),expit(z[:,4]),expit(z[:,5]),np.exp(z[:,6])])
def functionals(t):
 s,tc,c,A,alpha,b,tw=t.T
 v={'spatial_efold_km':1/c,'log_temporal_halfcorr_days':-np.log(A)/(2*alpha),'sigma_squared_c':s*s*c}
 for lag in [1,3,7,14]:v[f'latent_temporal_corr_day{lag}']=1/(1+A*lag**(2*alpha))
 for h in [2,4]:
  v[f'latent_spatial_corr_km{h}']=np.exp(-c*h)
  v[f'latent_joint_corr_km{h}_day1']=np.exp(-c*h/(1+A)**(b/2))/(1+A)
 v['cool_observed_variance']=s*s+2*tc*tc+1e-9;v['warm_observed_variance']=s*s+2*tw*tw+1e-9
 return v

def analyse(root,out):
 import arviz as az
 root=Path(root);out=Path(out);out.mkdir(parents=True,exist_ok=True);bounds=[];summaries=[];diagnostics=[];provenance=[];blockcorr=[]
 for sampler in ['mh','elliptical']:
  folder=root/'met/sampler_pilot'/sampler
  receipt=json.loads((folder/'execution.json').read_text(encoding='utf-8'));prior=receipt['prior']
  if receipt['nu']!=4 or receipt['sampler']!=sampler or receipt['training_rows']!=833:raise ValueError('Unexpected pilot identity')
  job=json.loads((folder/'job_complete.json').read_text(encoding='utf-8'));chains=[];omegas=[]
  for k in range(1,5):
   p=folder/f'chain_{k}.npz'
   if p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Draws not staged')
   actual=digest(p)
   if actual!=job['artifacts'].get(p.name):raise ValueError('Saved chain hash differs:'+p.name)
   provenance.append(dict(sampler=sampler,chain=k,path=str(p.relative_to(root)),sha256=actual))
   with np.load(p,allow_pickle=False) as a:
    z=a['z_raw'];theta=transform(z);om=a['omega'];retained=a['z'];iterations=a['iteration'];beta=a['beta']
    if z.ndim!=2 or z.shape[1]!=7 or not np.isfinite(theta).all() or np.any(om<=0):raise ValueError('Invalid chain')
    if not len(retained)==len(om)==len(beta)==len(iterations):raise ValueError('Unpaired saved arrays')
    if len(z)!=receipt['iters']-receipt['warmup']:raise ValueError('Wrong post-warmup length')
    if not np.allclose(retained,z[iterations-receipt['warmup']]):raise ValueError('Saved states do not match iteration labels')
    omegas.append(om.copy())
   chains.append(theta)
   cpos=np.log(theta[:,2]/.05)/np.log(40);apos=np.log(theta[:,3]*60)/np.log(120)
   if np.any(cpos< -1e-10) or np.any(cpos>1+1e-10) or np.any(apos< -1e-10) or np.any(apos>1+1e-10):raise ValueError('Prior support changed')
   for width in [.01,.05,.10]:bounds.append(dict(sampler=sampler,chain=k,log_prior_edge_fraction=width,c_lower_mass=float(np.mean(cpos<width)),A_upper_mass=float(np.mean(apos>1-width)),joint_edge_mass=float(np.mean((cpos<width)&(apos>1-width))),status='NONCONVERGED_CHAIN_OCCUPANCY_NOT_ADMITTED_POSTERIOR_MASS'))
   vals={**dict(zip(PARAMS,theta.T)),**functionals(theta)}
   for name,x in vals.items():
    q=np.quantile(x,[.025,.5,.975]);summaries.append(dict(sampler=sampler,chain=k,functional=name,mean=float(np.mean(x)),lo95=float(q[0]),median=float(q[1]),hi95=float(q[2]),scope='empirical summaries of nonconverged saved draws'))
   s2=theta[:,0]**2
   for season,tau in [('cool',theta[:,1]),('warm',theta[:,6])]:blockcorr.append(dict(sampler=sampler,chain=k,season=season,corr_GP_variance_noise_variance=float(np.corrcoef(s2,2*tau*tau)[0,1])))
  stacked=np.stack(chains);vals={**{n:stacked[:,:,i] for i,n in enumerate(PARAMS)},**{n:np.stack([functionals(t)[n] for t in chains]) for n in functionals(chains[0])}}
  for name,x in vals.items():
   rh=float(az.rhat(x,method='rank'));eb=float(az.ess(x,method='bulk'));et=float(az.ess(x,method='tail'));diagnostics.append(dict(sampler=sampler,functional=name,rhat=rh,ess_bulk=eb,ess_tail=et,passes_recorded_numeric_thresholds=bool(np.isfinite([rh,eb,et]).all() and rh<=1.01 and eb>=400 and et>=400),scope='passing functional alone does not admit joint posterior'))
 for name,rows in [('boundary_occupancy',bounds),('chain_functionals',summaries),('functional_diagnostics',diagnostics),('variance_tradeoff',blockcorr),('input_provenance',provenance)]:pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False)
 result=dict(status='SAVED_DRAW_GEOMETRY_AUDITED',model_refitted=False,priors_changed=False,chains_discarded=False,manuscript_changed=False,posterior_admitted=False,arviz_version=az.__version__,input_chains=len(provenance))
 (out/'execution.json').write_text(json.dumps(result,indent=2));print(pd.DataFrame(bounds).query('log_prior_edge_fraction==0.05').to_string(index=False));print(pd.DataFrame(diagnostics).to_string(index=False));print(json.dumps(result,indent=2))

def selftest():
 z=np.array([[0.,-.5,np.log(.05),np.log(2.),0.,0.,-.5]])
 t=transform(z);f=functionals(t)
 assert np.allclose(t[0,[0,2,3,4,5]],[1,.05,2,.5,.5])
 assert np.allclose(f['spatial_efold_km'],20) and np.allclose(f['latent_temporal_corr_day1'],1/3)
 assert np.allclose(np.exp(f['log_temporal_halfcorr_days']),.5)
 return {'status':'PASSED','scope':'functional algebra only'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');p.add_argument('--root',default=str(ROOT));p.add_argument('--out',default=str(ROOT/'met/sampler_geometry_review'));a=p.parse_args()
 if a.selftest:print(json.dumps(selftest()))
 else:analyse(a.root,a.out)
