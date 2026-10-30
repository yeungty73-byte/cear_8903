"""L1 joint v3 repaired: paired latent draws and coherent predictive mixtures.
The Gneiting covariance and seasonal Student-t observation family are retained.
The documented HM80 adapter changes the input construction;it is not a numerical
reproduction of the old summed-route design. No causal verdict is emitted.
"""
from pathlib import Path
import argparse,ast,hashlib,json,math,time
import numpy as np,pandas as pd
from scipy import linalg,special,stats
ROOT=Path(__file__).resolve().parent
NAMES=['sigma','tau_cool','c','A','alpha','b','tau_warm']
REC={'wv':'woodville','hh':'hudson','og':'ogeecheeton'}
JITTER=1e-9

def sha(b):return hashlib.sha256(b).hexdigest()
def read_local(p):
 p=Path(p)
 if p.is_symlink() or getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Not staged:'+str(p))
 return p.read_bytes()
def gneiting(H,U,theta):
 sig,tc,c,A,al,b,tw=theta;psi=1+A*np.abs(U)**(2*al)
 return sig**2/psi*np.exp(-c*H/psi**(b/2))
def to_theta(z):
 sig,tc,sc,A,tw=np.exp(np.asarray(z)[[0,1,2,3,6]]);return np.array([sig,tc,sc/sig**2,A,special.expit(z[4]),special.expit(z[5]),tw])
def log_prior(z):
 if not np.isfinite(z).all():return -np.inf
 with np.errstate(over='ignore',under='ignore',divide='ignore',invalid='ignore'):
  t=to_theta(z);sig,tc,c,A,al,b,tw=t
  if not np.isfinite(t).all() or min(sig,tc,tw)<=0 or not(0<al<1 and 0<b<1) or not .05<=c<=2 or not 1/60<=A<=2:return -np.inf
  value=stats.halfnorm.logpdf(sig)+z[0]+stats.halfnorm.logpdf(tc)+z[1]+stats.halfnorm.logpdf(tw)+z[6]+stats.beta.logpdf(al,2,2)+np.log(al*(1-al))+np.log(b*(1-b))
 return float(value) if np.isfinite(value) else -np.inf
def factor(z,omega,y,X,H,U,warm,V0,Kbeta=None):
 theta=to_theta(z);G=gneiting(H,U,theta)+JITTER*np.eye(len(y));tau=np.where(warm,theta[6],theta[1]);d=tau*tau/omega
 M=G+(V0*(X@X.T) if Kbeta is None else Kbeta)+np.diag(d)
 L=linalg.cholesky(M,lower=True,check_finite=False);q=linalg.solve_triangular(L,y,lower=True,check_finite=False)
 return float(-.5*q@q-np.log(np.diag(L)).sum()),L,G,d

def beta_moments(y,X,L,V0):
 invy=linalg.cho_solve((L,True),y,check_finite=False);invX=linalg.cho_solve((L,True),X,check_finite=False)
 mean=V0*(X.T@invy);cov=V0*np.eye(X.shape[1])-V0*V0*(X.T@invX);return mean,(cov+cov.T)/2

