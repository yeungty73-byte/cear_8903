from pathlib import Path
import argparse,hashlib,importlib.util,json,subprocess,sys,shutil,re
import numpy as np
import pandas as pd
SITES=['hudson','ogeecheeton','tybee','woodville']
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def put(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists() and p.read_text(encoding='utf-8')!=s:raise RuntimeError('Refusing overwrite: '+str(p))
    p.write_text(s,encoding='utf-8')
def module(p,n):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def masks(F):
    t=pd.DatetimeIndex(pd.to_datetime(F.hour_utc,utc=True));local=t.tz_convert('America/New_York')
    p=np.isfinite(F[['pm25_'+s for s in SITES]].to_numpy(float)).all(1)
    n=np.isfinite(F[['no2_'+s for s in SITES]].to_numpy(float))
    joint=p & n.all(1);dates=local.normalize()
    M={'pm_all':p,'pm_joint_dates':p & dates.isin(dates[joint]),'pm_no2_any':p & n.any(1),'pm_no2_all':joint}
    if 'solar_elev' in F:
        x=pd.to_numeric(F.solar_elev,errors='coerce').to_numpy();M['pm_solar_positive']=p & np.isfinite(x) & (x>0)
    return M,local

def selftest():
    t=pd.date_range('2025-11-02 00:00',periods=48,freq='h',tz='UTC')
    F=pd.DataFrame({'hour_utc':t,'solar_elev':np.tile(np.r_[np.full(12,-1),np.ones(12)],2)})
    for v in ['pm25','no2']:
        for s in SITES:F[v+'_'+s]=1. if v=='pm25' else np.nan
    F.loc[10,'no2_hudson']=1.
    for s in SITES:F.loc[15,'no2_'+s]=1.
    M,local=masks(F)
    assert M['pm_no2_all'].sum()==1 and M['pm_no2_any'].sum()==2
    assert np.all(~M['pm_no2_all']|M['pm_no2_any']) and np.all(~M['pm_no2_any']|M['pm_all'])
    assert M['pm_joint_dates'].sum()>1 and (local.normalize()[M['pm_joint_dates']]==local.normalize()[15]).all()
    assert M['pm_solar_positive'].sum()==24
    return dict(status='PASS',tests=['any versus all availability','nested masks','local-date mask across DST','solar threshold'])

def run(root,draws,compile_pdf):
    root=Path(root).resolve();out=root/'met/T39F';out.mkdir(parents=True,exist_ok=True)
    inv=root/'inventory/inventory_3roots.csv'
    if not inv.exists():inv=root/'inventory_3roots.csv'
    pd.read_csv(inv,low_memory=False)
    sampler=module(root/'run_T39D.py','sampler');support=module(root/'run_T39E.py','support')
    sampler.selftest();support.selftest();put(out/'selftest.json',json.dumps(selftest(),indent=2))
    panel=root/'hh_hourly_v2.csv';previous=root/'met/T39E/posterior.json';P=json.loads(previous.read_text())
    if sha(panel)!=P['panel_sha256']:raise ValueError('Panel changed since T39E')
    F,window=support.common_window(pd.read_csv(panel));M,local=masks(F)
    if int(M['pm_no2_all'].sum())!=P['joint_hours']:raise ValueError('Joint-support reproduction failed')
    source=root/'text_lit/repo/literature/2023 Assessing air pollution exposure misclassification using high-resolution PM2.5 concentration model and human mobility data.txt'
    logs=[]
    for cmd in [[sys.executable,str(root/'met/T39C/hh_reading_graph_seedguard.py'),str(source),'--root',str(out),'--tag','T39F','--seed','temporal aggregation;hourly;dynamic exposure','--maxdf','1','--top-edges','10000'],[sys.executable,str(root/'hh_reading_radius.py'),str(source),'--root',str(out),'--tag','T39F','--seed','temporal aggregation;hourly;dynamic exposure','--cover','1']]:
        p=subprocess.run(cmd,capture_output=True,text=True);logs.append(dict(command=cmd,stdout=p.stdout,stderr=p.stderr,returncode=p.returncode))
        if p.returncode:raise RuntimeError(p.stdout+p.stderr)
    put(out/'reading_execution.json',json.dumps(logs,indent=2))
    composition=[];weather=[];results=[]
    for label,mask in M.items():
        for dim,values in [('local_hour',local.hour),('local_month',local.strftime('%Y-%m')),('local_date',local.strftime('%Y-%m-%d'))]:
            counts=pd.Series(np.asarray(values)[mask]).value_counts().sort_index()
            for cell,n in counts.items():composition.append(dict(mask=label,dimension=dim,cell=str(cell),hours=int(n)))
        for c in ['ws_ms','solar_elev','relh','tmpf']:
            if c not in F:continue
            x=pd.to_numeric(F.loc[mask,c],errors='coerce').dropna()
            weather.append(dict(mask=label,variable=c,n=len(x),median=float(x.median()) if len(x) else None,q05=float(x.quantile(.05)) if len(x) else None,q95=float(x.quantile(.95)) if len(x) else None))
        G=F.copy();G.loc[~mask,['pm25_'+s for s in SITES]]=np.nan
        for block in [84,168]:
            r,d=sampler.analyze(G,'pm25',block,draws,7);r['mask']=label
            r.pop('betti_l1_posterior',None);r.pop('Pr_L1_gt_025',None)
            r['availability_comparison']='Not interpreted after imposing a common mask'
            if d is not None:
                d=d.drop(columns='betti_l1_0_2');d['isolation_margin']=d.reference_attachment-d.mainland
                r['isolation_margin']={k:float(d.isolation_margin.quantile(q)) for k,q in [('q05',.05),('median',.5),('q95',.95)]}
                put(out/f'draws_{label}_{block}.csv',d.to_csv(index=False))
            results.append(r);print(label,block,r['status'],r.get('common_hours'),r.get('Pr_reference_isolation'),flush=True)
    put(out/'composition.csv',pd.DataFrame(composition).to_csv(index=False));put(out/'weather.csv',pd.DataFrame(weather).to_csv(index=False))
    put(out/'selection_posterior.json',json.dumps(dict(window=window,panel_sha256=sha(panel),results=results,interpretation='Conditional descriptive selection contrasts, not causal decomposition'),indent=2))
    tex=r'\section*{Observation-conditioned pollutant geometry}\label{sec:observation_geometry}'+'\n'
    tex+=r'\begin{signpost}{Matched observations}'+'\n'+r'\textbf{Object.} The matched sample contains 256 hours, compared with 5712 PM$_{2.5}$ hours and 2242 NO$_2$ hours on their separate supports.\\'+'\n'
    tex+=r'\textbf{Rule.} \(\Delta=\tau_{M,\mathrm{NO}_2}-\tau_{M,\mathrm{PM}_{2.5}}\) compares connectivity thresholds, not pollutant concentrations or personal exposure.\\'+'\n'
    for c in P.get('paired_contrasts',[]):
        tex+=str(c['block_hours'])+'-hour blocks: '+r'\(\widehat{\Pr}(\Delta>0\mid\mathcal D,\mathcal M)='+format(c['Pr_NO2_mainland_scale_gt_PM25'],'.3f')+r'\), conditional 90\% interval ['+format(c['q05'],'.4f')+', '+format(c['q95'],'.4f')+r'].\\'+'\n'
    tex+=r'\textbf{Judgement.} On matched support, the conditional connectivity contrast is positive in the sampled draws. Population and source-attribution claims require additional assumptions.'+'\n'+r'\end{signpost}'+'\n'
    tex+=r'\begin{signpost}{Observation-selection diagnostics}'+'\n'+r'\textbf{Rule.} Daylight, shared dates, any-site NO$_2$ availability, and all-site NO$_2$ availability define separate observational restrictions; their contrasts do not identify a causal selection mechanism.\\'+'\n'
    for r in results:
        label=r['mask'].replace('_',r'\_')
        if r['status']=='CONDITIONAL_BB_COMPUTED':tex+=label+', '+str(r['block_hours'])+' hours, '+str(r['common_hours'])+' observations: '+r'\(\widehat{\Pr}(\tau_r>\tau_M)='+format(r['Pr_reference_isolation'],'.3f')+r'\).\\'+'\n'
        else:tex+=label+', '+str(r['block_hours'])+' hours: insufficient admissible observations.'+r'\\'+'\n'
    tex+=r'\textbf{Judgement.} These probabilities remain conditional on observation support and the block model. Block exchangeability is unverified; inferential grades remain withheld.'+'\n'+r'\end{signpost}'+'\n'
    tex+=r'\paragraph{Exposure distinction.} Hourly concentration geometry is not activity-weighted personal exposure. Lu (2023), \emph{Assessing air pollution exposure misclassification using high-resolution PM$_{2.5}$ concentration model and human mobility data}, \emph{Air Quality, Atmosphere \& Health}, 16, 2225--2238, distinguishes residence-based and mobility-based exposure. DOI: 10.1007/s11869-023-01404-2.'+'\n'
    if int(M['pm_all'].sum())!=5712 or int(np.isfinite(F[['no2_'+s for s in SITES]].to_numpy()).all(1).sum())!=2242:raise ValueError('Published support numbers changed; review TeX before publication')
    put(root/'tex_staged/T39F_observation_geometry.tex',tex)
    build=out/'build';build.mkdir(exist_ok=True)
    doc=r'\documentclass[11pt]{article}\usepackage[margin=20mm]{geometry}\usepackage{amsmath,amssymb}\newenvironment{signpost}[1]{\par\medskip\noindent\textbf{#1}\par\smallskip}{\par\medskip}\begin{document}'+'\n'+tex+'\n'+r'\end{document}'
    hygiene=module(root/'hh_tex_hygiene.py','hygiene')
    clean,edits,labels,guide,residual=hygiene.run(doc)
    put(build/'hygiene.json',json.dumps(dict(edits=edits,labels=labels,guide=guide,residual=residual),indent=2))
    if residual:raise RuntimeError('Hygiene residuals: review required')
    put(build/'T39F_review.tex',clean)
    status=dict(compiled=False,visual_QA=False,canonical_tex_changed=False)
    if compile_pdf:
        engine=shutil.which('xelatex')
        if engine:
            for k in [1,2]:
                p=subprocess.run([engine,'-interaction=nonstopmode','-halt-on-error','T39F_review.tex'],cwd=build,capture_output=True,text=True)
                put(build/f'compile_{k}.txt',p.stdout+p.stderr)
                if p.returncode:raise RuntimeError('Compile failed: inspect build logs')
            log=(build/'T39F_review.log').read_text(encoding='utf-8',errors='replace')
            warnings=[x for x in log.splitlines() if re.search(r'Warning|Overfull|Underfull',x)]
            put(build/'warning_context.md',hygiene.warn_context(clean,str(build/'T39F_review.log')))
            status.update(compiled=True,warnings=warnings,warnings_reviewed=False if warnings else True)
        else:status['compile_status']='SKIPPED_XELATEX_NOT_FOUND'
    put(out/'build_status.json',json.dumps(status,indent=2))
    reading='# T39F source examination\nPrivate research history.\nLu, Y. (2023). Assessing air pollution exposure misclassification using high-resolution PM2.5 concentration model and human mobility data. Air Quality, Atmosphere & Health, 16, 2225-2238. DOI 10.1007/s11869-023-01404-2. Source SHA256 '+sha(source)+'.\nGraph and radius executed on repository text. The source models hourly concentrations and simulated mobility; shortest paths and within-hour constancy are assumptions. Its exposure distinction motivates reporting observation support separately from personal exposure. CEAR does not infer health impacts or personal dose from the present correlation filtration. Native selected passages were typographically normalized; local execution uses the repository text.\n'
    method='# T39F selection diagnostics\nPrivate research history.\nT39E matched 256 hours retain about 4.48% of PM2.5 support and 11.42% of NO2 support. T39F retains the fixed calendar window and published sampler, and varies observational masks: all PM hours, positive solar elevation, dates represented in joint support, any-site NO2 availability, and all-site NO2 availability. Common guards remain unchanged.\nNo masks selected to maximize a posterior probability. All planned masks and failures are reported. Solar elevation >0 is a proxy for daylight, not a satellite quality criterion. Availability contrasts are observational selection diagnostics, not causal decompositions. Climate, season, time-of-day and retrieval screening remain possible explanations.\nGenerated TeX summarizes prior matched contrasts and current diagnostic probabilities. Standalone review build uses hh_tex_hygiene.py before compilation. Build status and warnings are explicit. Canonical manuscript unchanged. No visual-QA claim.\n'
    put(root/'literature/READING_NOTES_v1_add_T39F.md',reading);put(root/'literature/METHOD_NOTES_v1_add_T39F.md',method)
    files=[p for p in out.rglob('*') if p.is_file() and '__pycache__' not in p.parts]+[root/'tex_staged/T39F_observation_geometry.tex',root/'literature/READING_NOTES_v1_add_T39F.md',root/'literature/METHOD_NOTES_v1_add_T39F.md']
    put(root/'inventory/inventory_delta_T39F.csv',pd.DataFrame([dict(path=str(p.relative_to(root)),bytes=p.stat().st_size,sha256=sha(p)) for p in files]).to_csv(index=False))
    print('BUILD_STATUS',json.dumps(status),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--selftest',action='store_true');p.add_argument('--draws',type=int,default=400);p.add_argument('--compile',action='store_true');a=p.parse_args()
    if a.selftest:print(json.dumps(selftest(),indent=2))
    else:
        if a.draws<2:raise ValueError('At least two draws required')
        run(a.root,a.draws,a.compile)
