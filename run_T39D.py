from pathlib import Path
import argparse, hashlib, importlib.util, json, subprocess, sys
import numpy as np
import pandas as pd
SITES=['hudson','ogeecheeton','tybee','woodville']

def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()

def mst(D):
    p=list(range(len(D)));out=[]
    def find(i):
        while p[i]!=i:i=p[i]
        return i
    for d,i,j in sorted((float(D[i,j]),i,j) for i in range(len(D)) for j in range(i+1,len(D))):
        a,b=find(i),find(j)
        if a!=b:p[a]=b;out.append(d)
    return out

def events(D):
    if not np.isfinite(D).all():raise ValueError('Invalid distances')
    ids=[0,1,3];m=max(mst(D[np.ix_(ids,ids)]));r=float(D[2,ids].min())
    return m,r,float(r>m+1e-12),float(m<.30)

def l1(A,B,upper=2.):
    a=np.array(mst(A));b=np.array(mst(B));x=np.unique(np.r_[0,upper,a[(a>0)&(a<upper)],b[(b>0)&(b<upper)]])
    mid=(x[:-1]+x[1:])/2
    return float(np.dot(np.diff(x),np.abs((a[:,None]>mid).sum(0)-(b[:,None]>mid).sum(0))))

def rank_plan(Y):
    plans=[]
    for y in Y.T:
        order=np.argsort(y,kind='stable');v=y[order]
        starts=np.r_[0,np.flatnonzero(v[1:]!=v[:-1])+1]
        counts=np.diff(np.r_[starts,len(v)])
        plans.append((order,starts,counts))
    return plans

def distance(plans,w):
    w=np.asarray(w,float);w=w/w.sum();U=np.empty((len(w),len(plans)))
    for j,(order,starts,counts) in enumerate(plans):
        group=np.add.reduceat(w[order],starts)
        mid=np.cumsum(group)-group/2
        U[order,j]=np.repeat(mid,counts)
    U-=w@U
    cov=U.T@(w[:,None]*U);sd=np.sqrt(np.diag(cov))
    if (sd<1e-12).any():raise ValueError('Degenerate weighted marginal')
    R=cov/np.outer(sd,sd);D=1-np.clip(R,-1,1);np.fill_diagonal(D,0)
    return D,float(np.linalg.eigvalsh(R).min())