def sample_chain_mh(y,X,H,U,warm,iters,warmup,retain_every,seed,nu=4,V0=10):
 rng=np.random.default_rng(seed);z=np.array([0.,-.5,np.log(.3),np.log(.2),0.,0.,-.5])+rng.normal(0,.12,7);omega=np.ones(len(y))
 Kbeta=V0*(X@X.T)
 ll,L,G,d=factor(z,omega,y,X,H,U,warm,V0,Kbeta);lp=ll+log_prior(z);proposal=np.eye(7)*.01
 allz=np.empty((iters,7));saved_z=[];saved_o=[];saved_b=[];saved_i=[];accepted=0;t0=time.monotonic()
 for i in range(iters):
  if 200<=i<warmup and i%100==0:proposal=np.cov(allz[:i].T)*(2.38**2/7)+1e-6*np.eye(7)
  zp=rng.multivariate_normal(z,proposal);prior=log_prior(zp)
  if np.isfinite(prior):
   try:llp,Lp,Gp,dp=factor(zp,omega,y,X,H,U,warm,V0,Kbeta)
   except linalg.LinAlgError:llp=-np.inf
   if np.log(rng.random())<llp+prior-lp:z,lp,L,G,d=zp,llp+prior,Lp,Gp,dp;accepted+=1
  if i%5==4:
   K=G+Kbeta;Lf=linalg.cholesky(K,lower=True,check_finite=False)
   u1=Lf@rng.normal(size=len(y));u2=np.sqrt(d)*rng.normal(size=len(y))
   eps=u2-d*linalg.cho_solve((L,True),u1+u2-y,check_finite=False)
   theta=to_theta(z);tau=np.where(warm,theta[6],theta[1]);omega=rng.gamma((nu+1)/2,2/(nu+eps**2/(tau*tau)))
   ll,L,G,d=factor(z,omega,y,X,H,U,warm,V0,Kbeta);lp=ll+log_prior(z)
  allz[i]=z
  if i>=warmup and (i-warmup)%retain_every==0:
   m,V=beta_moments(y,X,L,V0);Lb=linalg.cholesky(V,lower=True)
   saved_z.append(z.copy());saved_o.append(omega.copy());saved_b.append(m+Lb@rng.normal(size=len(m)));saved_i.append(i)
  if (i+1)%500==0:print('chain',seed,'iteration',i+1,'of',iters,'elapsed seconds',round(time.monotonic()-t0),flush=True)
 return dict(z_raw=allz[warmup:],z=np.array(saved_z),omega=np.array(saved_o),beta=np.array(saved_b),iteration=np.array(saved_i),proposal_covariance=proposal,acceptance=accepted/iters,elapsed_seconds=time.monotonic()-t0)

def conditional_gp(theta,omega,beta,y_train,X_train,X_test,Hnn,Unn,Htn,Utn,Htt,Utt,warm_train):
 G=gneiting(Hnn,Unn,theta);d=np.where(warm_train,theta[6],theta[1])**2/omega
 C=G+np.diag(d+JITTER);L=linalg.cholesky(C,lower=True,check_finite=False);cross=gneiting(Htn,Utn,theta)
 mu=X_test@beta+cross@linalg.cho_solve((L,True),y_train-X_train@beta,check_finite=False)
 V=gneiting(Htt,Utt,theta)-cross@linalg.cho_solve((L,True),cross.T,check_finite=False)
 return mu,(V+V.T)/2

def inv_yj(z,lam):
 z=np.asarray(z);result=np.empty_like(z);pos=z>=0
 result[pos]=np.expm1(np.log1p(lam*z[pos])/lam)
 k=2-lam;result[~pos]=-np.expm1(np.log1p(-k*z[~pos])/k)
 return result

def transform_response(y,train,use_yj=True):
 lam=float(stats.yeojohnson_normmax(y[train])) if use_yj else 1.
 if not 0<lam<2:raise ValueError('Yeo-Johnson power does not map onto the real line;do not fit unbounded residuals without revising the model')
 transformed=stats.yeojohnson(y,lmbda=lam);mean=float(transformed[train].mean());sd=float(transformed[train].std())
 if not sd>0:raise ValueError('No training outcome variation')
 logjac=np.where(y>=0,(lam-1)*np.log1p(np.maximum(y,0)),(1-lam)*np.log1p(np.maximum(-y,0)))-np.log(sd)
 return (transformed-mean)/sd,dict(lambda_yj=lam,mean=mean,sd=sd),logjac

def design(frame,train,geometry,mode):
 sites=sorted(frame.site.unique());A=pd.DataFrame(index=frame.index)
 for site in sites:A['site_'+site]=frame.site.eq(site).astype(float)
 for month in range(2,13):A['month_'+str(month)]=frame.day.dt.month.eq(month).astype(float)
 A['lws']=frame.logwind
 if mode!='L-only':A['H']=frame['X_'+geometry]
 if mode!='H-only':A['L']=frame['XL_'+geometry]
 mu=A.loc[train].mean();sd=A.loc[train].std(ddof=0);keep=[c for c in A if c.startswith(('site_','month_')) or sd[c]>1e-12]
 A=A[keep].copy()
 for c in keep:
  if not c.startswith(('site_','month_')):A[c]=(A[c]-mu[c])/sd[c]
 if any(not frame.loc[train,'site'].eq(s).any() for s in sites):raise ValueError('Site absent from training')
 if (mode!='L-only' and 'H' not in keep) or (mode!='H-only' and 'L' not in keep):raise ValueError('Selected traffic predictor has no training variation')
 return A,dict(means=mu.to_dict(),scales=sd.to_dict(),columns=keep,standardized_columns=[c for c in keep if not c.startswith(('site_','month_'))])

