#!/usr/bin/env python
"""hh_carrier_structure.py v0.1 (2026-10-10, CEAR v1.0.10)
Gives the carrier side of the ledger its structure from the sources now in literature/:
 (1) Kernel coefficient sensitivity: Venkatram et al. (2013) Eq. 30a/30b sigma_z (a=.57, bs=3, bu=1.5) against the
     AERMOD v23132 refit (EPA RLINE TSD 2023, Table 1: a=.7, bs=1.5, bu=1.0); phi ~ 1/(sigma_z U_e) for a long line,
     so phi_refit/phi_orig = sigma_z_orig/sigma_z_refit, by Pasquill class (Golder-type L, z0 ~ 0.3 m, same bridge as
     tools/hh_dispersion.py) and distance 200/500/1000 m.  Unstable factor exponent +1 (v0.2 sign).  No mixing-height cap.
 (2) Daganzo (2005) continuum / cycle decomposition of a drayage shift: n = H / T_cycle; Harrison et al. (2007) Houston
     shape 2.6 port trips in 10.2 h (T_cycle = 235 min) with 70 min mean gate wait; a connector saving dt per leg,
     two legs per port trip, gives dn/n = 2 dt / T_cycle; compared with the gate-wait lever at the GPA turn times
     (Jul 31/51, Aug 34/43 min).  c_min = $1.51 per truck-minute (ATRI 2025).
 (3) Cascetta (2009) flow conservation at the Grange -> I-516 merge from tab:tadawin: the connector and the legacy
     Main/Burnsed approach merge upstream of 510129, so a path split between them is invisible at every existing counter.
Writes met/hh_kernel_refit_sensitivity_v1.csv, met/hh_carrier_cycle_v1.csv, met/hh_flow_conservation_v1.csv.
"""
import numpy as np, pandas as pd
coef={'orig':dict(a=0.57,bs=3.0,bu=1.5),'refit':dict(a=0.7,bs=1.5,bu=1.0)}
Lcls={1:-10,2:-25,3:-80,4:np.inf,5:80,6:25,7:10}; uU={1:0.13,2:0.12,3:0.11,4:0.10,5:0.09,6:0.08,7:0.07}
def sz(x,L,r,k):
    if np.isinf(L): return k['a']*r*x
    if L>0: return k['a']*r*x*(1+k['bs']*r*x/L)**(-2/3)
    return k['a']*r*x*(1+k['bu']*r*x/abs(L))
rows=[]
for x in [200,500,1000]:
    for pg in range(1,8):
        so=sz(x,Lcls[pg],uU[pg],coef['orig']); sr=sz(x,Lcls[pg],uU[pg],coef['refit'])
        rows.append(dict(x_m=x,pg=pg,L=Lcls[pg],sz_orig=round(so,2),sz_refit=round(sr,2),phi_ratio_refit_over_orig=round(so/sr,3)))
K=pd.DataFrame(rows); K.to_csv('met/hh_kernel_refit_sensitivity_v1.csv',index=False); print(K.to_string())
for x in [200,500,1000]:
    k=K[K.x_m==x]; print(x,'1/sigma_z range class7/class1: orig',round(k.sz_orig.iloc[0]/k.sz_orig.iloc[6],1),'refit',round(k.sz_refit.iloc[0]/k.sz_refit.iloc[6],1))
T_shift=10.2*60; trips=2.6; T_cycle=T_shift/trips; gate=70.0; c_min=1.51; rows=[]
for dt in [0.5,1,2,3,5]:
    save=2*dt; el=save/T_cycle
    rows.append(dict(lever=f'connector dt={dt} min/leg (2 legs)',cycle_saving_min=save,share_of_cycle=round(el,4),trips_gained_per_shift=round(trips*el,3),usd_per_truck_shift=round(c_min*save*trips,2)))
for g_new,lab in [(51,'GPA Jul dual 51'),(43,'GPA Aug dual 43'),(34,'GPA Aug single 34'),(31,'GPA Jul single 31')]:
    save=gate-g_new; el=save/T_cycle
    rows.append(dict(lever=f'gate wait 70 -> {g_new} min ({lab})',cycle_saving_min=save,share_of_cycle=round(el,4),trips_gained_per_shift=round(trips*el,3),usd_per_truck_shift=round(c_min*save*trips,2)))
C=pd.DataFrame(rows); C.insert(0,'cycle_min',round(T_cycle,1)); C.to_csv('met/hh_carrier_cycle_v1.csv',index=False); print(C.to_string())
cons=pd.DataFrame([dict(contrast='post26-ctrl25',grange=379,parkway=316,i516_510129=245,brampton_510107=40,louisville_510649=-42),
                   dict(contrast='post26-pre26',grange=115,parkway=341,i516_510129=158,brampton_510107=4,louisville_510649=34)])
cons['i516_over_grange']=(cons.i516_510129/cons.grange).round(2); cons.to_csv('met/hh_flow_conservation_v1.csv',index=False); print(cons.to_string())
