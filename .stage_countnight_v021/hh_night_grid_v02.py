r"""CEAR night-share analysis v0.2.2, bundle COUNT_NIGHT_REPLACEMENT_v021.
Uses hh_count_septest.py v0.2.1; no dependency on the older hh_night_grid.py.
All-vehicle mean daily shares are measured; hourly heavy counts are allocated proxies.
Shared complete-day support across streets and directions, reported against available days.
Same calendar block draws within each window; independent draws between windows.
Clock bins are sensitivity specifications, not computed astronomical transitions.
No figure, caption, causal claim, or existing v1 output is changed.
"""
import argparse,os
import numpy as np
import pandas as pd
from hh_count_septest import load_daily,block_means,block_labels,WIN,DEFAULT
BINS={'night':[20,21,22,23,0,1,2,3,4],'dawn':[5,6,7],'day':list(range(8,17)),'dusk':[17,18,19]}
STATIONS=['510107','510649']

def panels(D):
    D=D[D.station.isin(STATIONS)].copy(); D['channel']=D.station+':'+D.direction
    if set(D.station)!=set(STATIONS): raise ValueError('Both legacy streets are required')
    channels=sorted(D.channel.unique()); cols=[b+'|'+c for b in BINS for c in channels]
    for b,hs in BINS.items():
        D['share_'+b]=(D[[f'{h:02d}:00' for h in hs]].sum(axis=1)/D['24hr Total']).where(D.hour_ok)
        D['proxy_'+b]=(D.heavy*D['share_'+b]).where(D.class_ok)
    wide={}; proxy={}; cov=[]
    for w,(start,end) in WIN.items():
        g=D[D.window.eq(w)]; dates=pd.bdate_range(start,end)
        W=g.pivot(index='date',columns='channel',values=['share_'+b for b in BINS])
        W.columns=[a.replace('share_','')+'|'+c for a,c in W.columns]
        W=W.reindex(index=dates,columns=cols); common=W.notna().all(axis=1)
        if common.any(): wide[w]=W[common]
        P=g.pivot(index='date',columns='channel',values=['proxy_'+b for b in BINS])
        P.columns=[a.replace('proxy_','')+'|'+c for a,c in P.columns]
        proxy[w]=P.reindex(index=dates,columns=cols)
        for c in channels:
            cov.append(dict(window=w,channel=c,scheduled_weekdays=len(dates),valid_hourly_days=int(W['night|'+c].notna().sum()),
                            common_hourly_days=int(common.sum()),valid_heavy_proxy_days=int(proxy[w]['night|'+c].notna().sum()),
                            min_hour_total_error=g[g.channel.eq(c)].hour_sum_minus_total.min(),
                            max_hour_total_error=g[g.channel.eq(c)].hour_sum_minus_total.max()))
    return wide,proxy,pd.DataFrame(cov)

def add(rows,point,draws,kind,window,weeks):
    for j,col in enumerate(point.index):
        b,c=col.split('|',1); lo,hi=np.quantile(draws[:,j],[.025,.975])
        rows.append(dict(kind=kind,window=window,bin=b,channel=c,block_weeks=weeks,estimate=point[col],lo=lo,hi=hi))