def diagnostics(chains,columns):
 import arviz as az
 raw=np.stack([np.array([to_theta(z) for z in c['z_raw']]) for c in chains]);betas=np.stack([c['beta'] for c in chains]);rows=[]
 for name,x in [(n,raw[:,:,i]) for i,n in enumerate(NAMES)]+[('beta_'+n,betas[:,:,i]) for i,n in enumerate(columns)]:
  rows.append(dict(parameter=name,rhat=float(az.rhat(x,method='rank')),ess_bulk=float(az.ess(x,method='bulk')),ess_tail=float(az.ess(x,method='tail'))))
 return pd.DataFrame(rows)

def predictive(chains,frame,X,y,train,H,U,trmeta,logjac,draws,seed,nu):
 rng=np.random.default_rng(seed);tn=np.flatnonzero(train);te=np.flatnonzero(~train);pairs=[(c,i) for c in chains for i in range(len(c['z']))]
 selected=rng.choice(len(pairs),min(draws,len(pairs)),replace=False)
 if len(selected)<100:raise ValueError('Fewer than100 predictive states retained;increase retained draws')
 reps=[];logdens=[];warm=frame.day.dt.month.between(4,9).to_numpy()
 for k,ind in enumerate(selected):
  c,i=pairs[ind];theta=to_theta(c['z'][i]);mu,V=conditional_gp(theta,c['omega'][i],c['beta'][i],y[tn],X[tn],X[te],H[np.ix_(tn,tn)],U[np.ix_(tn,tn)],H[np.ix_(te,tn)],U[np.ix_(te,tn)],H[np.ix_(te,te)],U[np.ix_(te,te)],warm[tn])
  noise=np.where(warm[te],theta[6],theta[1])**2/rng.gamma(nu/2,2/nu,len(te))
  cov=V+np.diag(noise+JITTER);L=linalg.cholesky(cov,lower=True,check_finite=False);reps.append(mu+L@rng.normal(size=len(te)))
  logdens.append(stats.norm.logpdf(y[te],mu,np.sqrt(np.diag(cov))))
  if (k+1)%100==0:print('posterior predictive draw',k+1,'of',len(selected),flush=True)
 reps=np.asarray(reps);rep_y=inv_yj(reps*trmeta['sd']+trmeta['mean'],trmeta['lambda_yj']);lo,med,hi=np.quantile(rep_y,[.025,.5,.975],axis=0)
 pred=frame.loc[~train,['site','day','outcome']].copy();pred['median']=med;pred['lo95']=lo;pred['hi95']=hi;pred['covered']=((pred.outcome>=lo)&(pred.outcome<=hi));pred['log_predictive_density']=special.logsumexp(np.asarray(logdens),axis=0)-np.log(len(selected))+logjac[te]
 pred['season']=np.where(warm[te],'warm','cool');rows=[]
 for label,g in [('all',pred),*list(pred.groupby('season'))]:rows.append(dict(season=label,n=len(g),coverage95=float(g.covered.mean()),mean_width=float((g.hi95-g.lo95).mean()),MAE_of_predictive_median=float(abs(g.outcome-g['median']).mean()),mean_log_predictive_density=float(g.log_predictive_density.mean())))
 return pred,pd.DataFrame(rows),rep_y

def load_hm80(route,pollutant,firstheavy):
 frames=[];inputs=[]
 for code,site in REC.items():
  path=ROOT/f'met/hm80_refits/{route}_{code}_{pollutant}_F{firstheavy}_daily.csv';raw=read_local(path);d=pd.read_csv(__import__('io').BytesIO(raw));d['day']=pd.to_datetime(d.day,errors='raise')
  if d.day.duplicated().any():raise ValueError('Duplicate input days')
  d['site']=site;d['outcome']=d.y-d.bg;frames.append(d);inputs.append(dict(path=str(path),sha256=sha(raw)))
 frame=pd.concat(frames,ignore_index=True).sort_values(['day','site']).reset_index(drop=True)
 if not np.isfinite(frame[['outcome','logwind','X_sensor','X_centroid','XL_sensor','XL_centroid']]).all().all():raise ValueError('Nonfinite common design')
 mappath=ROOT/'hh_map.py';raw=read_local(mappath);tree=ast.parse(raw.decode('utf-8-sig'));sites=None
 for node in tree.body:
  if isinstance(node,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='SITES' for x in node.targets):sites=ast.literal_eval(node.value)
 if sites is None:raise ValueError('No literal sensor coordinates')
 xy={s:np.array([(sites[s][1]+81.13)*111.32*np.cos(np.deg2rad(32.07)),(sites[s][0]-32.07)*110.57]) for s in REC.values()};inputs.append(dict(path=str(mappath),sha256=sha(raw)))
 frame.attrs['observation_support']='site-assigned satellite daily columns in1e15molecules/cm2;point covariance approximation,not areal integration' if pollutant=='no2' else 'stored daily PM2.5 series;site-specific retained hours;point covariance approximation'
 return frame,xy,inputs

