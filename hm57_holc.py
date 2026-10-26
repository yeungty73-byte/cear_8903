from pathlib import Path
import argparse,hashlib,json
import numpy as np
import pandas as pd
PIN='573b1090aed42e4b578fc9e10c6d617d7abc7183'
def run(source,out,B=40000):
    raw=source.read_text(encoding='utf-8').encode()
    if hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()!=PIN:raise ValueError('Source statistics changed')
    d=pd.read_csv(source,dtype={'tract':str})
    if d.duplicated(['tract','grade','pollutant']).any():raise ValueError('Duplicate identity')
    if not np.isfinite(d[['population','weighted_concentration']]).all().all() or not d.population.gt(0).all():raise ValueError('Invalid sufficient statistics')
    tracts=sorted(d.tract.unique());grades=['A','B','C','D'];w=np.random.default_rng(57).exponential(size=(B,len(tracts)))
    support=[];contrasts=[];joint=[];den0=None
    for pol in ['no2','pm25']:
        x=d[d.pollutant==pol]
        a=x.pivot(index='tract',columns='grade',values='population').reindex(index=tracts,columns=grades).fillna(0).to_numpy()
        b=x.pivot(index='tract',columns='grade',values='weighted_concentration').reindex(index=tracts,columns=grades).fillna(0).to_numpy()
        if den0 is None:den0=a.copy()
        elif not np.allclose(a,den0):raise ValueError('Pollutant population supports differ')
        mu=(w@b)/(w@a);point=b.sum(0)/a.sum(0)
        for k,g in enumerate(grades):
            p=a[:,k]/a[:,k].sum();i=int(p.argmax())
            support.append(dict(pollutant=pol,grade=g,tracts=int((p>0).sum()),effective_population_weight_tracts=float(1/(p@p)),largest_tract=tracts[i],largest_weight_share=p[i],point_mean=point[k]))
        for name,inds in [('A',[0]),('B',[1]),('C',[2]),('AB',[0,1])]:
            z=mu[:,3]-(w@b[:,inds].sum(1))/(w@a[:,inds].sum(1));lo,med,hi=np.quantile(z,[.025,.5,.975]);p=(z>0).mean()
            contrasts.append(dict(pollutant=pol,contrast='D-'+name,point=point[3]-b[:,inds].sum()/a[:,inds].sum(),median=med,lo95=lo,hi95=hi,pr_positive=p,draws=B,all_draws_same_sign=bool(p==0 or p==1),status='CONDITIONAL_ONLY_CHECKS_NOT_DISCHARGED'))
        for name,z in [('D_largest',np.argmax(mu,axis=1)==3),('A_B_C_D_monotone',np.all(np.diff(mu,axis=1)>0,axis=1)),('D_above_A_and_B',(mu[:,3]>mu[:,0])&(mu[:,3]>mu[:,1]))]:
            p=z.mean();joint.append(dict(pollutant=pol,hypothesis=name,probability=p,MCSE=float(np.sqrt(p*(1-p)/B)),draws=B,status='CONDITIONAL_SPATIAL_REWEIGHTING_NOT_CAUSAL'))
    out.mkdir(parents=True,exist_ok=True)
    for name,rows in [('support',support),('contrasts',contrasts),('joint_posteriors',joint)]:pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False)
    (out/'provenance.json').write_text(json.dumps(dict(input_blob=PIN,draws=B,seed=57,tracts=len(tracts),scope='2010 fixed predictions; shared Exp(1) tract weights; no causal attribution or prediction-error propagation'),indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,default=Path('met/hm43_support/tract_grade_sufficient_statistics.csv'));p.add_argument('--out',type=Path,default=Path('met/hm57_holc'));a=p.parse_args();run(a.input,a.out)
