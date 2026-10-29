import numpy as np,pandas as pd
from scipy.linalg import solve
VARIANTS=['background','traffic_only','centroid','sensor','centroid_Honly','sensor_Honly']
RIDGE=1e-6

def raw_design(d,variant):
 doy=d.index.dayofyear.to_numpy();dow=d.index.dayofweek.to_numpy()
 X=pd.DataFrame({'intercept':1.,'background':d.bg,'logwind':d.logwind,'rh':d.rh,'temperature':d.temperature,'sinyear':np.sin(2*np.pi*doy/365.25),'cosyear':np.cos(2*np.pi*doy/365.25)},index=d.index)
 for j in range(1,7):X['dow'+str(j)]=(dow==j).astype(float)
 if variant!='background':
  X['traffic']=d.H
  if not variant.endswith('_Honly'):X['light_traffic']=d.L
 geometry=variant.split('_')[0]
 if geometry in ['centroid','sensor']:
  X['weighted_traffic']=d['X_'+geometry]
  if not variant.endswith('_Honly'):X['weighted_light']=d['XL_'+geometry]
 return X

def transform(train,test,variant):
 A=raw_design(train,variant);B=raw_design(test,variant);names=A.columns.tolist();mu=A.mean();sd=A.std(ddof=0);keep=['intercept']+[k for k in names if k!='intercept' and sd[k]>1e-12]
 if variant.split('_')[0] in ['centroid','sensor'] and 'weighted_traffic' not in keep:raise ValueError('No training variation in weighted traffic')
 if variant!='background' and 'traffic' not in keep:raise ValueError('No training traffic variation')
 A=A[keep];B=B[keep]
 for k in keep:
  if k!='intercept':A.loc[:,k]=(A[k]-mu[k])/sd[k];B.loc[:,k]=(B[k]-mu[k])/sd[k]
 ym=float(train.y.mean());ys=float(train.y.std(ddof=0))
 if not ys>1e-12:raise ValueError('No training outcome variation')
 return A.to_numpy(),B.to_numpy(),(train.y.to_numpy()-ym)/ys,ym,ys,keep

def fit(X,y,w=None):
 w=np.ones(len(y)) if w is None else np.asarray(w);w=w*len(w)/w.sum();pen=np.eye(X.shape[1])*RIDGE;pen[0,0]=0
 return solve(X.T@(w[:,None]*X)+pen,X.T@(w*y),assume_a='pos')

def blocked_refits(d,draws=400,seed=80):
 if len(d)<90:raise ValueError('Fewer than90paired days')
 allrows=[];days=(d.index-pd.Timestamp('1970-01-05')).days.to_numpy()
 for L in [14,28]:
  _,ids=np.unique(days//L,return_inverse=True);nb=int(ids.max()+1)
  weights=np.random.default_rng(seed+L).exponential(size=(draws,nb));eligible=nb>=30
  for variant in VARIANTS:
   X,_,y,ym,ys,names=transform(d,d,variant);betas=np.array([fit(X,y,w[ids]) for w in weights]);target='weighted_traffic' if variant.split('_')[0] in ['centroid','sensor'] else 'traffic' if variant=='traffic_only' else 'background';j=names.index(target);z=betas[:,j]*ys;lo,md,hi=np.quantile(z,[.025,.5,.975])
   point=fit(X,y);res=pd.Series(y-X@point,index=d.index);lagged=res.reindex(d.index-pd.Timedelta(days=1)).to_numpy();mask=np.isfinite(lagged);corr=float(np.corrcoef(res.to_numpy()[mask],lagged[mask])[0,1]) if mask.sum()>3 else np.nan
   allrows.append(dict(variant=variant,target=target,residual_lag1day_corr=corr,days=len(d),block_days=L,blocks=nb,median_per_predictor_SD=md,lo95=lo,hi95=hi,pr_positive=float((z>0).mean()),status='CONDITIONAL_BB_FUNCTIONAL_NO_CAUSAL_VERDICT' if eligible else 'TOO_FEW_BLOCKS_NO_VERDICT'))
 return pd.DataFrame(allrows)

def forward_compare(d,draws=2000):
 last=d.index.max().normalize()+pd.Timedelta(days=1);pred=[];folds=[]
 for f in range(3):
  end=last-pd.Timedelta(days=56*(2-f));start=end-pd.Timedelta(days=56);train=d[d.index<start-pd.Timedelta(days=14)];test=d[(d.index>=start)&(d.index<end)]
  if len(train)<90 or len(test)<10:
   folds.append(dict(fold=f,train_days=len(train),test_days=len(test),status='TOO_THIN'));continue
  row=pd.DataFrame({'day':test.index,'fold':f,'y':test.y.to_numpy()})
  for variant in VARIANTS:
   X,Z,y,ym,ys,names=transform(train,test,variant);b=fit(X,y);row[variant]=ym+ys*(Z@b)
  pred.append(row);folds.append(dict(fold=f,train_days=len(train),test_days=len(test),train_end=str(train.index.max().date()),test_start=str(test.index.min().date()),test_end=str(test.index.max().date()),status='EXECUTED'))
 if not pred:return pd.DataFrame(),pd.DataFrame(folds),pd.DataFrame()
 P=pd.concat(pred,ignore_index=True);days=(pd.DatetimeIndex(P.day)-pd.Timestamp('1970-01-05')).days.to_numpy();rows=[]
 for L in [14,28]:
  _,ids=np.unique(days//L,return_inverse=True);nb=ids.max()+1;W=np.random.default_rng(880+L).exponential(size=(draws,nb));n=np.bincount(ids);den=W@n
  old=(P.centroid-P.y).to_numpy()**2;new=(P.sensor-P.y).to_numpy()**2
  delta=np.bincount(ids,weights=old-new);z=(W@delta)/den;lo,md,hi=np.quantile(z,[.025,.5,.975])
  for v in VARIANTS:
   err=(P[v]-P.y).to_numpy();rows.append(dict(variant=v,test_days=len(P),block_days=L,blocks=nb,RMSE=np.sqrt(np.mean(err**2)),MAE=np.mean(abs(err)),old_minus_new_MSE_median=md,old_minus_new_MSE_lo95=lo,old_minus_new_MSE_hi95=hi,Pr_sensor_lower_MSE=float((z>0).mean()),status='DESCRIPTIVE_PREDICTIVE_SCREEN' if nb<30 else 'CONDITIONAL_LOSS_BB_NO_CAUSAL_VERDICT'))
 return P,pd.DataFrame(folds),pd.DataFrame(rows)