def run_frame(frame,xy,geometry,dest,iters=14000,warmup=7000,chains=4,retain_every=10,predictive_draws=800,seed=8903,nu=4.,mode='joint',use_yj=True):
 dest=Path(dest);dest.mkdir(parents=True,exist_ok=True);weeks=frame.day.dt.to_period('W-SUN').astype(str);unique=np.array(sorted(weeks.unique()));rng=np.random.default_rng(seed);held=set(rng.choice(unique,max(1,int(.2*len(unique))),replace=False));train=~weeks.isin(held).to_numpy()
 if train.sum()<100 or (~train).sum()<30:raise ValueError('Inadequate training/test support')
 Xdf,xmeta=design(frame,train,geometry,mode);X=Xdf.to_numpy();y,ymeta,jac=transform_response(frame.outcome.to_numpy(),train,use_yj)
 P=np.array([xy[s] for s in frame.site]);H=np.linalg.norm(P[:,None]-P[None,:],axis=-1);time_days=(frame.day-frame.day.min()).dt.days.to_numpy(float);U=abs(time_days[:,None]-time_days[None,:]);warm=frame.day.dt.month.between(4,9).to_numpy();ix=np.ix_(train,train)
 frame.assign(training=train,week=weeks).to_csv(dest/'design_and_split.csv',index=False);(dest/'transforms.json').write_text(json.dumps(dict(predictors=xmeta,outcome=ymeta),indent=2))
 chains_out=[]
 for k in range(chains):
  c=sample_chain(y[train],X[train],H[ix],U[ix],warm[train],iters,warmup,retain_every,seed+k*101,nu);chains_out.append(c);np.savez_compressed(dest/f'chain_{k+1}.npz',**c)
 diag=diagnostics(chains_out,list(Xdf.columns));diag.to_csv(dest/'diagnostics.csv',index=False)
 pred,scores,reps=predictive(chains_out,frame,X,y,train,H,U,ymeta,jac,predictive_draws,seed+13,nu);pred.to_csv(dest/'posterior_predictive.csv',index=False);scores.to_csv(dest/'predictive_scores.csv',index=False);np.savez_compressed(dest/'predictive_draws.npz',draws=reps)
 omega_draws=np.concatenate([c['omega'] for c in chains_out]);omega_summary=frame.loc[train,['site','day']].copy();omega_summary['posterior_mean_omega']=omega_draws.mean(0);omega_summary['Pr_omega_below_half']=(omega_draws<.5).mean(0);omega_summary['mean_omega_below_half']=omega_draws.mean(0)<.5;omega_summary.to_csv(dest/'latent_scale_diagnostics.csv',index=False)
 beta=np.concatenate([c['beta'] for c in chains_out]);coef=[]
 for j,name in enumerate(Xdf.columns):
  lo,med,hi=np.quantile(beta[:,j],[.025,.5,.975]);coef.append(dict(parameter=name,median=med,lo95=lo,hi95=hi,Pr_positive=float((beta[:,j]>0).mean()),scale='standardized transformed response;training predictor SD where standardized'))
 pd.DataFrame(coef).to_csv(dest/'coefficients.csv',index=False)
 comp=bool(np.isfinite(diag[['rhat','ess_bulk','ess_tail']]).all().all() and (diag.rhat<=1.01).all() and (diag.ess_bulk>=400).all() and (diag.ess_tail>=400).all());allscore=scores[scores.season=='all'].iloc[0];season_ok=set(scores.season)>={'cool','warm'} and all((scores[scores.season.isin(['cool','warm'])].n>=20)) and all(scores[scores.season.isin(['cool','warm'])].coverage95.between(.85,.99))
 hl_corr=float(frame.loc[train,['X_'+geometry,'XL_'+geometry]].corr().iloc[0,1]);vif=1/(1-hl_corr*hl_corr) if abs(hl_corr)<1 else np.inf
 receipt=dict(status='CORRECTED_JOINT_FIT_EXECUTED',sampler=SAMPLER,geometry_predictor=geometry,covariance_coordinates='actual sensors for both predictor variants',mode=mode,nu=nu,observation_support=frame.attrs.get('observation_support','synthetic fixture'),prior='v3 priors retained;beta N(0,10 I);seasonal half-normal scales;bounded log c and log A;alpha Beta(2,2);b Uniform(0,1)',iters=iters,warmup=warmup,chains=chains,retention_interval=retain_every,adaptation_after_warmup=False,training_rows=int(train.sum()),test_rows=int((~train).sum()),heldout_weeks=sorted(held),numerical_checks_pass=comp,predictive_screen_pass=bool(.90<=allscore.coverage95<=.98 and season_ok),H_L_VIF=float(vif) if np.isfinite(vif) else None,weak_design_flag=bool(mode=='joint' and vif>=10),formal_causal_verdict=False,class_robustness_established=False,validation='development held-out-week interpolation;not untouched future validation;no LOWO claim',full_sampler_SBC_completed=False,response_transform_uncertainty_propagated=False,numerical_GP_nugget=JITTER,posterior_predictive_method='pooled paired-state predictive draws with latent GP covariance and fresh Student-t mixture noise',response_transform=ymeta,arviz_version=__import__('arviz').__version__)
 (dest/'execution.json').write_text(json.dumps(receipt,indent=2));print(json.dumps(receipt,indent=2));return receipt

