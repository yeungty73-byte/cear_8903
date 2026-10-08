# tools/hh_terrain_sector_pass.py -- reproduces met/hh_weekday_weekend_v1.csv, hh_dayofweek_profile_v1.csv,
# hh_drainage_indicator_v1.csv, hh_drainage_by_window_v1.csv, la_sector_increment_by_summer_v1.csv,
# la_post_opening_sector_contrast_v1.csv. Inputs at repo root / met/. Run: python tools/hh_terrain_sector_pass.py
import pandas as pd, numpy as np, statsmodels.formula.api as smf, os
OUT="met"; os.makedirs(OUT, exist_ok=True)
h=pd.read_csv("hh_hourly_v2.csv", parse_dates=["hour_utc"]); h=h[~h.smoke.astype(bool)].copy()
h["local"]=h.hour_utc.dt.tz_convert("America/New_York"); h["hr"]=h.local.dt.hour; h["month"]=h.local.dt.month
h["wknd"]=h.local.dt.dayofweek>=5
sites={"og":"ogeecheeton","hh":"hudson","wv":"woodville","ty":"tybee"}
def wdwe(daily,col):
    wd=daily[~daily.wknd][col]; we=daily[daily.wknd][col]; se=np.sqrt(wd.var()/len(wd)+we.var()/len(we))
    return dict(weekday_days=len(wd),weekend_days=len(we),weekday_mean=wd.mean(),weekend_mean=we.mean(),delta_weekend_minus_weekday=we.mean()-wd.mean(),se_delta=se,t=(we.mean()-wd.mean())/se)
rows=[]
for s,c in sites.items():
    for win in ["all","ctrl25","pre26","post26"]:
        m=h.win.eq(win) if win!="all" else pd.Series(True,index=h.index); d=h[m&h[f"pm25_{c}"].notna()]
        if len(d)<100: continue
        daily=d.groupby("date_local")[[f"pm25_{c}"]].mean().join(d.groupby("date_local").wknd.first())
        rows.append(dict(site=s,window=win,**wdwe(daily,f"pm25_{c}")))
    d=h[h[f"no2_{c}"].notna()]; daily=d.groupby("date_local")[[f"no2_{c}"]].mean().join(d.groupby("date_local").wknd.first())
    r=wdwe(daily,f"no2_{c}"); [r.__setitem__(k,r[k]/1e15) for k in ["weekday_mean","weekend_mean","delta_weekend_minus_weekday","se_delta"]]
    rows.append(dict(site=s,window="TEMPO_NO2_all",**r))
pd.DataFrame(rows).round(3).to_csv(f"{OUT}/hh_weekday_weekend_v1.csv",index=False)
dow=h.groupby(h.local.dt.dayofweek).agg(no2_hh=("no2_hudson","mean"),no2_og=("no2_ogeecheeton","mean"),no2_ty=("no2_tybee","mean"),pm_og=("pm25_ogeecheeton","mean"),pm_wv=("pm25_woodville","mean"),pm_ty=("pm25_tybee","mean"))
dow[["no2_hh","no2_og","no2_ty"]]/=1e15; dow.index=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]; dow.round(3).to_csv(f"{OUT}/hh_dayofweek_profile_v1.csv")
for s,c in sites.items(): h[f"a_{s}"]=h[f"pm25_{c}"]-h.groupby(["hr","month"])[f"pm25_{c}"].transform("mean")
h["D"]=(h.solar_elev<0)&(h.ws_ms<2.0)&(h.pg_class>=6)
terr=pd.read_csv("met/site_terrain_10m.csv").set_index("site")
ang=lambda a,b: np.abs((a-b+180)%360-180)
rows=[]
for s,c in [("og","ogeecheeton"),("hh","hudson"),("wv","woodville")]:
    frm=(terr.loc[s,"aspect1km_deg"]+180)%360; port=h[f"fromport_{c}"].astype(bool); a=h[f"a_{s}"]; dd=ang(h.drct,frm)<=45
    for name,mask in [("all hours",pd.Series(True,index=h.index)),("stable night D",h.D),("not D",~h.D),("D & wind from downslope dir",h.D&dd),("D & other dirs",h.D&~dd),("port-sector hours",port),("port & D",port&h.D),("port & not D",port&~h.D)]:
        v=a[mask&a.notna()]; rows.append(dict(site=s,subset=name,n_hours=len(v),mean_anom=v.mean(),se=v.std()/np.sqrt(max(len(v)/11,1)),drain_from_deg=round(frm)))