def analyze(df,var,block,draws,seed):
    cols=[var+'_'+s for s in SITES]
    missing=[c for c in cols if c not in df]
    if missing:return {'variable':var,'block_hours':block,'status':'MISSING_COLUMNS','columns':missing},None
    t=pd.DatetimeIndex(pd.to_datetime(df.hour_utc,utc=True,errors='raise'))
    if t.has_duplicates or t.isna().any() or not (t==t.floor('h')).all():raise ValueError('Timestamp duplicates, nulls or nonhourly values')
    hours=t.as_unit('ns').asi8//3600000000000
    lo=((int(hours.min())+block-1)//block)*block
    hi=((int(hours.max())+1)//block)*block
    grid=np.arange(lo,hi,dtype=np.int64)
    if len(grid)<block*10:return {'variable':var,'block_hours':block,'status':'TOO_FEW_CALENDAR_BLOCKS'},None
    F=df[cols].copy();F.index=hours;Y=F.reindex(grid).to_numpy(dtype=float)
    if np.isinf(Y).any():raise ValueError('Infinite observations')
    M=np.isfinite(Y);common=M.all(1);nb=len(grid)//block;bi=np.arange(len(grid))//block
    counts=np.bincount(bi[common],minlength=nb)
    summary=dict(variable=var,block_hours=block,n_calendar_blocks=nb,n_observed_blocks=int((counts>0).sum()),common_hours=int(common.sum()),calendar_hours=len(grid),common_fraction=float(common.mean()),dropped_boundary_rows=int(((hours<lo)|(hours>=hi)).sum()),first_hour_utc=str(pd.to_datetime(lo,unit='h',utc=True)),last_hour_utc=str(pd.to_datetime(hi-1,unit='h',utc=True)),common_hours_per_block=counts.tolist())
    if common.sum()<200 or (counts>0).sum()<10:return dict(summary,status='TOO_THIN'),None
    Z=Y[common]
    if np.any(np.ptp(Z,axis=0)==0):return dict(summary,status='CONSTANT_MARGINAL'),None
    A=np.zeros((4,4))
    for i in range(4):
        for j in range(i+1,4):
            u=(M[:,i]|M[:,j]).sum();A[i,j]=A[j,i]=1-(M[:,i]&M[:,j]).sum()/u
    plan=rank_plan(Z);D,_=distance(plan,np.ones(len(Z)))
    rng=np.random.default_rng(seed);samples=[]
    for k in range(draws):
        wb=rng.dirichlet(np.ones(nb));w=wb[bi[common]]/block
        Db,eig=distance(plan,w);m,r,last,pool=events(Db)
        samples.append((k,m,r,last,pool,l1(A,Db),eig))
    samples=pd.DataFrame(samples,columns=['draw','mainland','reference_attachment','reference_isolation','mainland_pool','betti_l1_0_2','minimum_eigenvalue'])
    def interval(c):return {q:float(samples[c].quantile(p)) for q,p in [('q05',.05),('median',.5),('q95',.95)]}
    summary.update(status='CONDITIONAL_BB_COMPUTED',draws=draws,seed=seed,observed_mainland=events(D)[0],observed_reference_attachment=events(D)[1],Pr_reference_isolation=float(samples.reference_isolation.mean()),Pr_mainland_pool=float(samples.mainland_pool.mean()),mainland_posterior=interval('mainland'),reference_posterior=interval('reference_attachment'),betti_l1_posterior=interval('betti_l1_0_2'),Pr_L1_gt_025=float((samples.betti_l1_0_2>.25).mean()),grade='WITHHELD_BLOCK_EXCHANGEABILITY_UNASSESSED',estimand='Weighted mid-distribution correlation conditional on four-site observation; equal-mass complete UTC calendar blocks before observation conditioning; fixed availability comparator')
    return summary,samples

def selftest():
    rng=np.random.default_rng(24);n=168*12+13;t=pd.date_range('2025-01-02',periods=n,freq='h',tz='UTC');z=rng.normal(size=n)
    Y=np.column_stack([z+rng.normal(0,.12,n),z+rng.normal(0,.15,n),rng.normal(size=n),z+rng.normal(0,.1,n)])
    Y=np.round(Y,1);P=rank_plan(Y)
    D,e=distance(P,np.ones(n));expected=1-pd.DataFrame(Y).corr(method='spearman').values
    assert np.allclose(D,expected,atol=1e-12)
    p=rng.permutation(n);w=rng.random(n);assert np.allclose(distance(P,w)[0],distance(rank_plan(Y[p]),w[p])[0])
    C=np.array([[0,.1,.8,.85],[.1,0,.9,.95],[.8,.9,0,.2],[.85,.95,.2,0]])
    C=C[np.ix_([1,2,0,3],[1,2,0,3])];assert events(C)[2:]==(0.,0.)
    df=pd.DataFrame(Y,columns=['pm25_'+s for s in SITES]);df['hour_utc']=t
    df.loc[100:109,'pm25_hudson']=np.nan
    report,samples=analyze(df,'pm25',168,40,7)
    assert report['status']=='CONDITIONAL_BB_COMPUTED' and report['Pr_reference_isolation']==1. and report['Pr_mainland_pool']==1.
    assert samples.minimum_eigenvalue.min()>-1e-10
    micro=df.copy();micro['hour_utc']=micro['hour_utc'].dt.as_unit('us');assert analyze(micro,'pm25',168,2,7)[0]['calendar_hours']==report['calendar_hours']
    constant=df.copy();constant['pm25_tybee']=1;assert analyze(constant,'pm25',168,2,7)[0]['status']=='CONSTANT_MARGINAL'
    duplicate=pd.concat([df,df.iloc[:1]])
    try:analyze(duplicate,'pm25',168,2,7);raise AssertionError('duplicate accepted')
    except ValueError:pass
    return dict(status='PASS',tests=['uniform weights recover tied Spearman','row permutation invariance','component counterexample','synthetic posterior ordering','PSD draws','constant marginal guard','duplicate timestamp guard'],synthetic_summary=report)

def write_new(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists() and p.read_text(encoding='utf-8')!=s:raise RuntimeError('Refusing overwrite: '+str(p))
    p.write_text(s,encoding='utf-8')

def run(root,draws,blocks):
    root=Path(root).resolve();out=root/'met/T39D';out.mkdir(parents=True,exist_ok=True)
    inv=root/'inventory/inventory_3roots.csv'
    if not inv.exists():inv=root/'inventory_3roots.csv'
    pd.read_csv(inv,low_memory=False)
    source=root/'text_lit/repo/literature/1981-Bayesian-bootstrap_searchable_v1.txt'
    graph=root/'met/T39C/hh_reading_graph_seedguard.py';radius=root/'hh_reading_radius.py'
    logs=[]
    for cmd in [[sys.executable,str(graph),str(source),'--root',str(out),'--tag','T39D','--seed','posterior;probabilities;model','--maxdf','1','--top-edges','10000'],[sys.executable,str(radius),str(source),'--root',str(out),'--tag','T39D','--seed','posterior;probabilities;model','--cover','1']]:
        p=subprocess.run(cmd,capture_output=True,text=True);logs.append(dict(command=cmd,stdout=p.stdout,stderr=p.stderr,returncode=p.returncode))
        if p.returncode:raise RuntimeError(p.stdout+p.stderr)
    write_new(out/'reading_execution.json',json.dumps(logs,indent=2))
    tests=selftest();write_new(out/'selftest.json',json.dumps(tests,indent=2))
    panel=root/'hh_hourly_v2.csv';df=pd.read_csv(panel);results=[]
    for var in ['pm25','no2']:
        for block in blocks:
            r,s=analyze(df,var,block,draws,7);results.append(r)
            if s is not None:write_new(out/f'draws_{var}_{block}.csv',s.to_csv(index=False))
            print(var,block,r['status'],r.get('common_hours'),r.get('Pr_reference_isolation'),r.get('Pr_mainland_pool'),flush=True)
    write_new(out/'posterior.json',json.dumps(dict(panel_sha256=sha(panel),results=results,canonical_tex_changed=False),indent=2))
    rows=[]
    for r in results:
        if r['status']=='CONDITIONAL_BB_COMPUTED':rows.append(r['variable']+' & '+str(r['block_hours'])+' & '+format(r['Pr_reference_isolation'],'.3f')+' & '+format(r['Pr_mainland_pool'],'.3f')+r' \\')
    tex=r'\begin{signpost}{Conditional block-weighted topology}'+ '\n'+r'\textbf{Objects.} Complete calendar blocks; four-site observed hours; weighted mid-distribution ranks.\\'+'\n'+r'\textbf{Events.} \(\tau_r>\tau_M\), \(\tau_M<0.30\); the mainland graph excludes Tybee.\\'+'\n'+r'\begin{tabular}{lrrr}Pollutant & Block hours & Isolation probability & Pool probability\\'+'\n'+'\n'.join(rows)+'\n'+r'\end{tabular}\\'+'\n'+r'\textbf{Judgement.} Probabilities are conditional on the block model and observed support. Inferential grades remain withheld pending assessment of block exchangeability; no source attribution follows.'+'\n'+r'\end{signpost}'+'\n'
    write_new(root/'tex_staged/T39D_conditional_posterior.tex',tex)
    reading='# T39D source examination\nPrivate research history.\nRubin (1981), The Bayesian bootstrap: original repository OCR processed with seedguard graph and radius; source SHA256 '+sha(source)+'.\nModel-based probabilities are attached to empirical atoms. Here the atoms are complete calendar blocks; this is an explicit modeling extension, not proof that weeks are independent or exchangeable. OCR quality limits verbatim quotation.\n'
    method='# T39D conditional posterior\nPrivate research history.\nNew estimator beside the old: common four-site support per pollutant, weighted mid-distribution ranks recalculated for every draw, UTC epoch-aligned complete blocks, fixed availability comparator, exact Betti integral on [0,2]. Block lengths 84,168,336 hours unless explicitly overridden. Partial boundary blocks excluded; internal missing hours remain on the calendar grid.\nMinimum 200 common hours and 10 blocks with common observations. Constant marginals, duplicate timestamps and infinite values stop computation. Dirichlet block mass is spread over its calendar hours, then conditioned on complete-case observation. Zero-observation blocks and counts are retained in diagnostics.\nReference event uses first attachment versus induced-mainland MST maximum. Pool threshold .30 and area threshold .25 retain exploratory thresholds from prior work. The longer area domain and common-support estimator prevent direct substitution for earlier outputs.\nPosterior grades withheld until exchangeability and seasonal support are justified. Block-length sensitivity is a diagnostic, not a proof. No canonical TeX integration or compilation.\n'
    write_new(root/'literature/READING_NOTES_v1_add_T39D.md',reading);write_new(root/'literature/METHOD_NOTES_v1_add_T39D.md',method)
    files=[p for p in out.rglob('*') if p.is_file() and '__pycache__' not in p.parts]+[root/'tex_staged/T39D_conditional_posterior.tex',root/'literature/READING_NOTES_v1_add_T39D.md',root/'literature/METHOD_NOTES_v1_add_T39D.md']
    delta=pd.DataFrame([dict(path=str(p.relative_to(root)),bytes=p.stat().st_size,sha256=sha(p)) for p in files])
    write_new(root/'inventory/inventory_delta_T39D.csv',delta.to_csv(index=False))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--root',default='.');ap.add_argument('--selftest',action='store_true');ap.add_argument('--draws',type=int,default=400);ap.add_argument('--blocks',default='84,168,336');a=ap.parse_args()
    if a.selftest:print(json.dumps(selftest(),indent=2))
    else:
        if a.draws<2:raise ValueError('At least two draws required')
        blocks=[int(x) for x in a.blocks.split(',')]
        if any(b<=0 for b in blocks):raise ValueError('Positive block lengths required')
        run(a.root,a.draws,blocks)
