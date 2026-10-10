#!/usr/bin/env python
"""hh_tada_class_mix.py v0.1 -- does the composition of heavy traffic (FHWA class 8-13) change at the opening?
Reads the Drakewell daily files (tada_raw/drakewell/0000005*.csv ...), weekdays only, all directions summed.
Windows (79 d): ctrl25 2025-07-15..2025-10-01 | pre26 2026-04-27..2026-07-14 | post26 2026-07-15..2026-10-01.
Per station x window: heavy/day, F9 share of heavy, F8 share, multi-trailer (F10-13) share, single-unit (F5-7) per heavy,
heavy share of all vehicles, mean / 85th-percentile speed, % over limit.  Contrasts: F9-share post26 minus pre26 and minus
ctrl25 with a weekly-block bootstrap (2,000 draws, seed 8903).  Class is what a loop/piezo classifier sees: axle
configuration, not model year -- so this tests the identifying restriction on e at the class level only.
Outputs: met/tada_class_mix_speed_by_window_v1.csv, met/tada_class_mix_contrast_v1.csv
"""
import sys, glob, os, numpy as np, pandas as pd
W={'ctrl25':('2025-07-15','2025-10-01'),'pre26':('2026-04-27','2026-07-14'),'post26':('2026-07-15','2026-10-01')}
CORE={'510129':'I-516 @SR25Conn','510649':'Louisville','510107':'Brampton E of Main','510700':'JD Pkwy','511113':'Grange',
      '510138':'I-516 S','519216':'SR404 spur ramp','510509':'Habersham (ctrl)','510334':'Abercorn (ctrl)','290178':'Ford Ave (ctrl)','510318':'SR204 (ctrl)'}
def load(f):
    d=pd.read_csv(f); d=d[d.Statistic.str.match(r'\d{4}-\d{2}-\d{2}')].copy(); d['date']=pd.to_datetime(d.Statistic)
    for c in [f'F{i}' for i in range(1,16)]+['24hr Total','Mean Speed MPH','85%ile Speed MPH','% > Speed Limit']: d[c]=pd.to_numeric(d[c],errors='coerce')
    d['heavy']=d[[f'F{i}' for i in range(8,14)]].sum(1); d['su']=d[['F5','F6','F7']].sum(1)
    g=d.groupby('date').agg(heavy=('heavy','sum'),su=('su','sum'),F8=('F8','sum'),F9=('F9','sum'),F10=('F10','sum'),tot=('24hr Total','sum'),
                            spd=('Mean Speed MPH','mean'),s85=('85%ile Speed MPH','mean'),over=('% > Speed Limit','mean'))
    g['F1113']=d.groupby('date')[['F11','F12','F13']].sum().sum(1)
    return g[g.index.dayofweek<5]
def main(src_glob,out_dir):
    rng=np.random.default_rng(8903); rows=[]; cis=[]
    for f in sorted(glob.glob(src_glob)):
        sid=os.path.basename(f)[6:12]
        if sid not in CORE: continue
        g=load(f)
        for w,(a,b) in W.items():
            s=g.loc[a:b]
            if len(s)<20: continue
            H=s.heavy.sum()
            rows.append(dict(station=sid,name=CORE[sid],window=w,weekdays=len(s),heavy_pd=round(s.heavy.mean()),share_F9=round(s.F9.sum()/H,3),
                share_F8=round(s.F8.sum()/H,3),share_multi=round((s.F10.sum()+s.F1113.sum())/H,3),su_per_heavy=round(s.su.sum()/H,2),
                heavy_share_all=round(H/s.tot.sum(),4),mean_spd=round(s.spd.mean(),1),s85=round(s.s85.mean(),1),pct_over=round(s.over.mean(),1)))
        if sid in ('510129','510649','510107','510700','511113','510138','519216'):
            for ref in ('pre26','ctrl25'):
                s1=g.loc[W[ref][0]:W[ref][1]]; s2=g.loc[W['post26'][0]:W['post26'][1]]
                st=lambda s: s.F9.sum()/s.heavy.sum(); wk=lambda s:[x for _,x in s.groupby(pd.Grouper(freq='W'))]
                w1,w2=wk(s1),wk(s2); diff=st(s2)-st(s1); out=[]
                for _ in range(2000):
                    b1=pd.concat([w1[i] for i in rng.integers(0,len(w1),len(w1))]); b2=pd.concat([w2[i] for i in rng.integers(0,len(w2),len(w2))]); out.append(st(b2)-st(b1))
                lo,hi=np.percentile(out,[2.5,97.5]); cis.append(dict(station=sid,name=CORE[sid],contrast=f'post26-{ref}',dF9_share=round(diff,3),lo=round(lo,3),hi=round(hi,3)))
    pd.DataFrame(rows).to_csv(os.path.join(out_dir,'tada_class_mix_speed_by_window_v1.csv'),index=False)
    pd.DataFrame(cis).to_csv(os.path.join(out_dir,'tada_class_mix_contrast_v1.csv'),index=False)
if __name__=='__main__': main(sys.argv[1] if len(sys.argv)>1 else 'tada_raw/drakewell/0000*.csv', sys.argv[2] if len(sys.argv)>2 else 'met')