def selftest():
 rng=np.random.default_rng(5);n=12;X=np.c_[np.ones(n),rng.normal(size=(n,2))];y=rng.normal(size=n);P=rng.normal(size=(n,2));H=np.linalg.norm(P[:,None]-P[None,:],axis=-1);U=abs(np.arange(n)[:,None]-np.arange(n)[None,:]);warm=np.arange(n)%2==0;z=np.array([0,-.5,np.log(.3),np.log(.2),0,0,-.5]);om=np.exp(rng.normal(0,.2,n))
 ll,L,G,d=factor(z,om,y,X,H,U,warm,10.);m,V=beta_moments(y,X,L,10.);C=G+np.diag(d);CiX=linalg.solve(C,X,assume_a='pos');V2=linalg.inv(X.T@CiX+np.eye(3)/10);m2=V2@X.T@linalg.solve(C,y,assume_a='pos')
 if not np.allclose(m,m2,atol=1e-9) or not np.allclose(V,V2,atol=1e-9):raise AssertionError('Conjugate beta oracle')
 N=5000;K=G+10*X@X.T;u1=linalg.cholesky(K,lower=True)@rng.normal(size=(n,N));u2=np.sqrt(d)[:,None]*rng.normal(size=(n,N));eps=u2-d[:,None]*linalg.cho_solve((L,True),u1+u2-y[:,None]);em=d*linalg.cho_solve((L,True),y);ev=np.diag(d)-d[:,None]*linalg.cho_solve((L,True),np.diag(d))
 if np.max(abs(eps.mean(1)-em)/np.sqrt(np.diag(ev)/N))>=6:raise AssertionError('Conditional residual mean')
 if np.linalg.norm(np.cov(eps)-ev)/np.linalg.norm(ev)>=.09:raise AssertionError('Conditional residual covariance')
 c=sample_chain(y,X,H,U,warm,240,200,2,9)
 if c['z'].shape!=(20,7) or c['omega'].shape!=(20,n) or c['beta'].shape!=(20,3):raise AssertionError('Unpaired posterior states')
 a=np.linspace(-5,5,101)
 for lam in [.3,.8,1.,1.5,1.8]:
  if not np.allclose(inv_yj(stats.yeojohnson(a,lmbda=lam),lam),a):raise AssertionError('Response inverse')
 import arviz as az
 sample=rng.normal(size=(4,1000));r=float(az.rhat(sample,method='rank'));e=float(az.ess(sample,method='bulk'));et=float(az.ess(sample,method='tail'))
 if not np.isfinite([r,e,et]).all():raise AssertionError('Diagnostic API smoke test')
 return dict(status='PASSED',checks=['conditional_beta_oracle','conditional_residual_moments','paired_state_retention','response_inverse','ArviZ_API'],full_sampler_SBC_completed=False,empirical_calibration=False)

