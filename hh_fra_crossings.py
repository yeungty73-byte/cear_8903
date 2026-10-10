#!/usr/bin/env python
"""hh_fra_crossings.py v0.1 (2026-10-10, CEAR v1.0.10)
From the Chatham pulls of hh_dot_open_data.py (open_data/dot/*.csv):
 (1) crossing exposure for public at-grade crossings within 5 km of the terminal reference point P=(32.13,-81.145):
     n_T = day + night through + switching movements (Form 71); trucks/day = AADT x %trucks; exposure = trucks/day x n_T
     (the product FRA's own hazard formulas start from); joined to Form 57 counts (all, truck-involved, since 2010, last).
 (2) incidents within 3 km of P by 5-year period and the 2015-2026 listing.
 (3) audit of claims about 632473Y (SR 307 / Bourne Ave): n_T from the file, status, which incidents are actually at it.
Writes met/fra_crossing_exposure_portarea_v1.csv, met/fra_incidents_portarea_by_5yr_v1.csv, met/fra_incidents_portarea_2015_2026_v1.csv
"""
import pandas as pd, numpy as np
P=(32.13,-81.145)
def hav(lat1,lon1,lat2,lon2):
    R=6371; p=np.pi/180; a=np.sin((lat2-lat1)*p/2)**2+np.cos(lat1*p)*np.cos(lat2*p)*np.sin((lon2-lon1)*p/2)**2; return 2*R*np.arcsin(np.sqrt(a))
f=pd.read_csv('open_data/dot/m2f8-22s6_form71_current_chatham.csv',dtype=str)
i=pd.read_csv('open_data/dot/7wn6-i5b9_form57_incidents_chatham.csv',dtype=str)
for c in ['latitude','longitude','totaldaylightthrutrains','totalnighttimethrutrains','totalswitchingtrains','annualaveragedailytrafficcount','estimatedpercenttrucks','maximumtimetablespeed']: f[c]=pd.to_numeric(f[c],errors='coerce')
f['n_T']=f[['totaldaylightthrutrains','totalnighttimethrutrains','totalswitchingtrains']].sum(axis=1,min_count=1)
f['trucks_per_day']=f.annualaveragedailytrafficcount*f.estimatedpercenttrucks/100; f['exposure']=f.trucks_per_day*f.n_T
f['d_P_km']=hav(f.latitude,f.longitude,*P)
i['year']=pd.to_datetime(i.date,errors='coerce').dt.year; i['truck']=i.highwayuser.str.contains('Truck',case=False,na=False)
agg=i.groupby('gradecrossingid').agg(incidents=('date','size'),truck_incidents=('truck','sum'),incidents_since_2010=('year',lambda y:int((y>=2010).sum())),last_incident=('date','max')).reset_index()
pub=f[(f.crossingpurpose=='Highway')&(f.crossingposition=='At Grade')&(f.d_P_km<5)].merge(agg,left_on='crossingid',right_on='gradecrossingid',how='left')
out=pub.sort_values('exposure',ascending=False)[['crossingid','railroadcode','highwayname','street','cityname','crossingclosed','n_T','maximumtimetablespeed','annualaveragedailytrafficcount','annualaveragedailytrafficyear','estimatedpercenttrucks','trucks_per_day','exposure','incidents','truck_incidents','incidents_since_2010','last_incident','d_P_km']]
out.head(15).to_csv('met/fra_crossing_exposure_portarea_v1.csv',index=False); print(out.head(15).to_string())
i['d_P']=i.gradecrossingid.map(f.set_index('crossingid').d_P_km); near=i[i.d_P<3]
near.groupby(near.year//5*5).agg(n=('date','size'),truck=('truck','sum')).reset_index().rename(columns={'year':'period_start'}).to_csv('met/fra_incidents_portarea_by_5yr_v1.csv',index=False)
near[near.year>=2015][['date','gradecrossingid','railroadcode','highwayname','highwayuser','equipmenttype','trainspeed','d_P']].sort_values('date').to_csv('met/fra_incidents_portarea_2015_2026_v1.csv',index=False)
g=f[f.crossingid=='632473Y'].iloc[0]; print('632473Y:', g.street, g.highwayname, 'n_T', g.n_T, 'closed', g.crossingclosed, 'speed', g.maximumtimetablespeed, 'AADT', g.annualaveragedailytrafficcount, g.annualaveragedailytrafficyear, '%trucks', g.estimatedpercenttrucks)
for inc in ['SAP931416','SAP547114','NS102960']:
    r=i[i.incidentnumber==inc]; print(inc, 'at', r.gradecrossingid.tolist(), r.highwayname.tolist())