pd.DataFrame(rows).round(2).to_csv(f"{OUT}/hh_drainage_indicator_v1.csv",index=False)
rows=[]
for s,c in [("og","ogeecheeton"),("wv","woodville"),("hh","hudson")]:
    for win in ["ctrl25","pre26","post26"]:
        m=h.win.eq(win); port=h[f"fromport_{c}"].astype(bool); a=h[f"a_{s}"]
        for lab,mm in [("port&D",m&port&h.D),("port&notD",m&port&~h.D),("nonport&D",m&~port&h.D)]:
            v=a[mm&a.notna()]; rows.append(dict(site=s,win=win,cell=lab,n=len(v),mean_anom=v.mean()))
pd.DataFrame(rows).round(2).to_csv(f"{OUT}/hh_drainage_by_window_v1.csv",index=False)
k=pd.read_csv("met/ksav_hourly.csv",usecols=["hour","drct","ws_ms"]); k["t"]=pd.to_datetime(k.hour,utc=True,errors="coerce"); k=k.dropna(subset=["t"])
k["date"]=k.t.dt.tz_convert("America/New_York").dt.date
k["port"]=((k.drct>=330)|(k.drct<=30))&(k.ws_ms>0.5); k["wsw"]=(k.drct>=225)&(k.drct<=285)&(k.ws_ms>0.5); k["light"]=k.ws_ms<3
d=k.groupby("date").agg(port_share=("port","mean"),wsw_share=("wsw","mean"),ws=("ws_ms","mean"),light=("light","mean"),n=("port","size")).reset_index()
d=d[d.n>=18]; d["date"]=pd.to_datetime(d["date"])
a=pd.read_csv("aqs_chatham_pm25_2008_2025.csv",usecols=["Local Site Name","Date Local","Arithmetic Mean","Sample Duration"])
a=a[(a["Local Site Name"]=="Savannah-L&A")&(a["Sample Duration"]!="1 HOUR")]; la=a.groupby("Date Local")["Arithmetic Mean"].mean().rename("pm").reset_index(); la["date"]=pd.to_datetime(la["Date Local"])
e=pd.read_csv("epa_pm25_2026.csv",usecols=["local_site_name","date_local","arithmetic_mean","sample_duration"])
e=e[(e.local_site_name.str.contains("L&A",na=False))&(e.sample_duration!="1 HOUR")]; la26=e.groupby("date_local")["arithmetic_mean"].mean().rename("pm").reset_index(); la26["date"]=pd.to_datetime(la26.date_local)
LA=pd.concat([la[["date","pm"]],la26[["date","pm"]]]).drop_duplicates("date").merge(d,on="date")
LA["year"]=LA.date.dt.year; LA["month"]=LA.date.dt.month; LA["pm_anom"]=LA.pm-LA.groupby(["year","month"]).pm.transform("mean"); LA["doy"]=LA.date.dt.dayofyear
rows=[]
for yr,g in LA[LA.month.isin([7,8,9])].groupby("year"):
    if len(g)<40: continue
    f=smf.ols("pm_anom ~ port_share + wsw_share + ws",data=g).fit(cov_type="HAC",cov_kwds={"maxlags":3})
    rows.append(dict(year=yr,n_days=len(g),beta_port=f.params["port_share"],se=f.bse["port_share"],beta_wsw=f.params["wsw_share"],se_wsw=f.bse["wsw_share"],mean_port_share=g.port_share.mean(),mean_pm=g.pm.mean()))
pd.DataFrame(rows).round(2).to_csv(f"{OUT}/la_sector_increment_by_summer_v1.csv",index=False)
w=LA[(LA.doy>=196)&(LA.doy<=274)&(LA.year>=2022)].copy(); w["post"]=(w.year==2026).astype(int)
f=smf.ols("pm_anom ~ port_share*post + wsw_share + ws",data=w).fit(cov_type="HAC",cov_kwds={"maxlags":3})
pd.DataFrame({"term":f.params.index,"coef":f.params.values,"se":f.bse.values}).round(3).to_csv(f"{OUT}/la_post_opening_sector_contrast_v1.csv",index=False)
print("done; post-opening reference days:", int(w.post.sum()))
