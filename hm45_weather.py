"""HM45: joint block-Bayesian weather contrasts. Run from the CEAR repository.
No downloads, Git operations, compilation or Dropbox writes. Old analyses are untouched.
The block model is conditional, not assumption-free; no causal or validated physical verdict.
"""
from pathlib import Path
import argparse, hashlib, json, sys
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

BASE=Path('met/hm45_weather')
KEYS=['ym','hod','mill','ucls','pg']
SITES=['ogeecheeton','hudson','woodville']

def flag(s):
    v=s.astype(str).str.lower().str.strip().map({'true':True,'false':False,'1':True,'0':False,'1.0':True,'0.0':False})
    return v

def stamp(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return {'path':p.as_posix(),'bytes':p.stat().st_size,'sha256':h.hexdigest()}

def read(p,manifest):
    manifest.append(stamp(p));d=pd.read_csv(p);print(p,list(d.columns),len(d),flush=True);return d

def prepare(h,m):
    h=h.copy();h['time']=pd.to_datetime(h.hour_utc,utc=True,errors='raise')
    if h.time.duplicated().any():raise ValueError('Duplicate receptor hour')
    t=pd.to_datetime(m.hour_utc,utc=True,errors='raise')
    if not t.eq(t.dt.floor('h')).all():raise ValueError('Storm mask not hourly')
    if not {'event_type','cz_name'}.issubset(m):raise ValueError('Expected verified storm-hour-list schema')
    h['storm']=h.time.isin(set(t));loc=h.time.dt.tz_convert('America/New_York')
    h['day']=loc.dt.tz_localize(None).dt.normalize();h['ym']=loc.dt.strftime('%Y-%m');h['hod']=loc.dt.hour
    for c in ['ws_ms','relh','drct','pg_class']:h[c]=pd.to_numeric(h[c],errors='coerce')
    valid=h.ws_ms.ge(0)&h.relh.between(0,100)&h.pg_class.between(1,7)&(h.drct.between(0,360)|h.ws_ms.lt(1))&flag(h.smoke).eq(False)
    dropped=int((~valid).sum());h=h[valid].copy()
    h['fog']=h.relh.ge(95)&h.ws_ms.lt(3)&~h.storm
    h['dry']=~h.storm&~h.fog
    h['mill']=np.where(h.ws_ms.lt(1),-1,(((h.drct-25+180)%360-180).abs()<=30).astype(int))
    h['ucls']=pd.cut(h.ws_ms,[-.001,1,3,5,np.inf],right=False,labels=False)
    h['pg']=h.pg_class.astype(int)
    h['daynum']=(h.day-pd.Timestamp('1970-01-05')).dt.days
    print('weather rows retained',len(h),'excluded',dropped,'storm',int(h.storm.sum()),'fog_proxy',int(h.fog.sum()))
    return h

def estimate(d,outcomes,condition,block_days=7,B=2000,seed=45):
    x=d[d[condition]|d.dry].dropna(subset=KEYS+outcomes).copy()
    x=x[np.isfinite(x[outcomes]).all(axis=1)].copy();x['group']=x[condition].astype(int)
    original=int(x.group.sum());x['cell']=list(map(tuple,x[KEYS].to_numpy()))
    counts=x.groupby(['cell','group']).size().unstack(fill_value=0).reindex(columns=[0,1],fill_value=0)
    cells=counts.index[(counts[0]>0)&(counts[1]>0)];x=x[x.cell.isin(cells)].copy()
    info={'original_condition_hours':original,'retained_condition_hours':int(x.group.sum()),'dry_hours':int((x.group==0).sum()),'cells':len(cells),'block_days':block_days}
    if len(cells)==0:return None,info,pd.DataFrame()
    cmap={c:i for i,c in enumerate(cells)};ci=x.cell.map(cmap).to_numpy()
    block=(x.daynum.to_numpy()//block_days);blocks,bi=np.unique(block,return_inverse=True)
    J=len(cells);K=len(blocks);g=x.group.to_numpy();arr=x[outcomes].to_numpy(float)
    target=counts.loc[cells,1].to_numpy(float);target/=target.sum()
    matrices=[]
    for k in [0,1]:
        use=g==k
        n=csr_matrix((np.ones(use.sum()),(bi[use],ci[use])),shape=(K,J))
        sums=[csr_matrix((arr[use,j],(bi[use],ci[use])),shape=(K,J)) for j in range(arr.shape[1])]
        matrices.append((n,sums))
    def evalw(w):
        means=[]
        for n,sums in matrices:
            denom=np.asarray(w@n)
            means.append(np.stack([((np.asarray(w@a)/denom)*target).sum(axis=1) for a in sums],axis=1))
        return means[1]-means[0]
    point=evalw(np.ones((1,K)))[0]
    rng=np.random.default_rng(seed);draw=[]
    for st in range(0,B,100):draw.append(evalw(rng.exponential(size=(min(100,B-st),K))))
    draws=np.concatenate(draw)
    if len(outcomes)==2:
        point=np.r_[point,point[0]-point[1]];draws=np.c_[draws,draws[:,0]-draws[:,1]]
    info.update(blocks=K,condition_blocks=len(np.unique(block[g==1])),dry_blocks=len(np.unique(block[g==0])),coverage=info['retained_condition_hours']/original if original else 0)
    summary=[]
    for j,label in enumerate(outcomes+(['site_minus_tybee'] if len(outcomes)==2 else [])):
        v=draws[:,j];lo,med,hi=np.quantile(v,[.025,.5,.975])
        status='DEGENERATE_BB_NO_VERDICT' if np.ptp(v)<1e-10 else 'CONDITIONAL_BB_NO_VERDICT'
        if min(info['condition_blocks'],info['dry_blocks'])<8:status='FEW_BLOCKS_NO_VERDICT'
        summary.append(dict(outcome=label,point=float(point[j]),median=float(med),lo95=float(lo),hi95=float(hi),Pr_positive=float(np.mean(v>0)),status=status,**info))
    support=counts.loc[cells].rename(columns={0:'n_dry',1:'n_condition'}).reset_index();support['target_weight']=target
    return pd.DataFrame(summary),info,support

def rh_lineage(h,q):
    needed=['site','hour','pm25','humidity_a','rh_imputed','valid']
    if not set(needed)<=set(q):raise ValueError('Sensor RH schema differs')
    q=q.copy();q['time']=pd.to_datetime(q.hour,utc=True,errors='raise')
    if q.duplicated(['site','time']).any():raise ValueError('Duplicate sensor hour')
    reports=[]
    for s in SITES+['tybee']:
        z=q[q.site==s].set_index('time').reindex(h.time)
        a=pd.to_numeric(z.pm25,errors='coerce').to_numpy();b=pd.to_numeric(h['pm25_'+s],errors='coerce').to_numpy();both=np.isfinite(a)&np.isfinite(b)
        good=bool(both.sum()>0 and np.allclose(a[both],b[both],rtol=1e-6,atol=1e-6))
        observed=flag(z.rh_imputed).eq(False).to_numpy()&flag(z.valid).eq(True).to_numpy()&pd.to_numeric(z.humidity_a,errors='coerce').between(0,100).to_numpy()
        h['observed_'+s]=observed&both if good else False
        reports.append({'site':s,'overlap_hours':int(both.sum()),'pm_lineage_matches':good,'observed_RH_hours':int(h['observed_'+s].sum())})
    return reports

def fit(B):
    manifest=[]
    h=prepare(read(Path('hh_hourly_v2.csv'),manifest),read(Path('met/storm_mask_hourly_v1.csv'),manifest))
    q=read(Path('purpleair/derived_pa_qc_hourly_v2.csv'),manifest);rh=rh_lineage(h,q)
    results=[];supports=[]
    for s in SITES:
        for basis,prefix in [('EPA','pm25_'),('local','pm25loc_')]:
            cols=[prefix+s,prefix+'tybee']
            if not set(cols)<=set(h):continue
            for rhmode in ['all','observed_RH']:
                mask=np.ones(len(h),bool) if rhmode=='all' else (h['observed_'+s]&h.observed_tybee).to_numpy()
                d=h.loc[mask].copy()
                for c in cols:d[c]=pd.to_numeric(d[c],errors='coerce')
                for cond in ['storm','fog']:
                    for days in [7,14,28]:
                        r,info,t=estimate(d,cols,cond,days,B)
                        meta={'site':s,'basis':basis,'RH_subset':rhmode,'condition':cond}
                        if r is None:results.append(pd.DataFrame([{**meta,**info,'status':'NO_COMMON_SUPPORT'}]));continue
                        for k,v in meta.items():r[k]=v;t[k]=v
                        t['block_days']=days;results.append(r);supports.append(t)
    BASE.mkdir(parents=True,exist_ok=True)
    R=pd.concat(results,ignore_index=True);R.to_csv(BASE/'pm_weather.csv',index=False)
    if supports:pd.concat(supports,ignore_index=True).to_csv(BASE/'support.csv',index=False)
    (BASE/'rh_lineage.json').write_text(json.dumps(rh,indent=2),encoding='utf-8')
    provenance={'B':B,'inputs':manifest,'status':'REAL_INPUTS_PROCESSED_CONDITIONAL_BB_NO_PHYSICAL_VERDICT','SO2':'NOT_REFIT: monitor identity and qualifier audit required; old SO2 pooled inference remains qualified','estimand':'Condition-stratum-standardized condition minus dry; fixed empirical condition weights on common support','assumptions':['Calendar blocks treated as exchangeable for BB;7/14/28 day sensitivity is not a coverage proof','Dry and condition within-cell means both reweighted; paired site/Tybee share weights','Sensor correction coefficients fixed; measurement uncertainty not fully propagated','Year-month,local hour,wind-speed class,Turner class,mill sector;calm below1m/s separate','Fog is RH/wind proxy, not observed fog; storm list absence not proof of observed dry conditions']}
    (BASE/'provenance.json').write_text(json.dumps(provenance,indent=2),encoding='utf-8')
    print(R[(R.block_days==7)&(R.RH_subset=='all')].to_string(index=False));print(json.dumps(rh,indent=2))
    return R

def apply():
    p=BASE/'provenance.json'
    if not p.exists():raise ValueError('Run fit first')
    prov=json.loads(p.read_text(encoding='utf-8'))
    for e in prov['inputs']:
        if stamp(Path(e['path']))!=e:raise ValueError('Inputs changed since fit')
    R=pd.read_csv(BASE/'pm_weather.csv');f=Path('hh_preliminary_analysis.tex');raw=f.read_bytes();text=raw.decode('utf-8');nl='\r\n' if b'\r\n' in raw else '\n'
    marker='% HM45_WEATHER_INPUT'
    anchor='\\begin{thebibliography}'
    if marker not in text and text.count(anchor)!=1:raise ValueError('Unique bibliography anchor required; no guessed insertion')
    note='\n## HM45 joint weather comparison\n\nCondition minus dry is standardized to fixed empirical condition-stratum proportions; both groups use shared exponential calendar-block weights. Site and Tybee are paired before subtraction.7/14/28-day sensitivity; no parametric likelihood, source share or validated physical verdict. RH flags are used only when sensor-derived PM matches the wide panel. Fog remains a proxy. SO2 not refit. Source reading: Barkjohn2021 repository excerpt pp1-5, true collocation and daily averaging; Rubin1981 cleaned reading aid, assumptions and empirical support, not a verified original transcription. Local compilation and visual QA are separate.\n'
    paths=[Path('literature')/(k+'_NOTES_v1.md') for k in ['READING','METHOD']]
    if not all(x.exists() for x in paths):raise ValueError('Master notes missing')
    lines=[r'\subsection*{Weather contrasts with a paired reference}',r'\begin{tcolorbox}[breakable,title={Definitions and identification conditions}]',r'Let $C_{s,t}$ and $C_{T,t}$ denote site and Tybee concentrations; $E_{s,t}=C_{s,t}-C_{T,t}$. A change in $E_{s,t}$ does not identify a change in $C_{s,t}$ alone.',r'For common-support stratum $j$, let $q_j=n_{1j}/\sum_k n_{1k}$. The standardized comparison is',r'\[\Delta_s=\sum_jq_j(\mu_{1j,s}-\mu_{0j,s}).\]',r'Strata distinguish year-month, local hour, speed class, stability class and source sector. Winds below $1\,\mathrm{m\,s^{-1}}$ form a separate calm stratum.',r'Normalized exponential weights assign a Dirichlet distribution to observed calendar blocks. Both condition and dry means are re-estimated with identical weights; site and reference concentrations remain paired.',r'The intervals condition on empirical support and fixed sensor corrections. Block exchangeability, missingness and measurement error require further validation. No causal or physical-source verdict follows from exclusion of zero.',r'Fog denotes the humidity-and-wind proxy, not confirmed fog. Earlier pooled sulfur-dioxide comparisons require separate stratum standardization and monitor-identity review.',r'\end{tcolorbox}']
    rows=R[(R.block_days==7)&(R.RH_subset=='all')&(R.basis=='EPA')&(R.outcome=='site_minus_tybee')]
    lines.extend([r'\begin{center}\small',r'\begin{tabular}{llrrr}\toprule',r'Site & Condition & Median & Lower & Upper \\\midrule'])
    for x in rows.itertuples():lines.append(f'{x.site} & {x.condition} & {x.median:.3f} & {x.lo95:.3f} & {x.hi95:.3f} '+r'\\')
    lines.extend([r'\bottomrule\end{tabular}',r'\end{center}',r'Values are site-minus-Tybee changes in $\mu\mathrm{g\,m^{-3}}$ with conditional 95\% block-Bayesian intervals, not validated physical effects. The accompanying data include absolute site and reference changes, common-support counts, longer blocks and correction sensitivities.'])
    (BASE/'weather_results.tex').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    if marker not in text:
        backup=f.with_name(f.name+'.pre_HM45.bak')
        if backup.exists():raise ValueError('Existing backup; inspect before applying')
        backup.write_bytes(raw);f.write_bytes(text.replace(anchor,marker+nl+'\\input{met/hm45_weather/weather_results.tex}'+nl+anchor,1).encode('utf-8'))
    for x in paths:
        if '## HM45 joint weather comparison' not in x.read_text(encoding='utf-8'):
            with x.open('a',encoding='utf-8') as dest:dest.write(note)
    print('Appended manuscript input and both notes; not compiled or published')

def selftest():
    rows=[]
    for week in range(24):
        for cell,p,n0 in [('high',.8,100),('low',.2,900)]:
            for g,n in [(1,100),(0,n0)]:
                for i in range(n):rows.append({'ym':cell,'hod':0,'mill':0,'ucls':0,'pg':4,'daynum':7*week,'storm':bool(g),'dry':not bool(g),'site':float(i<round(n*p)),'tybee':float(i<round(n*p))})
    d=pd.DataFrame(rows);r,info,_=estimate(d,['site','tybee'],'storm',7,200)
    assert np.max(np.abs(r.point))<1e-12 and info['cells']==2
    d['site']=d.tybee+3*d.storm
    r,_,_=estimate(d,['site','tybee'],'storm',7,200)
    assert np.allclose(r.point,[3,0,3])
    for w in range(24):d.loc[(d.daynum==7*w)&d.dry,'site']+=w/10
    r,_,_=estimate(d,['site','tybee'],'storm',7,400)
    assert r.loc[r.outcome=='site_minus_tybee','hi95'].iloc[0]>r.loc[r.outcome=='site_minus_tybee','lo95'].iloc[0]
    e=d[d.storm];r,info,_=estimate(e,['site','tybee'],'storm',7,100);assert r is None
    assert flag(pd.Series(['False','True','unknown'])).iloc[0]==False
    print('PASS: stratum balance, shared reference subtraction, dry-baseline uncertainty, no support, strict flags; synthetic only')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--selftest',action='store_true');ap.add_argument('--apply',action='store_true');ap.add_argument('--B',type=int,default=2000);a=ap.parse_args()
    if a.selftest:selftest()
    elif a.apply:apply()
    else:
        if a.B<200:raise ValueError('B must be at least200')
        fit(a.B)
