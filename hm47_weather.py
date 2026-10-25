"""HM47: row-qualified observed RH and explicitly distinct block-weight targets.
Preserves HM45/HM46, raw data, manuscript and notes. No downloads or publication.
"""
from pathlib import Path
import argparse,hashlib,json
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
OUT=Path('met/hm47_weather')
KEYS=['ym','hod','mill','ucls','pg']

def qualified(a,b,observed,valid,rh):
    a=np.asarray(a,float);b=np.asarray(b,float);rh=np.asarray(rh,float)
    return np.asarray(observed,bool)&np.asarray(valid,bool)&np.isfinite(a)&np.isfinite(b)&np.isfinite(rh)&(rh>=0)&(rh<=100)&np.isclose(a,b,rtol=1e-6,atol=1e-6)

def evaluate(w,n0,n1,s0,s1,target):
    c0=np.asarray(w@n0);c1=np.asarray(w@n1)
    delta=np.stack([np.asarray(w@b)/c1-np.asarray(w@a)/c0 for a,b in zip(s0,s1)],axis=2)
    q=c1/c1.sum(axis=1,keepdims=True)
    return np.stack([(delta*target[None,:,None]).sum(axis=1),(delta*q[:,:,None]).sum(axis=1)],axis=1)

def estimate(h,cols,condition,days,B):
    x=h[h[condition]|h.dry].dropna(subset=KEYS+cols).copy();x=x[np.isfinite(x[cols]).all(axis=1)].copy()
    x['group']=x[condition].astype(int);original=int(x.group.sum())
    if x.empty:return pd.DataFrame([{'status':'NO_COMMON_SUPPORT','condition_hours':0}])
    x['cell']=list(map(tuple,x[KEYS].to_numpy()))
    n=x.groupby(['cell','group']).size().unstack(fill_value=0).reindex(columns=[0,1],fill_value=0)
    n=n[(n[0]>0)&(n[1]>0)];x=x[x.cell.isin(n.index)]
    if n.empty:return pd.DataFrame([{'status':'NO_COMMON_SUPPORT','condition_hours':original}])
    ci=x.cell.map({c:i for i,c in enumerate(n.index)}).to_numpy();blocks,bi=np.unique(x.daynum.to_numpy()//days,return_inverse=True)
    K,J=len(blocks),len(n);mat=[];v=x[cols].to_numpy(float);g=x.group.to_numpy()
    for group in [0,1]:
        sel=g==group;idx=(bi[sel],ci[sel]);counts=csr_matrix((np.ones(sel.sum()),idx),shape=(K,J))
        sums=[csr_matrix((v[sel,j],idx),shape=(K,J)) for j in range(len(cols))];mat.append((counts,sums))
    target=n[1].to_numpy(float);target/=target.sum()
    def ev(w):return evaluate(w,mat[0][0],mat[1][0],mat[0][1],mat[1][1],target)
    point=ev(np.ones((1,K)))[0];rng=np.random.default_rng(47);draw=[]
    for j in range(0,B,100):draw.append(ev(rng.exponential(size=(min(100,B-j),K))))
    draws=np.concatenate(draw)
    point=np.concatenate([point,(point[:,0]-point[:,1])[:,None]],axis=1)
    draws=np.concatenate([draws,(draws[:,:,0]-draws[:,:,1])[:,:,None]],axis=2)
    rows=[]
    for k,mode in enumerate(['fixed_observed_target','reweighted_target_sensitivity']):
        for j,label in enumerate(['absolute_site','absolute_tybee','site_minus_tybee']):
            z=draws[:,k,j];lo,med,hi=np.quantile(z,[.025,.5,.975]);status='SENSITIVITY_NO_PHYSICAL_VERDICT'
            if np.ptp(z)<1e-10:status='DEGENERATE_NO_VERDICT'
            nc=len(np.unique(bi[g==1]));nd=len(np.unique(bi[g==0]))
            if min(nc,nd)<8:status='FEW_BLOCKS_NO_VERDICT'
            rows.append(dict(target_mode=mode,outcome=label,point=float(point[k,j]),median=float(med),lo95=float(lo),hi95=float(hi),Pr_positive=float((z>0).mean()),status=status,original_condition_hours=original,condition_hours=int(n[1].sum()),dry_hours=int(n[0].sum()),cells=J,blocks=K,condition_blocks=nc,dry_blocks=nd,coverage=float(n[1].sum()/original)))
    return pd.DataFrame(rows)

def main(B):
    p=Path('hm45_weather.py');raw=p.read_text(encoding='utf-8').encode();blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
    if blob!='f5686039f3f5435843001c453dfc6967be686da5':raise ValueError('Inspected HM45 dependency changed')
    import hm45_weather as old
    manifest=[];h=old.prepare(old.read(Path('hh_hourly_v2.csv'),manifest),old.read(Path('met/storm_mask_hourly_v1.csv'),manifest));q=old.read(Path('purpleair/derived_pa_qc_hourly_v2.csv'),manifest)
    q['time']=pd.to_datetime(q.hour,utc=True,errors='raise')
    if q.duplicated(['site','time']).any():raise ValueError('Duplicate sensor-time')
    lineage=[]
    for s in old.SITES+['tybee']:
        z=q[q.site==s].set_index('time').reindex(pd.DatetimeIndex(h.time))
        a=pd.to_numeric(z.pm25,errors='coerce');b=pd.to_numeric(h['pm25_'+s],errors='coerce')
        observed=old.flag(z.rh_imputed).eq(False);valid=old.flag(z.valid).eq(True);rh=pd.to_numeric(z.humidity_a,errors='coerce')
        ok=qualified(a,b,observed,valid,rh);h['ok_'+s]=ok
        lineage.append(dict(site=s,qualified_observed_hours=int(ok.sum()),observed_flag_hours=int(observed.sum()),imputed_flag_hours=int(old.flag(z.rh_imputed).eq(True).sum())))
    rows=[]
    for s in old.SITES:
        for basis,prefix in [('EPA','pm25_'),('local','pm25loc_')]:
            for subset in ['all','matched_observed_RH']:
                d=h if subset=='all' else h[h['ok_'+s]&h.ok_tybee]
                for condition in ['storm','fog']:
                    for days in [7,14,28]:
                        r=estimate(d,[prefix+s,prefix+'tybee'],condition,days,B)
                        for k,val in dict(site=s,basis=basis,RH_subset=subset,condition=condition,block_days=days).items():r[k]=val
                        rows.append(r)
    R=pd.concat(rows,ignore_index=True);OUT.mkdir(parents=True,exist_ok=True);R.to_csv(OUT/'contrasts.csv',index=False)
    pd.DataFrame(lineage).to_csv(OUT/'qualified_RH.csv',index=False)
    prov={'inputs':manifest,'hm45_dependency_blob':blob,'B':B,'targets':{'fixed_observed_target':'HM45 fixed empirical condition-stratum proportions','reweighted_target_sensitivity':'Condition-stratum proportions vary with shared exponential block weights; distinct target-distribution model, not a calibrated replacement'},'restrictions':['Only row-matched observed RH enters the restricted subset; discrepant imputed PM is unchanged','Observed-RH subset is time-selected; no extrapolation to all years','Single-row and single-block group means remain conditional; reweighting target is not proof of correct uncertainty','No SO2 refit, wind coefficient, source apportionment, manuscript change or publication']}
    (OUT/'provenance.json').write_text(json.dumps(prov,indent=2),encoding='utf-8')
    print(pd.DataFrame(lineage).to_string(index=False));print(R[(R.block_days==7)&(R.outcome=='site_minus_tybee')].to_string(index=False))

def selftest():
    a=qualified([1,2,3,4],[1,2.1,3,4],[True,False,False,True],[True]*4,[80]*4)
    assert a.tolist()==[True,False,False,True]
    w=np.random.default_rng(47).exponential(size=(4000,2));n=np.eye(2)*2;s0=[np.diag([3.,6.]),np.diag([2.,2.])];s1=[np.diag([8.,18.]),np.diag([2.,2.])]
    z=evaluate(w,n,n,s0,s1,np.array([.5,.5]))
    assert np.allclose(z[:,0,0],4.25) and np.std(z[:,1,0])>.5
    assert np.allclose(z[:,:,1],0)
    rows=[dict(ym=str(c),hod=0,mill=0,ucls=1,pg=4,daynum=28*c,storm=bool(g),dry=not bool(g),site=float(1+g*(2+c)),tybee=1.) for c in range(12) for g in [0,1]]
    r=estimate(pd.DataFrame(rows),['site','tybee'],'storm',28,400)
    assert len(r)==6 and np.allclose(r[r.outcome=='site_minus_tybee'].point,7.5)
    assert estimate(pd.DataFrame(rows).query('storm'),['site','tybee'],'storm',7,200).status.iloc[0]=='NO_COMMON_SUPPORT'
    print('PASS: matching observed rows retained despite other imputed mismatch; fixed versus random target distinguished; paired subtraction; no support. Synthetic only.')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--selftest',action='store_true');ap.add_argument('--B',type=int,default=2000);a=ap.parse_args()
    if a.selftest:selftest()
    elif a.B<200:raise ValueError('At least200 draws required')
    else:main(a.B)
