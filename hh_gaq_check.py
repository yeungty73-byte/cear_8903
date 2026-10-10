#!/usr/bin/env python
"""hh_gaq_check.py v0.1 (2026-10-10, CEAR v1.0.10)
Google Air Quality API history (met/gaq_hourly.csv, 500 m fusion MODEL, 720 h, five sites) against the sensor hourly series
(hh_hourly_v2.csv) on their overlap (2026-09-10 19Z .. 2026-10-01 23Z).
Tests: (1) independence -- if the fusion model ingested the receptors' own PurpleAir sensors, model-sensor hourly correlation
would approach 1 and bias 0; (2) A:inst -- does the model's regional field treat og/hh/P as Tybee plus noise (support for the
Tybee reference) and does it hold any port-sector signal (model (s - ty) in Port_s hours vs not); (3) the model's wv increment
and its diurnal cycle (static near-road term vs wind-direction term).
Writes met/gaq_vs_sensor_v1.csv, met/gaq_excess_check_v1.csv, met/gaq_diurnal_v1.csv
"""
import pandas as pd
g=pd.read_csv('met/gaq_hourly.csv'); g['hour_utc']=pd.to_datetime(g.hour_utc,utc=True)
P=g.pivot_table(index='hour_utc',columns='site',values='pm25'); N=g.pivot_table(index='hour_utc',columns='site',values='no2')
h=pd.read_csv('hh_hourly_v2.csv',parse_dates=['hour_utc']); h['hour_utc']=pd.to_datetime(h.hour_utc,utc=True); H=h.set_index('hour_utc')
ov=P.join(H,how='inner'); rows=[]
for s,craw,cloc in [('og','pm25_ogeecheeton','pm25loc_ogeecheeton'),('hh','pm25_hudson','pm25loc_hudson'),('wv','pm25_woodville','pm25loc_woodville'),('ty','pm25_tybee','pm25loc_tybee')]:
    x=ov[[s,craw,cloc]].dropna()
    rows.append(dict(site=s,n_overlap=len(x),model_mean=round(x[s].mean(),2),sensor_raw_mean=round(x[craw].mean(),2),sensor_loc_mean=round(x[cloc].mean(),2),
        corr_model_raw=round(x[s].corr(x[craw]),3),corr_model_loc=round(x[s].corr(x[cloc]),3),bias_model_minus_raw=round((x[s]-x[craw]).mean(),2),bias_model_minus_loc=round((x[s]-x[cloc]).mean(),2),
        corr_model_vs_ty=round(P[s].corr(P['ty']),3) if s!='ty' else 1.0, model_minus_ty_mean=round((P[s]-P['ty']).mean(),2) if s!='ty' else 0.0))
pd.DataFrame(rows).to_csv('met/gaq_vs_sensor_v1.csv',index=False); print(pd.DataFrame(rows).to_string())
rows=[]
for s,c,f in [('og','excess_ogeecheeton','fromport_ogeecheeton'),('hh','excess_hudson',None),('wv','excess_woodville','fromport_woodville')]:
    x=ov[[s,'ty',c]+([f] if f else [])].dropna(); m=x[s]-x['ty']
    r=dict(site=s,n=len(x),model_excess_mean=round(m.mean(),2),sensor_excess_mean=round(x[c].mean(),2),corr_model_sensor_excess=round(m.corr(x[c]),3))
    if f: r.update(model_excess_port=round(m[x[f]==True].mean(),2),model_excess_nonport=round(m[x[f]==False].mean(),2),n_port=int((x[f]==True).sum()))
    rows.append(r)
pd.DataFrame(rows).to_csv('met/gaq_excess_check_v1.csv',index=False); print(pd.DataFrame(rows).to_string())
hr=P.index.tz_convert('America/New_York').hour
cyc=pd.DataFrame({'wv_minus_ty_pm25':(P['wv']-P['ty']).groupby(hr).mean(),'og_minus_ty_pm25':(P['og']-P['ty']).groupby(hr).mean(),
                  'wv_no2':N['wv'].groupby(hr).mean(),'og_no2':N['og'].groupby(hr).mean(),'ty_no2':N['ty'].groupby(hr).mean()}).round(2)
cyc.index.name='hour_local'; cyc.to_csv('met/gaq_diurnal_v1.csv'); print(cyc.T)
