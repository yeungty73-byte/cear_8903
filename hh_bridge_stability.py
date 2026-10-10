#!/usr/bin/env python
"""hh_bridge_stability.py v0.1 (2026-10-09) -- does the receptor response to the near-road index scale with the kernel's stability dependence?
Builds X_{s,t} with two kernels, tools/hh_dispersion_v01.py (as used for tab:bridge) and tools/hh_dispersion.py v0.2 (unstable sigma_z
exponent corrected from -1 to +1 per RLINE Eq.19 / AERMOD RLINE TSD Eq.3), same geometry and allocation as hh_traffic_bridge_bayes.py.
Outputs (met/): hh_bridge_kernel_v01_v02_v1.csv (per site: OLS slope, r, Spearman, window means, dX post26-pre26, 0.8*|dX|, Louisville share),
hh_bridge_stability_slopes_v1.csv (per site x Pasquill class x kernel: n, mean wind, median X, OLS slope, r, slope x median X).
Reading: within-class slopes span three orders of magnitude under BOTH kernels while slope x median X stays O(0.01-0.5): the receptor response
is not proportional to phi across stability classes -- the KSAV->Turner->Golder stability bridge, not the traffic term, is the weak link.
Usage: python hh_bridge_stability.py  (env HH_HOURLY, HH_F516, HH_F649 override input paths; defaults as in hh_traffic_bridge_bayes.py)
"""
import os, glob, math, importlib.util, numpy as np, pandas as pd
from scipy.special import erf as serf
from scipy.stats import spearmanr
SITES={"og":(32.058014,-81.12940),"hh":(32.090885,-81.12134),"wv":(32.088720,-81.14223)}
EXC={'og':'excess_ogeecheeton','hh':'excess_hudson','wv':'excess_woodville'}
LAT0,LON0=32.08,-81.13; Z0=0.3
def xy(lat,lon): return ((lon-LON0)*111320*math.cos(math.radians(LAT0)),(lat-LAT0)*110574)
SEG={'i516':(xy(32.09466,-81.13489),xy(32.06166,-81.13849)),'louis':(xy(32.0821,-81.1340),xy(32.0818,-81.1160))}
REC={s:(*xy(*c),2.0) for s,c in SITES.items()}
def kernel(path):
    sp=importlib.util.spec_from_file_location(os.path.basename(path),path); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); m.erf=lambda v: float(serf(v)); return m
def hourly_heavy(f):
    d=pd.read_csv(f); d=d[d.Statistic.str.match(r'\d{4}-\d{2}-\d{2}')].copy(); d['date']=pd.to_datetime(d.Statistic); hc=[f'{i:02d}:00' for i in range(24)]
    for c in hc+[f'F{i}' for i in range(8,14)]: d[c]=pd.to_numeric(d[c],errors='coerce')
    d['heavy']=d[[f'F{i}' for i in range(8,14)]].sum(1); g=d.groupby('date')[hc+['heavy']].sum(); v=g[hc].values
    sh=v/np.where(v.sum(1,keepdims=True)>0,v.sum(1,keepdims=True),np.nan); H=pd.DataFrame(sh*g.heavy.values[:,None],index=g.index,columns=range(24)).stack()
    H.index=[pd.Timestamp(dt)+pd.Timedelta(hours=int(hr)) for dt,hr in H.index]; return H
def main():
    hourly=os.environ.get('HH_HOURLY','hh_hourly_v2.csv')
    f516=os.environ.get('HH_F516') or (sorted(glob.glob('tada_raw/drakewell/000000510129*.csv'))+sorted(glob.glob('000000510129*.csv')))[0]
    f649=os.environ.get('HH_F649') or (sorted(glob.glob('tada_raw/drakewell/000000510649*.csv'))+sorted(glob.glob('000000510649*.csv')))[0]
    h=pd.read_csv(hourly,parse_dates=['hour_utc']); h['ws_r']=h.ws_ms.round(1); h['dr_r']=((h.drct/10).round()*10)%360
    hl=h.hour_utc.dt.tz_convert('America/New_York').dt.tz_localize(None); h['H_i516']=hl.map(hourly_heavy(f516)); h['H_louis']=hl.map(hourly_heavy(f649))
    cells=h.dropna(subset=['ws_ms','drct','pg_class'])[['ws_r','dr_r','pg_class']].drop_duplicates().values; keys=list(zip(h.ws_r,h.dr_r,h.pg_class))
    ok=(~h.smoke.astype(bool))&(~h.calm.fillna(True).astype(bool))
    for ver,path in [('v0.1','tools/hh_dispersion_v01.py'),('v0.2','tools/hh_dispersion.py')]:
        hd=kernel(path); PHI={(float(w),float(d),int(p)):{(sn,rn):hd.phi(sg,rc,max(float(w),0.3),float(d),int(p),Z0,zs=1.0) for sn,sg in SEG.items() for rn,rc in REC.items()} for w,d,p in cells}
        look=lambda k,sn,rn: (PHI[(k[0],k[1],int(k[2]))][(sn,rn)] if k[2]==k[2] and (k[0],k[1],int(k[2])) in PHI else np.nan)
        for rn in REC:
            p1=np.array([look(k,'i516',rn) for k in keys]); p2=np.array([look(k,'louis',rn) for k in keys])
            h[f'X_{ver}_{rn}']=1e6*(p1*h.H_i516.values+p2*h.H_louis.values)/3600/1000; h[f'Xl_{ver}_{rn}']=1e6*(p2*h.H_louis.values)/3600/1000
    rows=[]; srows=[]
    for s in SITES:
        for ver in ('v0.1','v0.2'):
            m=ok&h[EXC[s]].notna()&h[f'X_{ver}_{s}'].notna(); d=h.loc[m]; y=d[EXC[s]].values; x=d[f'X_{ver}_{s}'].values; g=d.groupby('win')[f'X_{ver}_{s}'].mean(); dx=g.get('post26',np.nan)-g.get('pre26',np.nan)
            rows.append(dict(site=s,kernel=ver,n=len(d),ols_slope=round(np.polyfit(x,y,1)[0],3),pearson_r=round(np.corrcoef(x,y)[0,1],3),spearman=round(spearmanr(x,y).correlation,3),
                Xbar_ctrl25=round(g.get('ctrl25',np.nan),4),Xbar_pre26=round(g.get('pre26',np.nan),4),Xbar_post26=round(g.get('post26',np.nan),4),dX_post_pre=round(dx,4),
                max_edX_e0p8=round(0.8*abs(dx),3) if dx==dx else np.nan,louisville_share=round(d[f'Xl_{ver}_{s}'].sum()/d[f'X_{ver}_{s}'].sum(),3)))
            for pg,gg in d.groupby('pg_class'):
                if len(gg)<100: continue
                xx=gg[f'X_{ver}_{s}'].values; yy=gg[EXC[s]].values; b=np.polyfit(xx,yy,1)[0]
                srows.append(dict(site=s,pg=int(pg),kernel=ver,n=len(gg),ws_mean=round(gg.ws_ms.mean(),2),X_median=round(float(np.median(xx)),5),ols_slope=round(b,3),pearson_r=round(np.corrcoef(xx,yy)[0,1],3),slope_x_Xmedian=round(b*np.median(xx),3)))
    os.makedirs('met',exist_ok=True)
    pd.DataFrame(rows).to_csv('met/hh_bridge_kernel_v01_v02_v1.csv',index=False); pd.DataFrame(srows).sort_values(['site','pg','kernel']).to_csv('met/hh_bridge_stability_slopes_v1.csv',index=False)
    print(pd.DataFrame(rows).to_string())
if __name__=='__main__': main()
