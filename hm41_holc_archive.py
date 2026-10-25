from pathlib import Path
import hashlib, json, zipfile
import pandas as pd
import numpy as np

P=Path('HM40_NATIVE_INPUTS.zip')
OUT=Path('met/hm41_archive')
EXPECTED='f0384fc83d0d5ad0075e68e9aea22ddff92270cb'

def main():
    raw=P.read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
    if blob!=EXPECTED:raise ValueError('Archive differs from pinned GitHub blob')
    with zipfile.ZipFile(P) as z:
        names=z.namelist()
        if len(names)!=len(set(names)):raise ValueError('Duplicate ZIP members')
        if sum(i.file_size for i in z.infolist())>1073741824:raise ValueError('Uncompressed-size bound exceeded')
        m=json.loads(z.read('HM40_input_manifest.json'))
        entries=m['files']; paths=[e['path'] for e in entries]
        if len(paths)!=len(set(paths)) or set(names)!=set(paths)|{'HM40_input_manifest.json'}:raise ValueError('Manifest differs from archive')
        for e in entries:
            data=z.read(e['path'])
            if len(data)!=e['bytes'] or hashlib.sha256(data).hexdigest()!=e['sha256']:raise ValueError('Member failed integrity check')
        matches=[n for n in paths if Path(n).name in ['HM40_savannah_holc_blocks.csv','HM40_savannah_holc2010.csv']]
        if len(matches)!=1:raise ValueError('Expected one Savannah subset')
        d=pd.read_csv(z.open(matches[0]),dtype=str)
    if len(d)!=m['holc_subset_rows']:raise ValueError('Subset row count mismatch')
    needed={'GEOID','grade','PHOLC','total','no2','pm25'}
    if not needed.issubset(d):raise ValueError('Unexpected census schema')
    d.GEOID=d.GEOID.str.replace(r'\.0$','',regex=True)
    if not d.GEOID.str.fullmatch(r'13[0-9]{13}').all():raise ValueError('Expected Georgia 15-digit block IDs')
    for c in ['PHOLC','total','no2','pm25']:d[c]=pd.to_numeric(d[c],errors='coerce')
    mapped=d.grade.isin(['A','B','C','D'])
    if not np.isfinite(d.loc[mapped,['PHOLC','total']].to_numpy()).all():raise ValueError('Mapped population weights missing')
    if ((d.PHOLC<0)|(d.PHOLC>1+1e-8)|(d.total<0)).any():raise ValueError('Invalid population weights')
    if (d.groupby('GEOID').PHOLC.sum()>1+1e-6).any():raise ValueError('Block population overallocated')
    for c in ['total','no2','pm25']:
        if (d.groupby('GEOID')[c].nunique(dropna=False)>1).any():raise ValueError('Conflicting block values: '+c)
    d['w']=d.total*d.PHOLC
    desc=[];results=[];rng=np.random.default_rng(41)
    for pol in ['no2','pm25']:
        x=d[np.isfinite(d[pol])&(d[pol]>=0)&(d.w>0)].copy();x['v']=x.w*x[pol]
        for grade,g in x.groupby('grade'):desc.append(dict(pollutant=pol,grade=grade,blocks=g.GEOID.nunique(),population=g.w.sum(),pwm=g.v.sum()/g.w.sum()))
        x=x[x.grade.isin(['A','B','D'])].copy();x['arm']=np.where(x.grade.eq('D'),'D','AB')
        if set(x.arm)!=set(['D','AB']):raise ValueError('Both comparison arms required')
        for unit in ['block','tract']:
            x['unit']=x.GEOID if unit=='block' else x.GEOID.str[:11]
            den=x.pivot_table(index='unit',columns='arm',values='w',aggfunc='sum',fill_value=0).reindex(columns=['D','AB'])
            num=x.pivot_table(index='unit',columns='arm',values='v',aggfunc='sum',fill_value=0).reindex(index=den.index,columns=['D','AB'])
            a=den.to_numpy();b=num.to_numpy();draws=[]
            for _ in range(32):
                w=rng.gamma(1,size=(125,len(a)));means=(w@b)/(w@a);draws.extend(means[:,0]-means[:,1])
            draws=np.asarray(draws);zero=np.max(np.abs(draws))<1e-12
            if zero:draws=np.zeros_like(draws)
            lo,md,hi=np.quantile(draws,[.025,.5,.975]);prob=float(np.mean(draws>0));n=(a>0).sum(0)
            results.append(dict(pollutant=pol,unit=unit,n_D=int(n[0]),n_AB=int(n[1]),finite_difference=np.diff((b.sum(0)/a.sum(0))[::-1])[0],median=md,lo=lo,hi=hi,pr_positive=prob,conditional_grade='NO_VARIATION' if zero else 'POSITIVE' if prob>=.95 else 'NEGATIVE' if prob<=.05 else 'UNRESOLVED',status='TOO_THIN' if min(n)<8 else 'EXPLORATORY_MODEL_CONDITIONAL'))
    OUT.mkdir(parents=True,exist_ok=True)
    pd.DataFrame(desc).to_csv(OUT/'holc_population_means.csv',index=False)
    pd.DataFrame(results).to_csv(OUT/'holc_spatial_reweighting.csv',index=False)
    summary=dict(archive_blob=blob,archive_bytes=len(raw),validated_files=len(entries),Savannah_rows=len(d),unique_blocks=d.GEOID.nunique(),year=2010,weight='total*PHOLC',limitations=['CACES model predictions, not current observations','Shared gamma weights by block or tract preserve grade-fragment dependence','No spatial-independence validation or prediction-error propagation','No causal or meteorological interpretation'])
    (OUT/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    for i in range(0,len(entries),20):(OUT/('manifest_%02d.json'%(i//20))).write_text(json.dumps(entries[i:i+20],indent=2),encoding='utf-8')
    print(json.dumps(summary,indent=2));print(pd.DataFrame(results).to_string(index=False))
    marker='## HM41 verified archive and conditional HOLC analysis'
    for kind in ['READING','METHOD']:
        target=Path('literature')/(kind+'_NOTES_v1.md')
        if not target.is_file():raise ValueError('Master notes missing')
        text=chr(10)+marker+chr(10)+'Dictionary: open_data/HOLC_2022/README.HOLC.all.txt;2010 CACES predictions and census counts; population weight=total*PHOLC. Archive integrity and actual counts: met/hm41_archive/summary.json. Conditional block/tract Bayesian bootstrap uses4000 shared gamma-weight draws. Results: holc_spatial_reweighting.csv. Spatial dependence beyond tracts and CACES error remain unvalidated; no causal or current dispersion claim.'+chr(10)
        if marker not in target.read_text(encoding='utf-8'):
            with target.open('a',encoding='utf-8') as f:f.write(text)
if __name__=='__main__':main()
