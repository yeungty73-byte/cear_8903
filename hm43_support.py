from pathlib import Path
import hashlib, json, zipfile
import pandas as pd
import numpy as np

OUT=Path('met/hm43_support')
BLOB='f0384fc83d0d5ad0075e68e9aea22ddff92270cb'

def analyse(d):
    d=d.copy();d['GEOID']=d.GEOID.astype(str)
    if not d.GEOID.str.fullmatch(r'13[0-9]{13}').all():raise ValueError('Invalid Georgia block ID')
    for c in ['total','PHOLC','no2','pm25']:d[c]=pd.to_numeric(d[c],errors='coerce')
    if not np.isfinite(d.loc[d.grade.isin(['A','B','C','D']),['total','PHOLC']]).all().all():raise ValueError('Missing population weights')
    if ((d.total<0)|(d.PHOLC<0)|(d.PHOLC>1+1e-8)).any():raise ValueError('Invalid population weights')
    if (d.groupby('GEOID').PHOLC.sum()>1+1e-6).any():raise ValueError('Population overallocated')
    for c in ['total','no2','pm25']:
        if (d.groupby('GEOID')[c].nunique(dropna=False)>1).any():raise ValueError('Conflicting block values')
    d['weight']=d.total*d.PHOLC;d['tract']=d.GEOID.str[:11]
    rng=np.random.default_rng(43);summaries=[];influence=[];stats=[]
    for pol in ['no2','pm25']:
        x=d[d.grade.isin(['A','B','C','D'])&(d.weight>0)&np.isfinite(d[pol])&(d[pol]>=0)].copy();x['weighted_concentration']=x.weight*x[pol]
        table=x.groupby(['tract','grade']).agg(population=('weight','sum'),weighted_concentration=('weighted_concentration','sum'),blocks=('GEOID','nunique')).reset_index();table['pollutant']=pol;stats.extend(table.to_dict('records'))
        for unit in ['block','tract']:
            x['cluster']=x.GEOID if unit=='block' else x.tract
            den=x.pivot_table(index='cluster',columns='grade',values='weight',aggfunc='sum',fill_value=0).reindex(columns=['A','B','C','D'],fill_value=0)
            num=x.pivot_table(index='cluster',columns='grade',values='weighted_concentration',aggfunc='sum',fill_value=0).reindex(index=den.index,columns=['A','B','C','D'],fill_value=0)
            a=den.to_numpy();b=num.to_numpy();total_a=a.sum(0);total_b=b.sum(0);draws={k:[] for k in ['A','B','C','AB']}
            for _ in range(32):
                w=rng.gamma(1,size=(125,len(a)));wa=w@a;wb=w@b
                for k,inds in [('A',[0]),('B',[1]),('C',[2]),('AB',[0,1])]:
                    if total_a[3]<=0 or total_a[inds].sum()<=0:continue
                    v=wb[:,3]/wa[:,3]-wb[:,inds].sum(1)/wa[:,inds].sum(1);draws[k].extend(v)
            for k,inds in [('A',[0]),('B',[1]),('C',[2]),('AB',[0,1])]:
                if not draws[k]:continue
                v=np.asarray(draws[k]);zero=np.max(np.abs(v))<1e-12
                if zero:v=np.zeros_like(v)
                lo,md,hi=np.quantile(v,[.025,.5,.975]);pr=float(np.mean(v>0));nd=int((a[:,3]>0).sum());nc=int((a[:,inds].sum(1)>0).sum())
                exact=total_b[3]/total_a[3]-total_b[inds].sum()/total_a[inds].sum()
                summaries.append(dict(pollutant=pol,unit=unit,contrast='D-'+k,n_D=nd,n_comparator=nc,unique_clusters_union=int(((a[:,3]>0)|(a[:,inds].sum(1)>0)).sum()),finite_difference=exact,median=md,lo95=lo,hi95=hi,pr_positive=pr,status='TOO_THIN' if min(nd,nc)<8 else 'CONDITIONAL_SPATIAL_REWEIGHTING',sign='NO_VARIATION' if zero else 'POSITIVE' if pr>=.95 else 'NEGATIVE' if pr<=.05 else 'UNRESOLVED'))
                if unit=='tract':
                    for j,tract in enumerate(den.index):
                        if not (a[j,3]>0 or a[j,inds].sum()>0):continue
                        aa=total_a-a[j];bb=total_b-b[j]
                        if aa[3]<=0 or aa[inds].sum()<=0:continue
                        delta=bb[3]/aa[3]-bb[inds].sum()/aa[inds].sum()
                        influence.append(dict(pollutant=pol,contrast='D-'+k,omitted_tract=tract,full_difference=exact,omitted_difference=delta,shift=delta-exact,sign_changed=bool(delta*exact<0)))
    return pd.DataFrame(summaries),pd.DataFrame(influence),pd.DataFrame(stats)

