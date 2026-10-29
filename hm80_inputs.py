from pathlib import Path
import io,json,hashlib
import numpy as np,pandas as pd
HOUR_HASH='0c2d7abd51f1ab8474274ed6fc61b4e1d9802e24c48225e4f9fc226c76d38816'
SITES={'og':'ogeecheeton','hh':'hudson','wv':'woodville'}

def sha(b):return hashlib.sha256(b).hexdigest()
def read_local(p):
 p=Path(p)
 if getattr(p.stat(),'st_file_attributes',0)&0x441000:raise ValueError('Online-only input:'+str(p))
 return p.read_bytes()
def resolve_station(st):
 files=sorted(set(Path('open_data').glob('000000'+st+'*.csv'))|set(Path('tada_raw/drakewell').glob('000000'+st+'*.csv')))
 if not files:raise ValueError('No staged daily classification file for '+st)
 valid=[]
 for p in files:
  head=pd.read_csv(io.BytesIO(read_local(p)),nrows=0)
  if {'Statistic','F1','F8','F13'}<=set(head.columns):valid.append(p)
 if len(valid)!=1:
  groups={}
  for p in valid:groups.setdefault(sha(read_local(p)),[]).append(p)
  if len(groups)!=1:raise ValueError('Ambiguous classification files;do not choose silently:'+str(valid))
  valid=[sorted(next(iter(groups.values())))[0]]
 return valid[0]

def traffic(path,firstheavy=8):
 d=pd.read_csv(io.BytesIO(read_local(path)),dtype=str);d.columns=d.columns.str.strip();d=d[d.Statistic.fillna('').str.match(r'\d{4}-\d{2}-\d{2}')].copy();d['day']=pd.to_datetime(d.Statistic.str[:10],errors='raise')
 hc=[f'{h:02d}:00' for h in range(24)];heavy=[f'F{i}' for i in range(firstheavy,14)];light=['F1','F2','F3'];cols=hc+[f'F{i}' for i in range(1,14)]
 if not set(cols)<=set(d.columns):raise ValueError('Missing classification columns')
 values=d[cols].apply(pd.to_numeric,errors='coerce');ok=np.isfinite(values).all(axis=1)&values.ge(0).all(axis=1)
 # A date with any incomplete directional record is excluded in both variants.
 dayvalid=ok.groupby(d.day).all();d[cols]=values;g=d.groupby('day')[cols].sum(min_count=1);g=g.loc[dayvalid[dayvalid].index];v=g[hc].to_numpy();total=v.sum(1);good=total>0;g=g.loc[good];v=v[good];share=v/total[good,None]
 H=share*g[heavy].sum(1).to_numpy()[:,None];L=share*g[light].sum(1).to_numpy()[:,None]
 idx=pd.DatetimeIndex([day+pd.Timedelta(hours=h) for day in g.index for h in range(24)]).tz_localize('America/New_York',ambiguous='NaT',nonexistent='NaT').tz_convert('UTC');keep=~idx.isna()
 result=pd.DataFrame({'H':H.ravel()[keep],'L':L.ravel()[keep]},index=idx[keep])
 if result.index.duplicated().any():raise ValueError('Duplicate traffic UTC keys')
 return result,dict(file=str(path),sha256=sha(read_local(path)),class_definition=f'F{firstheavy}-F13',valid_dates=len(g),dates_with_incomplete_rows=int((~dayvalid).sum()),ambiguous_or_nonexistent_DST_hours=int((~keep).sum()))

def load_hourly():
 b=read_local('hh_hourly_v2.csv')
 if sha(b)!=HOUR_HASH:raise ValueError('Hourly snapshot changed')
 h=pd.read_csv(io.BytesIO(b));h.index=pd.DatetimeIndex(pd.to_datetime(h.hour_utc,utc=True,errors='raise'))
 if h.index.isna().any() or h.index.duplicated().any():raise ValueError('Invalid hourly keys')
 return h.sort_index()

def build_daily(h,st,code,pol,T):
 site=SITES[code];cache=Path(f'met/hm79_integration/kernel_states_{st}_{code}.csv');raw=read_local(cache);k=pd.read_csv(io.BytesIO(raw))
 if k.duplicated(['wd','u','cls']).any():raise ValueError('Duplicate kernel states')
 wd=pd.to_numeric(h.drct,errors='coerce');u=pd.to_numeric(h.ws_ms,errors='coerce');pg=pd.to_numeric(h.pg_class,errors='coerce');smoke=h.smoke.astype(str).str.lower().map({'true':True,'false':False,'1':True,'0':False,'1.0':True,'0.0':False})
 valid=np.isfinite(wd)&np.isfinite(u)&(u>=.5)&pg.isin([1,2,3,4,5,6])&smoke.eq(False)
 a=h.loc[valid].copy();a['wd']=np.round(wd[valid]).astype(int)%360;a['u']=np.round(u[valid]*2)/2;a['cls']=pg[valid].map({1:'AB',2:'AB',3:'C',4:'D',5:'EF',6:'EF'});a['time']=a.index
 a=a.reset_index(drop=True).merge(k,on=['wd','u','cls'],how='left',validate='many_to_one').set_index('time')
 if a[['sensor_weight','centroid_weight']].isna().any().any():raise ValueError('Unmatched cached meteorology;do not lose NO2 rows silently')
 a=a.join(T,how='left');factor=1e15 if pol=='no2' else 1.;a['y']=pd.to_numeric(a[pol+'_'+site],errors='coerce')/factor;a['bg']=pd.to_numeric(a[pol+'_tybee'],errors='coerce')/factor
 a['logwind']=np.log(pd.to_numeric(a.ws_ms,errors='coerce'));a['rh']=pd.to_numeric(a.relh,errors='coerce');a['temperature']=pd.to_numeric(a.tmpf,errors='coerce')
 for geometry in ['sensor','centroid']:
  a['X_'+geometry]=a.H*a[geometry+'_weight'];a['XL_'+geometry]=a.L*a[geometry+'_weight']
 cols=['y','bg','logwind','rh','temperature','H','L','X_sensor','X_centroid','XL_sensor','XL_centroid'];keep=np.isfinite(a[cols]).all(axis=1);a=a.loc[keep];a['day']=a.index.tz_convert('America/New_York').tz_localize(None).normalize();n=a.groupby('day').size();d=a.groupby('day')[cols].mean();minimum=2 if pol=='no2' else 6;d=d.loc[n>=minimum]
 return d,dict(kernel_cache=str(cache),kernel_sha256=sha(raw),paired_hours=len(a),retained_days=len(d),minimum_daily_hours=minimum,support_sha256=sha(pd.DatetimeIndex(a.index[a.day.isin(d.index)]).asi8.astype('<i8').tobytes()),NO2_scale='1e15 column units' if pol=='no2' else 'PM2.5 stored concentration units')