def artifact_hash(path):
 b=Path(path).read_bytes()
 if Path(path).suffix in ['.csv','.json','.txt','.py','.md']:b=b.replace(b'\r\n',b'\n')
 return sha(b)

def main():
 global SAMPLER
 p=argparse.ArgumentParser();p.add_argument('--hm80-route',choices=['510107','510129']);p.add_argument('--selftest',action='store_true');p.add_argument('--pollutant',choices=['no2','pm25'],default='no2');p.add_argument('--firstheavy',type=int,choices=[8,9],default=8);p.add_argument('--geometry',choices=['sensor','centroid'],default='sensor');p.add_argument('--mode',choices=['joint','H-only','L-only'],default='joint');p.add_argument('--iters',type=int,default=14000);p.add_argument('--warmup',type=int,default=7000);p.add_argument('--chains',type=int,default=4);p.add_argument('--retain-every',type=int,default=10);p.add_argument('--predictive-draws',type=int,default=800);p.add_argument('--no-yj',action='store_true');p.add_argument('--out');p.add_argument('--sampler',choices=['mh','elliptical'],default='mh');a=p.parse_args()
 SAMPLER=a.sampler
 if a.selftest:print(json.dumps(selftest(),indent=2));return
 if not a.hm80_route:raise ValueError('Specify --hm80-route;the unweighted/summed-route fallback is retired')
 if a.chains<2 or a.warmup<200 or a.iters-a.warmup<100 or a.retain_every<1 or a.predictive_draws<100:raise ValueError('Invalid run dimensions')
 frame,xy,inputs=load_hm80(a.hm80_route,a.pollutant,a.firstheavy);dest=Path(a.out or ROOT/f'met/joint_v3_repaired/{a.hm80_route}_{a.pollutant}_F{a.firstheavy}_{a.geometry}_{a.mode}');dest.mkdir(parents=True,exist_ok=True)
 signature=sha(json.dumps(dict(arguments=vars(a),inputs=inputs,model_source=artifact_hash(__file__),versions={'numpy':np.__version__,'pandas':pd.__version__,'scipy':__import__('scipy').__version__,'arviz':__import__('arviz').__version__}),sort_keys=True).encode());job=dest/'job_complete.json'
 if job.exists():
  old=json.loads(job.read_text())
  if old['signature']!=signature:raise ValueError('Existing completed job has different inputs/options;use a separate --out directory')
  for name,pin in old['artifacts'].items():
   if artifact_hash(dest/name)!=pin:raise ValueError('Completed result changed:'+name)
  print('Completed matching refit verified;no resampling:',dest);return
 (dest/'inputs.json').write_text(json.dumps(inputs,indent=2));(dest/'job_started.json').write_text(json.dumps(dict(signature=signature,arguments=vars(a)),indent=2))
 run_frame(frame,xy,a.geometry,dest,a.iters,a.warmup,a.chains,a.retain_every,a.predictive_draws,mode=a.mode,use_yj=not a.no_yj)
 for item in inputs:
  if sha(read_local(item['path']))!=item['sha256']:raise ValueError('Input changed during computation')
 artifacts={p.name:artifact_hash(p) for p in dest.iterdir() if p.is_file() and p.name!='job_complete.json'}
 job.write_text(json.dumps(dict(signature=signature,artifacts=artifacts),indent=2))
# SAMPLER_PILOT_ESIS_V1
SAMPLER='mh'

def prior_white_to_z(x):
 u=special.ndtr(np.asarray(x,float))
 if not np.isfinite(u).all() or np.any(u<=0) or np.any(u>=1):raise FloatingPointError('Prior transform outside floating-point interior')
 sig,tc,tw=np.sqrt(2.)*special.erfinv(u[[0,1,6]]);lc=np.log(.05)+u[2]*np.log(40.);lA=np.log(1/60)+u[3]*np.log(120.);al=stats.beta.ppf(u[4],2,2);b=u[5]
 return np.array([np.log(sig),np.log(tc),2*np.log(sig)+lc,lA,special.logit(al),special.logit(b),np.log(tw)])