def support(z):
    names=set(z.namelist());h=pd.read_csv(z.open('hh_hourly_v2.csv'))
    dt=pd.to_datetime(h.hour_utc,utc=True,errors='coerce')
    if dt.isna().any() or dt.duplicated().any():raise ValueError('Invalid or duplicate hourly timestamp')
    report={'hourly_rows':len(h),'hourly_start_utc':str(dt.min()),'hourly_end_utc':str(dt.max()),'valid_cells':{},'geometry_members':[n for n in names if n.lower().endswith(('.geojson','.shp','.gpkg'))],'note':'Calendar-date intersections below are screening only; AIS day convention and instrument masks require verification before fitting.'}
    for c in [x for x in h if x.startswith(('pm25_','no2_'))]+[x for x in ['drct','ws_ms','pg_class'] if x in h]:
        ok=np.isfinite(pd.to_numeric(h[c],errors='coerce'));v=dt[ok];report['valid_cells'][c]={'n':int(ok.sum()),'start_utc':str(v.min()),'end_utc':str(v.max())}
    a=pd.read_csv(z.open('met/ais_daily_exposure_2023_v2.csv'));dates=pd.to_datetime(a.date,errors='coerce')
    if dates.isna().any() or dates.duplicated().any():raise ValueError('Invalid AIS daily dates')
    aset=set(dates.dt.strftime('%Y-%m-%d'));hset=set(dt.dt.strftime('%Y-%m-%d'))
    report.update(ais_days=len(a),ais_date_start=str(dates.min().date()),ais_date_end=str(dates.max().date()),nominal_utc_date_overlap=len(aset&hset),ais_complete24h_days=int((pd.to_numeric(a.hours_present,errors='coerce')==24).sum()))
    return report

def main():
    p=Path('HM40_NATIVE_INPUTS.zip');raw=p.read_bytes()
    if hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()!=BLOB:raise SystemExit('Pinned archive mismatch')
    with zipfile.ZipFile(p) as z:
        m=json.loads(z.read('HM40_input_manifest.json'));names=z.namelist();paths=[e['path'] for e in m['files']]
        if len(names)!=len(set(names)) or len(paths)!=len(set(paths)) or set(names)!=set(paths)|{'HM40_input_manifest.json'}:raise ValueError('Manifest members differ')
        wanted=['hh_hourly_v2.csv','met/ais_daily_exposure_2023_v2.csv']+[p for p in paths if Path(p).name in ['HM40_savannah_holc2010.csv','HM40_savannah_holc_blocks.csv']]
        if len(wanted)!=3:raise ValueError('Expected one Savannah subset')
        by={e['path']:e for e in m['files']}
        for n in wanted:
            b=z.read(n)
            if len(b)!=by[n]['bytes'] or hashlib.sha256(b).hexdigest()!=by[n]['sha256']:raise ValueError('Input integrity failed')
        d=pd.read_csv(z.open(wanted[-1]),dtype=str);S,I,T=analyse(d);R=support(z)
    OUT.mkdir(parents=True,exist_ok=True)
    for name,df in [('contrasts.csv',S),('tract_influence.csv',I),('tract_grade_sufficient_statistics.csv',T)]:df.to_csv(OUT/name,index=False)
    (OUT/'temporal_support.json').write_text(json.dumps(R,indent=2),encoding='utf-8')
    print(json.dumps(R,indent=2));print(S.to_string(index=False));print(I.groupby(['pollutant','contrast']).agg(min_omission=('omitted_difference','min'),max_omission=('omitted_difference','max'),sign_reversals=('sign_changed','sum')).to_string())
    marker='## HM43 comparator sensitivity and temporal support'
    for k in ['READING','METHOD']:
        p=Path('literature')/(k+'_NOTES_v1.md')
        if not p.is_file():raise ValueError('Master notes missing')
        if marker not in p.read_text(encoding='utf-8'):
            with p.open('a',encoding='utf-8') as f:f.write(chr(10)+marker+chr(10)+'2010 CACES grade-fragment inputs; weight=total*PHOLC. All four comparator contrasts use common4000 gamma draws per block or tract. Leave-one-tract-out changes are descriptive influence diagnostics, not new posterior fits. Spatial weights do not propagate CACES model error or establish causation. Temporal support is measured from actual retained files, with unverified AIS day conventions flagged. Outputs: met/hm43_support. No contemporary joint model is claimed.'+chr(10))
if __name__=='__main__':main()
