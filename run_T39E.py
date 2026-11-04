from pathlib import Path
import argparse, hashlib, importlib.util, json, subprocess, sys
import numpy as np
import pandas as pd
SITES=['hudson','ogeecheeton','tybee','woodville']

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def put(p,text):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists() and p.read_text(encoding='utf-8')!=text:raise RuntimeError('Refusing overwrite: '+str(p))
    p.write_text(text,encoding='utf-8')
def module(p):
    s=importlib.util.spec_from_file_location('T39D',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def common_window(df,anchor=336):
    t=pd.DatetimeIndex(pd.to_datetime(df.hour_utc,utc=True,errors='raise'))
    if t.has_duplicates or t.isna().any() or not (t==t.floor('h')).all():raise ValueError('Invalid hourly timestamps')
    h=t.as_unit('ns').asi8//3600000000000
    lo=((int(h.min())+anchor-1)//anchor)*anchor;hi=((int(h.max())+1)//anchor)*anchor
    if hi<=lo:raise ValueError('No complete fixed window')
    index=pd.to_datetime(np.arange(lo,hi),unit='h',utc=True)
    f=df.copy();f.index=t;f=f.drop(columns='hour_utc').reindex(index);f.insert(0,'hour_utc',index)
    return f.reset_index(drop=True),dict(start_utc=str(index[0]),end_exclusive_utc=str(index[-1]+pd.Timedelta(hours=1)),hours=len(index),anchor_hours=anchor)

def selftest():
    t=pd.date_range('2025-01-03 02:00',periods=5000,freq='h',tz='UTC')
    f=pd.DataFrame(dict(hour_utc=t,x=np.arange(len(t),dtype=float)))
    f=f.drop(index=[1000,1001]);w,info=common_window(f)
    assert len(w)%336==0 and w.x.isna().sum()==2
    for b in [84,168,336]:
        h=pd.DatetimeIndex(w.hour_utc).as_unit('ns').asi8//3600000000000
        assert h[0]%b==0 and (h[-1]+1)%b==0
    micro=f.copy();micro['hour_utc']=micro['hour_utc'].dt.as_unit('us');assert common_window(micro)[1]==info
    g=np.array([.8,1.7,.6]);n=np.array([4.,0.,2.]);wb=g/g.sum()
    q=wb*n/(wb@n);q2=g*n/(g@n);assert np.allclose(q,q2)
    return dict(status='PASS',tests=['nested block endpoints','missing hours preserved','microsecond timestamps','zero-support mass cancellation'])

def run(root,draws):
    root=Path(root).resolve();out=root/'met/T39E';out.mkdir(parents=True,exist_ok=True)
    inv=root/'inventory/inventory_3roots.csv'
    if not inv.exists():inv=root/'inventory_3roots.csv'
    pd.read_csv(inv,low_memory=False)
    previous=root/'met/T39D/posterior.json';P=json.loads(previous.read_text());support=[]
    for r in P['results']:
        if r.get('status')!='CONDITIONAL_BB_COMPUTED':continue
        n=np.array(r['common_hours_per_block'],int)
        assert n.sum()==r['common_hours'] and len(n)==r['n_calendar_blocks']
        support.append(dict(variable=r['variable'],block_hours=r['block_hours'],calendar_blocks=len(n),observed_blocks=int((n>0).sum()),common_hours=int(n.sum()),common_fraction=r['common_fraction'],support_weight_effective_blocks=float(n.sum()**2/(n@n))))
    put(out/'previous_support.csv',pd.DataFrame(support).to_csv(index=False))
    reading=root/'text_lit/graph/dryden2016_shape_ch9_18__HN_shape2_radius_v1.md'
    raw=reading.read_text(encoding='utf-8');marker='9.1.3 Permutation and bootstrap tests.'
    if raw.count(marker)!=1:raise ValueError('Source excerpt anchor changed')
    source=out/'dryden_excerpt.txt';put(source,'=== p.221 ===\n'+raw[raw.index(marker):])
    logs=[]
    for cmd in [[sys.executable,str(root/'met/T39C/hh_reading_graph_seedguard.py'),str(source),'--root',str(out),'--tag','T39E','--seed','bootstrap test;permutation test;exchangeable','--maxdf','1','--top-edges','10000'],[sys.executable,str(root/'hh_reading_radius.py'),str(source),'--root',str(out),'--tag','T39E','--seed','bootstrap test;permutation test;exchangeable','--cover','1']]:
        p=subprocess.run(cmd,capture_output=True,text=True);logs.append(dict(command=cmd,stdout=p.stdout,stderr=p.stderr,returncode=p.returncode))
        if p.returncode:raise RuntimeError(p.stdout+p.stderr)
    put(out/'reading_execution.json',json.dumps(logs,indent=2))
    old=module(root/'run_T39D.py');old.selftest();put(out/'selftest.json',json.dumps(selftest(),indent=2))
    panel=root/'hh_hourly_v2.csv'
    if sha(panel)!=P['panel_sha256']:raise ValueError('Panel differs from T39D; comparison stopped')
    F,window=common_window(pd.read_csv(panel));allcols=[v+'_'+s for v in ['pm25','no2'] for s in SITES]
    if not all(c in F for c in allcols):raise ValueError('Required pollutant columns absent')
    joint=np.isfinite(F[allcols].to_numpy(float)).all(1)
    J=F.copy();J.loc[~joint,allcols]=np.nan
    results=[];saved={}
    for mode,df in [('fixed_window',F),('joint_pollutant_support',J)]:
        for var in ['pm25','no2']:
            for block in [84,168,336]:
                r,d=old.analyze(df,var,block,draws,7);r['mode']=mode
                if mode=='joint_pollutant_support':
                    r.pop('betti_l1_posterior',None);r.pop('Pr_L1_gt_025',None)
                    r['availability_comparison']='Not interpreted: common joint mask makes availability distances zero'
                    if d is not None:d=d.drop(columns='betti_l1_0_2')
                results.append(r)
                if d is not None:
                    saved[(mode,var,block)]=d
                    put(out/f'draws_{mode}_{var}_{block}.csv',d.to_csv(index=False))
                print(mode,var,block,r['status'],r.get('common_hours'),r.get('Pr_reference_isolation'),r.get('Pr_mainland_pool'),flush=True)
    for mode in ['fixed_window','joint_pollutant_support']:
        for var in ['pm25','no2']:
            subset=[r for r in results if r['mode']==mode and r['variable']==var and r['status']=='CONDITIONAL_BB_COMPUTED']
            if subset:assert len({(r['common_hours'],r['first_hour_utc'],r['last_hour_utc']) for r in subset})==1
    contrasts=[]
    for b in [84,168,336]:
        a=saved.get(('joint_pollutant_support','pm25',b));c=saved.get(('joint_pollutant_support','no2',b))
        if a is None or c is None:continue
        assert np.array_equal(a.draw,c.draw)
        d=c.mainland.to_numpy()-a.mainland.to_numpy()
        contrasts.append(dict(block_hours=b,common_joint_hours=int(joint.sum()),Pr_NO2_mainland_scale_gt_PM25=float((d>0).mean()),q05=float(np.quantile(d,.05)),median=float(np.median(d)),q95=float(np.quantile(d,.95)),grade='WITHHELD_BLOCK_EXCHANGEABILITY_UNASSESSED'))
    put(out/'posterior.json',json.dumps(dict(window=window,panel_sha256=sha(panel),previous_posterior_sha256=sha(previous),joint_hours=int(joint.sum()),results=results,paired_contrasts=contrasts,canonical_tex_changed=False),indent=2))
    summary=pd.DataFrame([{k:r.get(k) for k in ['mode','variable','block_hours','status','common_hours','Pr_reference_isolation','Pr_mainland_pool']} for r in results]);put(out/'summary.csv',summary.to_csv(index=False))
    tex=r'\begin{signpost}{Observation support and conditional topology}'+'\n'+r'\textbf{Rule.} Every block-length comparison uses identical calendar endpoints. Cross-pollutant contrasts additionally use identical observed hours and synchronized block weights.\\'+'\n'+r'\textbf{Objects.} \(\Delta^{(b)}=\tau_{M,\mathrm{NO}_2}^{(b)}-\tau_{M,\mathrm{PM}_{2.5}}^{(b)}\).\\'+'\n'
    for c in contrasts:tex+=str(c['block_hours'])+' hours: '+r'\(\Pr(\Delta>0\mid\mathcal D,\mathcal M)='+format(c['Pr_NO2_mainland_scale_gt_PM25'],'.3f')+r'\)'+'; interval ['+format(c['q05'],'.4f')+', '+format(c['q95'],'.4f')+r'].\\'+'\n'
    if not contrasts:tex+='No admissible matched-support contrast was computed.\\\n'
    tex+=r'\textbf{Judgement.} These conditional probabilities describe rank-based connectivity on observed support. Neither annual representativeness nor freight attribution follows. Inferential grades remain withheld pending assessment of the block model.'+'\n'+r'\end{signpost}'+'\n'
    put(root/'tex_staged/T39E_support_contrast.tex',tex)
    reading_note='# T39E source examination\nPrivate research history.\nExamined Dryden-Mardia page-221 excerpt recovered from text_lit/graph/dryden2016_shape_ch9_18__HN_shape2_radius_v1.md; this is a repository quotation, not an independent full-book verification. Graph and radius executed on the extracted paragraph. Source SHA256 '+sha(reading)+'.\nCorrection to HN-R10: fewer assumptions for a between-group bootstrap test does not justify exchangeability or stationarity across calendar blocks. The quoted paragraph does not establish the admissibility of CEAR seven-day Bayesian-bootstrap intervals. Prior notes preserved; this correction is additive.\n'
    method_note='# T39E support-controlled comparison\nPrivate research history.\nT39D block-length runs changed calendar endpoints and observation counts. T39E first trims to a common 336-hour-aligned window, reindexes missing calendar hours, and verifies identical support across block lengths. It retains both per-pollutant four-site support and joint eight-column support.\nPaired joint-support contrasts use identical blocks, random seed and complete-case mask; differences are computed draw by draw. No separate-draw subtraction or normal approximation. Joint-mask availability distances are zero, so joint-support Betti-to-availability comparisons are omitted from interpretation.\nZero-observation blocks do not constitute independent pollution evidence. With gamma weights G_b and observed counts n_b, conditional block mass is G_b*n_b/sum(G_c*n_c); n_b=0 contributes nothing. Support-weight effective block count is not a time-series effective sample size.\nOriginal data, T39D code and historical outputs unchanged. New source notes, analytical outputs, staged TeX and inventory delta generated. Block exchangeability remains unassessed; no canonical TeX integration or compilation.\n'
    put(root/'literature/READING_NOTES_v1_add_T39E.md',reading_note);put(root/'literature/METHOD_NOTES_v1_add_T39E.md',method_note)
    files=[p for p in out.rglob('*') if p.is_file() and '__pycache__' not in p.parts]+[root/'tex_staged/T39E_support_contrast.tex',root/'literature/READING_NOTES_v1_add_T39E.md',root/'literature/METHOD_NOTES_v1_add_T39E.md']
    put(root/'inventory/inventory_delta_T39E.csv',pd.DataFrame([dict(path=str(p.relative_to(root)),bytes=p.stat().st_size,sha256=sha(p)) for p in files]).to_csv(index=False))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--root',default='.');ap.add_argument('--selftest',action='store_true');ap.add_argument('--draws',type=int,default=400);a=ap.parse_args()
    if a.selftest:print(json.dumps(selftest(),indent=2))
    else:
        if a.draws<2:raise ValueError('At least two draws required')
        run(a.root,a.draws)
