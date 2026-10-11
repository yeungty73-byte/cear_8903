"""hh_source_split.py v0.3 -- CEAR exploratory source/date association model, 2026-10-11.
Not causal attribution. v0.1 expected an unexported met_label_shift_h column; v0.2 fixed that preflight but shipped a malformed CR1 score matrix.
v0.3 uses the day-cluster sandwich V = G/(G-1) (X'X)^+ [sum_g s_g s_g'] (X'X)^+, s_g=sum_{i in g} x_i e_i. Selftest exercises it.
Question: did the post-September-2025 directional change occur on the Garden City Terminal (GCT) bearing, the Ocean Terminal (OT) bearing,
or both; and does a GCT-sector association remain after 2025-09-11 is modeled? The candidate date was selected after inspecting outcomes.
Points: GCT=(32.1300,-81.1450), project approximation; OT=(32.083333,-81.083333), representative terminal point, NOT verified lay berth.
OT latitude sensitivity +/-0.003. Model: hour-month, year-month and met-cell FE; Tybee anomaly, smoke, source main effects and four source x date
interactions (2025-09-11, 2026-07-15); day-cluster CR1. Coefficients are directional associations only.
Output: met/source_split_v2.csv, met/source_split_geometry_v2.csv.
Usage: python hh_source_split.py [hh_hourly_v2.csv] | python hh_source_split.py selftest
"""
import hashlib, os, sys, numpy as np, pandas as pd
TZ='America/New_York';GCT=(32.1300,-81.1450);OT=(32.083333,-81.083333);HALF=30
DATES={'sep25':pd.Timestamp('2025-09-11',tz=TZ),'jul26':pd.Timestamp('2026-07-15',tz=TZ)}
SITES={'ogeecheeton':(32.058014,-81.12940),'woodville':(32.088720,-81.14223),'hudson':(32.090885,-81.12134)}
def bearing(a,b):
 la,lo,lb,lob=map(np.radians,[*a,*b]);x=np.sin(lob-lo)*np.cos(lb);y=np.cos(la)*np.sin(lb)-np.sin(la)*np.cos(lb)*np.cos(lob-lo);return np.degrees(np.arctan2(x,y))%360
def ad(a,b):return np.abs((a-b+180)%360-180)
def cr1(X,y,days):
 b,*_=np.linalg.lstsq(X,y,rcond=None);e=y-X@b;S=pd.DataFrame(X*e[:,None]).groupby(np.asarray(days)).sum().to_numpy();G=len(S);B=np.linalg.pinv(X.T@X);V=B@(S.T@S)@B*G/(G-1);return b,np.sqrt(np.maximum(np.diag(V),0)),G