def z_to_prior_white(z):
 t=to_theta(z);sig,tc,c,A,al,b,tw=t
 u=np.array([special.erf(sig/np.sqrt(2.)),special.erf(tc/np.sqrt(2.)),np.log(c/.05)/np.log(40.),np.log(A*60.)/np.log(120.),stats.beta.cdf(al,2,2),b,special.erf(tw/np.sqrt(2.))])
 if not np.isfinite(u).all() or np.any(u<=0) or np.any(u>=1):raise FloatingPointError('Inverse prior transform outside floating-point interior')
 return special.ndtri(u)

def elliptical_step(x,indices,ll,payload,likelihood,rng,max_evaluations=1000):
 indices=np.asarray(indices,int);base=x.copy();direction=rng.normal(size=len(indices));height=ll+np.log(max(rng.random(),np.finfo(float).tiny));angle=rng.uniform(0,2*np.pi);low=angle-2*np.pi;high=angle
 for evaluations in range(1,max_evaluations+1):
  proposed=base.copy();proposed[indices]=base[indices]*np.cos(angle)+direction*np.sin(angle)
  llp,pp=likelihood(proposed)
  if np.isfinite(llp) and llp>height:return proposed,llp,pp,evaluations
  if angle<0:low=angle
  else:high=angle
  angle=rng.uniform(low,high)
 raise RuntimeError('Elliptical slice bracket limit;no silent rejection or tuning change')

def interweave_scales(z,omega,warm,nu,rng):
 z=z.copy();omega=omega.copy();theta=to_theta(z);before=np.where(warm,theta[6],theta[1])**2/omega
 for mask,index,old_tau in [(~warm,1,theta[1]),(warm,6,theta[6])]:
  precision=omega[mask]/old_tau**2;shape=(int(mask.sum())*nu+1)/2;rate=(1+nu*precision.sum())/2;q=rng.gamma(shape,1/rate)
  if not np.isfinite(q) or q<=0:raise FloatingPointError('Invalid interweaving scale')
  z[index]=.5*np.log(q);omega[mask]=precision*q
 after_theta=to_theta(z);after=np.where(warm,after_theta[6],after_theta[1])**2/omega
 error=float(np.max(abs(after-before)/np.maximum(abs(before),1e-300)))
 if not np.allclose(after,before,rtol=2e-12,atol=1e-14):raise AssertionError('Conditional observation covariance changed in interweaving')
 return z,omega,error

def sample_chain_elliptical(y,X,H,U,warm,iters,warmup,retain_every,seed,nu=4,V0=10):
 rng=np.random.default_rng(seed);x=rng.normal(0,.5,7);z=prior_white_to_z(x);omega=np.ones(len(y));Kbeta=V0*(X@X.T)
 ll,L,G,d=factor(z,omega,y,X,H,U,warm,V0,Kbeta);payload=(z,L,G,d)
 raw=np.empty((iters,7));sz=[];so=[];sb=[];si=[];evaluations=np.zeros(2,dtype=int);max_error=0.;started=time.monotonic()
 for i in range(iters):
  def likelihood(proposed):
   try:
    zp=prior_white_to_z(proposed);llp,Lp,Gp,dp=factor(zp,omega,y,X,H,U,warm,V0,Kbeta)
    return llp,(zp,Lp,Gp,dp)
   except (FloatingPointError,linalg.LinAlgError):return -np.inf,None
  for j,block in enumerate([[0,2,3,4,5],[1,6]]):
   x,ll,payload,ne=elliptical_step(x,block,ll,payload,likelihood,rng);evaluations[j]+=ne
  z,L,G,d=payload
  if i%5==4:
   Lf=linalg.cholesky(G+Kbeta,lower=True,check_finite=False);u1=Lf@rng.normal(size=len(y));u2=np.sqrt(d)*rng.normal(size=len(y));eps=u2-d*linalg.cho_solve((L,True),u1+u2-y,check_finite=False)
   theta=to_theta(z);tau=np.where(warm,theta[6],theta[1]);omega=rng.gamma((nu+1)/2,2/(nu+eps**2/tau**2))
   z,omega,error=interweave_scales(z,omega,warm,nu,rng);max_error=max(max_error,error);x[[1,6]]=special.ndtri(special.erf(np.exp(z[[1,6]])/np.sqrt(2.)))
   if not np.isfinite(x).all():raise FloatingPointError('Invalid interwoven prior coordinate')
   ll,L,G,d=factor(z,omega,y,X,H,U,warm,V0,Kbeta);payload=(z,L,G,d)
  raw[i]=z
  if i>=warmup and (i-warmup)%retain_every==0:
   mean,cov=beta_moments(y,X,L,V0);beta=mean+linalg.cholesky(cov,lower=True)@rng.normal(size=len(mean));sz.append(z.copy());so.append(omega.copy());sb.append(beta);si.append(i)
  if (i+1)%100==0:print('elliptical chain',seed,'iteration',i+1,'of',iters,'seconds',round(time.monotonic()-started),'likelihood evaluations',int(evaluations.sum()),flush=True)
 return dict(z_raw=raw[warmup:],z=np.array(sz),omega=np.array(so),beta=np.array(sb),iteration=np.array(si),elliptical_evaluations=evaluations,max_variance_invariance_error=max_error,sampler=np.array('prior-whitened blocked elliptical slice plus scale interweaving'),elapsed_seconds=time.monotonic()-started)

