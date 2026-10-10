#!/usr/bin/env python
"""hh_bridge_calibrated.py v0.1 (2026-10-09) -- data-calibrated bound on the counted-road contribution change at the opening.
Replaces the assumed emission-factor range e in [0.03, 0.8] g/km (tab:bridge line 5) with class-specific slopes fitted to the data:
for each Pasquill class pg, b_pg = OLS slope of receptor excess eps on X (kernel v0.2) over all windows; the fitted counted-road term is
b_pg(t) X_{s,t}; the quantity reported is mean(fit | post26) - mean(fit | ref), ref in {pre26, ctrl25}, with a 400-draw day-subset bootstrap
(seed 8905). This uses the data's own stability scaling, so it is a bound on what the two counted roads contributed to delta_s under the
observed receptor response, not under a literature e. Inputs as hh_bridge_stability.py. Output: met/hh_bridge_calibrated_delta_v1.csv.
"""
import os, glob, math, importlib.util, numpy as np, pandas as pd
from scipy.special import erf as serf
SITES={"og":(32.058014,-81.12940),"hh":(32.090885,-81.12134),"wv":(32.088720,-81.14223)}
EXC={'og':'excess_ogeecheeton','hh':'excess_hudson','wv':'excess_woodville'}; LAT0,LON0=32.08,-81.13; Z0=0.3
def xy(lat,lon): return ((lon-LON0)*111320*math.cos(math.radians(LAT0)),(lat-LAT0)*110574)
SEG={'i516':(xy(32.09466,-81.13489),xy(32.06166,-81.13849)),'louis':(xy(32.0821,-81.1340),xy(32.0818,-81.1160))}
REC={s:(*xy(*c),2.0) for s,c in SITES.items()}
def hourly_heavy(f):
    d=pd.read_csv(f); d=d[d.Statistic.str.match(r'\d{4}-\d{2}-\d{2}')].copy(); d['date']=pd.to_datetime(d.Statistic); hc=[f'{i:02d}:00' for i in range(24)]
    for c in hc+[f'F{i}' for i in range(8,14)]: d[c]=pd.to_numeric(d[c],errors='coerce')
    d['heavy']=d[[f'F{i}' for i in range(8,14)]].sum(1); g=d.groupby('date')[hc+['heavy']].sum(); v=g[hc].values
    sh=v/np.where(v.sum(1,keepdims=True)>0,v.sum(1,keepdims=True),np.nan); H=pd.DataFrame(sh*g.heavy.values[:,None],index=g.index,columns=range(24)).stack()
    H.index=[pd.Timestamp(dt)+pd.Timedelta(hours=int(hr)) for dt,hr in H.index]; return H
def calib_delta(d,ref):
    b={pg:np.polyfit(g.X,g.y,1)[0] for pg,g in d.groupby('pg_class') if len(g)>=100}
    d=d[d.pg_class.isin(b)].copy(); d['fit']=d.pg_class.map(b)*d.X; gp=d.groupby('win').fit.mean(); return gp.get('post26',np.nan)-gp.get(ref,np.nan)
def main():
    sp=importlib.util.spec_from_file_location('hd',os.environ.get('HH_KERNEL','tools/hh_dispersion.py')); hd=importlib.util.module_from_spec(sp); sp.loader.exec_module(hd); hd.erf=lambda v: float(serf(v))
    f516=os.environ.get('HH_F516') or (sorted(glob.glob('tada_raw/drakewell/000000510129*.csv'))+sorted(glob.glob('000000510129*.csv')))[0]
    f649=os.environ.get('HH_F649') or (sorted(glob.glob('tada_raw/drakewell/000000510649*.csv'))+sorted(glob.glob('000000510649*.csv')))[0]
    h=pd.read_csv(os.environ.get('HH_HOURLY','hh_hourly_v2.csv'),parse_dates=['hour_utc']); h['ws_r']=h.ws_ms.round(1); h['dr_r']=((h.drct/10).round()*10)%360
    hl=h.hour_utc.dt.tz_convert('America/New_York').dt.tz_localize(None); h['H_i516']=hl.map(hourly_heavy(f516)); h['H_louis']=hl.map(hourly_heavy(f649))
    cells=h.dropna(subset=['ws_ms','drct','pg_class'])[['ws_r','dr_r','pg_class']].drop_duplicates().values; keys=list(zip(h.ws_r,h.dr_r,h.pg_class))
    PHI={(float(w),float(d),int(p)):{(sn,rn):hd.phi(sg,rc,max(float(w),0.3),float(d),int(p),Z0,zs=1.0) for sn,sg in SEG.items() for rn,rc in REC.items()} for w,d,p in cells}
    look=lambda k,sn,rn: (PHI[(k[0],k[1],int(k[2]))][(sn,rn)] if k[2]==k[2] and (k[0],k[1],int(k[2])) in PHI else np.nan)
    for rn in REC:
        p1=np.array([look(k,'i516',rn) for k in keys]); p2=np.array([look(k,'louis',rn) for k in keys]); h[f'X_{rn}']=1e6*(p1*h.H_i516.values+p2*h.H_louis.values)/3600/1000
    ok=(~h.smoke.astype(bool))&(~h.calm.fillna(True).astype(bool)); rng=np.random.default_rng(8905); rows=[]
    for s in SITES:
        m=ok&h[EXC[s]].notna()&h[f'X_{s}'].notna(); d=h.loc[m,[EXC[s],f'X_{s}','pg_class','win','date_local']].rename(columns={EXC[s]:'y',f'X_{s}':'X'}); days=d.date_local.unique()
        for ref in ('pre26','ctrl25'):
            pt=calib_delta(d,ref)
            if pt!=pt: continue
            bs=[calib_delta(d[d.date_local.isin(set(rng.choice(days,len(days))))],ref) for _ in range(400)]
            lo,hi=np.nanpercentile(bs,[2.5,97.5]); rows.append(dict(site=s,contrast=f'post26-{ref}',calibrated_delta_ugm3=round(pt,4),lo=round(lo,4),hi=round(hi,4)))
    os.makedirs('met',exist_ok=True); pd.DataFrame(rows).to_csv('met/hh_bridge_calibrated_delta_v1.csv',index=False); print(pd.DataFrame(rows).to_string())
if __name__=='__main__': main()