def run(path):
 if not os.path.exists('hh_hourly_join.py') or 'MET_LABEL_SHIFT_H = -1' not in open('hh_hourly_join.py',encoding='utf8').read():raise ValueError('Need hh_hourly_join.py v3 with documented -1 h alignment')
 h=pd.read_csv(path);h['t']=pd.to_datetime(h.hour_utc,utc=True);lt=h.t.dt.tz_convert(TZ)
 if h.t.duplicated().any():raise ValueError('duplicate hourly timestamps')
 h['day']=lt.dt.strftime('%Y-%m-%d');h['hm']=lt.dt.hour.astype(str)+'_'+lt.dt.month.astype(str);h['ym']=lt.dt.strftime('%Y-%m')
 h['calm_b']=h.calm.astype(str).str.lower().isin(['true','1']);h['smoke_b']=h.smoke.astype(str).str.lower().isin(['true','1']).astype(float)
 sec=np.floor(((h.drct+15)%360)/30);sec[h.calm_b|h.drct.isna()]=12;sp=pd.cut(h.ws_ms,[-1,3,5,np.inf],labels=[0,1,2]).astype(float).fillna(0);st=np.where(h.pg_class>=5,2,np.where(h.pg_class<=2,0,1));h['cell']=(sec*9+sp*3+st).astype(int)
 rows=[];geo=[]
 for site,ll in SITES.items():
  col='pm25_'+site
  if col not in h:continue
  d=h.dropna(subset=[col,'pm25_tybee','drct','ws_ms']).copy()
  for otlat in [OT[0]-.003,OT[0],OT[0]+.003]:
   ot=(otlat,OT[1]);g=(~d.calm_b)&(ad(d.drct,bearing(ll,GCT))<=HALF);o=(~d.calm_b)&(ad(d.drct,bearing(ll,ot))<=HALF)
   geo.append(dict(site=site,ot_lat=otlat,ot_lon=OT[1],gct_bearing=bearing(ll,GCT),ot_bearing=bearing(ll,ot),bearing_separation=ad(bearing(ll,GCT),bearing(ll,ot)),gct_hours=int(g.sum()),ot_hours=int(o.sum()),overlap_hours=int((g&o).sum()),geometry_status='OT representative coordinate; not verified lay berth'))
   base=pd.DataFrame({'tybee':d.pm25_tybee,'smoke':d.smoke_b,'gct':g.astype(float),'ot':o.astype(float)},index=d.index);terms=[]
   for tag,date in DATES.items():
    post=(d.t>=date).astype(float);base['post_'+tag]=post
    for src,flag in [('gct',g),('ot',o)]:base[src+'_'+tag]=flag.astype(float)*post;terms.append(src+'_'+tag)
   X=pd.concat([base,pd.get_dummies(d.hm,prefix='hm',drop_first=True,dtype=float),pd.get_dummies(d.ym,prefix='ym',drop_first=True,dtype=float),pd.get_dummies(d.cell,prefix='met',drop_first=True,dtype=float)],axis=1)
   b,se,G=cr1(X.to_numpy(float),d[col].to_numpy(float),d.day)
   for term in terms:
    j=X.columns.get_loc(term);active=X[term]>0;rows.append(dict(site=site,ot_lat=otlat,term=term,estimate=b[j],se=se[j],lo=b[j]-1.96*se[j],hi=b[j]+1.96*se[j],n=len(d),days=G,active_hours=int(active.sum()),active_days=int(d.loc[active,'day'].nunique()),status='exploratory directional association; selected date; approximate OT point; no causal attribution'))
 r=pd.DataFrame(rows);g=pd.DataFrame(geo);os.makedirs('met',exist_ok=True);r.round(4).to_csv('met/source_split_v2.csv',index=False);g.round(4).to_csv('met/source_split_geometry_v2.csv',index=False)
 print('join_sha',hashlib.sha256(open('hh_hourly_join.py','rb').read()).hexdigest()[:12]);print('\n== geometry');print(g.round(2).to_string(index=False));print('\n== directional associations');print(r.round(3).to_string(index=False))
def selftest():
 t=pd.date_range('2024-06-01','2026-10-01',freq='h',tz='UTC');r=np.random.default_rng(1);n=len(t);d=pd.DataFrame(dict(hour_utc=t,drct=r.uniform(0,360,n),ws_ms=r.gamma(2,1.5,n),calm=False,smoke=False,pg_class=3));d['pm25_tybee']=r.normal(6,1,n);d['pm25_ogeecheeton']=d.pm25_tybee+r.normal(0,1,n);d.to_csv('/tmp/ss.csv',index=False)
 old=open('hh_hourly_join.py',encoding='utf8').read() if os.path.exists('hh_hourly_join.py') else None
 if old is None:open('hh_hourly_join.py','w').write('MET_LABEL_SHIFT_H = -1')
 try:run('/tmp/ss.csv');out=pd.read_csv('met/source_split_v2.csv');assert len(out)==12 and out.se.notna().all();print('selftest ok',len(out),'associations')
 finally:
  if old is None:os.remove('hh_hourly_join.py')
  else:open('hh_hourly_join.py','w',encoding='utf8').write(old)
if __name__=='__main__':selftest() if len(sys.argv)>1 and sys.argv[1]=='selftest' else run(sys.argv[1] if len(sys.argv)>1 else 'hh_hourly_v2.csv')