def compute(D,B=600):
    wide,proxy,Q=panels(D); rows=[]; cs=[]; pr=[]
    for weeks in [1,2,4]:
        bs={}
        for j,(w,W) in enumerate(wide.items()):
            bs[w]=block_means(W.to_numpy(),block_labels(W.index,weeks),B,41+100*weeks+j)
            add(rows,W.mean(),bs[w],'mean_daily_share',w,weeks)
            mid=pd.Timestamp(WIN[w][0])+(pd.Timestamp(WIN[w][1])-pd.Timestamp(WIN[w][0]))/2
            A=W[W.index<=mid]; C=W[W.index>mid]
            if len(A)>=5 and len(C)>=5:
                ba=block_means(A.to_numpy(),block_labels(A.index,weeks),B,1041+100*weeks+j)
                bc=block_means(C.to_numpy(),block_labels(C.index,weeks),B,2041+100*weeks+j)
                add(rows,C.mean()-A.mean(),bc-ba,'second_half_minus_first_half',w,weeks)
        for base in ['ctrl25','summer24','pre26']:
            if base not in bs or 'post26' not in bs: continue
            diff=bs['post26']-bs[base]; name='post26-'+base
            add(rows,wide['post26'].mean()-wide[base].mean(),diff,'window_contrast',name,weeks)
            cols=wide['post26'].columns; ni=[j for j,c in enumerate(cols) if c.startswith('night|')]
            for j in ni:
                for k in ni:
                    if j>=k: continue
                    x,y=diff[:,j],diff[:,k]
                    r=np.corrcoef(x,y)[0,1] if x.std()>1e-12 and y.std()>1e-12 else np.nan
                    cs.append(dict(window=name,block_weeks=weeks,channel_a=cols[j],channel_b=cols[k],correlation=r))
    for w,W in wide.items():
        Z=proxy[w].reindex(W.index)
        for col in Z:
            b,c=col.split('|',1)
            pr.append(dict(window=w,bin=b,channel=c,common_hourly_days=len(W),proxy_days=int(Z[col].notna().sum()),heavy_bin_proxy_mean=Z[col].mean()))
    return pd.DataFrame(rows),Q,pd.DataFrame(cs),pd.DataFrame(pr)

def fixture():
    rng=np.random.default_rng(37); records=[]
    for w,(start,end) in WIN.items():
        for date in pd.bdate_range(start,end):
            e=rng.normal(0,.007)
            for s in STATIONS:
                for dr in ['E','W']:
                    ns=.22+e+(.025 if w=='post26' and s=='510107' else 0)
                    shares={'night':ns,'dawn':.12,'day':.55,'dusk':.33-ns}
                    r=dict(date=date,station=s,direction=dr,window=w,heavy=200.,hour_ok=True,class_ok=True,hour_sum_minus_total=0.,**{'24hr Total':1000.})
                    for b,hs in BINS.items():
                        for h in hs: r[f'{h:02d}:00']=1000*shares[b]/len(hs)
                    records.append(r)
    return pd.DataFrame(records)

def selftest():
    assert sorted(h for hs in BINS.values() for h in hs)==list(range(24))
    D=fixture(); R,Q,C,P=compute(D,B=100)
    assert np.allclose(R[(R.kind=='mean_daily_share') & R.block_weeks.eq(1)].groupby(['window','channel']).estimate.sum(),1)
    x=R[(R.kind=='window_contrast') & R.window.eq('post26-ctrl25') & R.bin.eq('night') & R.channel.eq('510107:E') & R.block_weeks.eq(1)].iloc[0]
    assert x.lo>0
    assert {'post26-ctrl25','post26-summer24','post26-pre26'}<=set(R.window)
    assert (R.kind=='second_half_minus_first_half').any() and C.correlation.dropna().gt(.8).all()
    damaged=D.drop(D[(D.window=='post26') & (D.station=='510649')].index[:1]); _,_,q=panels(damaged)
    assert q[q.window=='post26'].common_hourly_days.iloc[0]==Q[Q.window=='post26'].common_hourly_days.iloc[0]-1
    print('selftest passed: day partition; second baseline; shared draws; drift; missing-day coverage',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('src',nargs='?',default=DEFAULT)
    p.add_argument('--selftest',action='store_true'); p.add_argument('--replicates',type=int,default=600); a=p.parse_args()
    if a.selftest: selftest()
    else:
        print('NIGHT v0.2.2: loading '+a.src,flush=True)
        D,IQ=load_daily(a.src); print(f'Loaded {len(D)} weekday window rows',flush=True); R,Q,C,P=compute(D,a.replicates)
        if R.empty: raise SystemExit('No jointly valid windows; no night results written')
        os.makedirs('met',exist_ok=True)
        for df,name in [(R,'hh_night_grid_v2'),(Q,'hh_night_coverage_v2'),(C,'hh_night_jointcorr_v2'),(P,'hh_heavy_bin_proxy_v2'),(IQ,'hh_night_input_qa_v2')]: df.to_csv('met/'+name+'.csv',index=False)
        print(Q.to_string(index=False))
        print(R[(R.kind=='window_contrast') & R.bin.eq('night') & R.block_weeks.eq(1)].round(5).to_string(index=False))