def sample_chain(*args,**kwargs):
 return sample_chain_elliptical(*args,**kwargs) if SAMPLER=='elliptical' else sample_chain_mh(*args,**kwargs)

def sampler_selftest():
 rng=np.random.default_rng(721);checks=[]
 for _ in range(20):
  x=rng.normal(0,.7,7);z=prior_white_to_z(x)
  if not np.allclose(z_to_prior_white(z),x,atol=1e-9):raise AssertionError('Prior transform round trip')
  jac=np.column_stack([(prior_white_to_z(x+np.eye(7)[j]*1e-5)-prior_white_to_z(x-np.eye(7)[j]*1e-5))/(2e-5) for j in range(7)])
  residual=log_prior(z)+np.linalg.slogdet(jac)[1]-stats.norm.logpdf(x).sum()
  if not np.isclose(residual,np.log(np.log(40.)*np.log(120.)),atol=1e-6):raise AssertionError('Original prior not preserved')
 checks.append('prior density and transform preserved')
 z=prior_white_to_z(np.zeros(7));om=rng.gamma(2,.5,12);warm=np.arange(12)%2==0
 for _ in range(100):z,om,error=interweave_scales(z,om,warm,4.,rng)
 checks.append('interweaving preserves observation covariance')
 precision=rng.gamma(2,.5,6);q=np.array([.03,.1,.3,1.,3.]);n=len(precision)
 original=np.array([stats.halfnorm.logpdf(np.sqrt(v))+stats.gamma.logpdf(precision*v,2,scale=.5).sum()+n*np.log(v)-.5*np.log(v)-np.log(2) for v in q])
 conditional=stats.gamma.logpdf(q,(4*n+1)/2,scale=2/(1+4*precision.sum()))
 if np.ptp(original-conditional)>1e-9:raise AssertionError('Incorrect interweaving conditional density')
 checks.append('interweaving Gamma conditional verified algebraically and numerically')
 A=rng.normal(size=(9,7));yy=rng.normal(size=9);V=np.linalg.inv(np.eye(7)+A.T@A);mean=V@A.T@yy
 def ll(x):return -.5*np.sum((yy-A@x)**2),None
 x=np.zeros(7);value,_=ll(x);draws=[]
 for i in range(10000):
  for block in [[0,2,3,4,5],[1,6]]:x,value,_,_=elliptical_step(x,block,value,None,ll,rng)
  if i>=2000:draws.append(x.copy())
 draws=np.asarray(draws);batch=draws.reshape(40,-1,7).mean(1);mcse=batch.std(0,ddof=1)/np.sqrt(40)
 if np.max(abs(draws.mean(0)-mean)/np.maximum(mcse,1e-12))>6:raise AssertionError('Elliptical mean differs from Gaussian oracle')
 if np.linalg.norm(np.cov(draws.T)-V)/np.linalg.norm(V)>.12:raise AssertionError('Elliptical covariance differs from Gaussian oracle')
 checks.append('blocked elliptical sampler matches Gaussian posterior oracle')
 return dict(status='PASSED',checks=checks,empirical_convergence_established=False,full_sampler_SBC_completed=False)

if __name__=='__main__':main()
