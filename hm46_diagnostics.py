"""HM46: read-only Tybee provenance and block-support diagnostics. No refit or publication."""
from pathlib import Path
import argparse,hashlib,json
import numpy as np
import pandas as pd
KEYS=['ym','hod','mill','ucls','pg']
OUT=Path('met/hm46_diagnostics')

def metrics(a,b):
    a=np.asarray(a,float);b=np.asarray(b,float);ok=np.isfinite(a)&np.isfinite(b);a=a[ok];b=b[ok]
    if not len(a):return {'n':0}
    diff=a-b
    return dict(n=len(a),n_mismatch=int((~np.isclose(a,b,rtol=1e-6,atol=1e-6)).sum()),mean_difference=float(diff.mean()),median_difference=float(np.median(diff)),max_abs_difference=float(np.abs(diff).max()))

def block_support(h,cols,cond,days):
    x=h[h[cond]|h.dry].dropna(subset=KEYS+cols).copy();x=x[np.isfinite(x[cols]).all(axis=1)]
    if x.empty:return dict(cells=0)
    x['group']=x[cond].astype(int);x['block']=x.daynum//days
    n=x.groupby(KEYS+['group']).size().unstack(fill_value=0).reindex(columns=[0,1],fill_value=0)
    b=x.groupby(KEYS+['group']).block.nunique().unstack(fill_value=0).reindex(columns=[0,1],fill_value=0)
    keep=(n[0]>0)&(n[1]>0);n=n[keep];b=b.loc[n.index]
    if n.empty:return dict(cells=0)
    w=n[1]/n[1].sum()
    return dict(cells=len(n),condition_hours=int(n[1].sum()),dry_hours=int(n[0].sum()),condition_single_hour_weight=float(w[n[1]==1].sum()),condition_single_block_weight=float(w[b[1]==1].sum()),dry_single_block_weight=float(w[b[0]==1].sum()),both_means_frozen_weight=float(w[(b[0]==1)&(b[1]==1)].sum()))

def main():
    source=Path('hm45_weather.py');raw=source.read_text(encoding='utf-8').encode()
    blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
    if blob!='f5686039f3f5435843001c453dfc6967be686da5':raise ValueError('HM45 source differs from inspected commit; do not bypass')
    import hm45_weather as old
    manifest=[];h=old.read(Path('hh_hourly_v2.csv'),manifest);m=old.read(Path('met/storm_mask_hourly_v1.csv'),manifest);q=old.read(Path('purpleair/derived_pa_qc_hourly_v2.csv'),manifest)
    h=old.prepare(h,m);q['time']=pd.to_datetime(q.hour,utc=True,errors='raise')
    if q.duplicated(['site','time']).any():raise ValueError('Duplicate sensor-time')
    q=q.set_index('time');rows=[];monthly=[]
    for site in old.SITES+['tybee']:
        sourceq=q[q.site==site]
        for lag in [-1,0,1]:
            z=sourceq.copy();z.index=z.index+pd.Timedelta(hours=lag);z=z.reindex(pd.DatetimeIndex(h.time))
            a=pd.to_numeric(z.pm25,errors='coerce').to_numpy();b=pd.to_numeric(h['pm25_'+site],errors='coerce').to_numpy()
            flags=old.flag(z.rh_imputed)
            for label,mask in [('all',np.ones(len(h),bool)),('observed',flags.eq(False).to_numpy()),('imputed',flags.eq(True).to_numpy())]:
                rows.append(dict(site=site,lag_hours=lag,RH=label,comparison='derived_minus_wide',**metrics(a[mask],b[mask])))
            if lag==0:
                calc=.524*pd.to_numeric(z.cf1,errors='coerce').to_numpy()-.0862*pd.to_numeric(z.humidity_a,errors='coerce').to_numpy()+5.75
                rows.append(dict(site=site,lag_hours=0,RH='all',comparison='derived_minus_own_formula',**metrics(a,calc)))
                for month in sorted(h.ym.unique()):
                    for label,mask in [('observed',flags.eq(False).to_numpy()),('imputed',flags.eq(True).to_numpy())]:
                        sel=mask&h.ym.eq(month).to_numpy();monthly.append(dict(site=site,month=month,RH=label,**metrics(a[sel],b[sel])))
    blocks=[]
    for site in old.SITES:
        for basis,prefix in [('EPA','pm25_'),('local','pm25loc_')]:
            cols=[prefix+site,prefix+'tybee']
            for cond in ['storm','fog']:
                for days in [7,14,28]:blocks.append(dict(site=site,basis=basis,condition=cond,block_days=days,**block_support(h,cols,cond,days)))
    OUT.mkdir(parents=True,exist_ok=True)
    R=pd.DataFrame(rows);M=pd.DataFrame(monthly);B=pd.DataFrame(blocks)
    R.to_csv(OUT/'lineage_summary.csv',index=False);M.to_csv(OUT/'lineage_monthly.csv',index=False);B.to_csv(OUT/'block_support.csv',index=False)
    (OUT/'provenance.json').write_text(json.dumps({'inputs':manifest,'hm45_blob':blob,'scope':'Diagnostics only; no source changes, no automatic RH override or refit'},indent=2),encoding='utf-8')
    print(R.to_string(index=False));print(B.to_string(index=False))

def selftest():
    assert metrics([1,2],[1,2])['n_mismatch']==0
    assert metrics([1,2],[1,3])['n_mismatch']==1
    assert metrics([np.nan],[1])['n']==0
    x=pd.DataFrame([dict(ym=str(c),hod=0,mill=0,ucls=1,pg=4,daynum=28*c+j,storm=bool(g),dry=not bool(g),y=1.) for c in range(2) for g in [0,1] for j in [0,7]])
    a=block_support(x,['y'],'storm',7);b=block_support(x,['y'],'storm',28)
    assert a['both_means_frozen_weight']==0 and b['both_means_frozen_weight']==1
    print('PASS: exact match, mismatch, missingness and complete block-weight cancellation fixture; synthetic only')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--selftest',action='store_true');a=ap.parse_args();selftest() if a.selftest else main()
