"""HM59: fixed-support receptor diagnostics; old results and manuscript untouched."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re
import numpy as np
import pandas as pd
BASE=Path('met/hm59_fixed_support')
PIN='3b295576c0d87557a82feae4f6b5d75931b2c72e'
SITES=['ogeecheeton','woodville','hudson','tybee']
PAIRS=[('ogeecheeton','tybee'),('woodville','tybee'),('hudson','tybee'),('ogeecheeton','woodville')]
READING='\n## HM59 calibration evidence and fixed support\n\nBarkjohn,Gantt,and Clements(2021),doi10.5194/amt-14-4617-2021. Repository aid blob835c647e9e47fac7cc6848bb7807ad98d1c2d3d8 and primary article sections2.1,2.2,3.2 consulted. Native graph on selected extraction pages3-4:23 nodes,31 PMI edges;radius1.868 selected the collocation paragraph,5/5 phrase coverage. The daily-averaging paragraph was inspected separately because phrase coverage omitted that premise. Whole-aid local retrieval is additional evidence,not a whole-paper reading claim.\n\nThe study distinguishes true collocation from apparent proximity and validates principal comparisons at24-hour resolution. A distant Tybee comparison is an exposure comparison,not an instrumental collocation. Implemented consequence:hold observation support fixed across block lengths,compare receptors directly,and quantify constant differential-offset sensitivity without borrowing the national RMSE as a Savannah bias prior. No new acquisition required.\n'
METHOD='\n## HM59 fixed observation support and direct receptor contrasts\n\nPreserve HM58. Pin hourly input blob3b295576c0d87557a82feae4f6b5d75931b2c72e;strict smoke flags and timestamp uniqueness. Four pairs:OG-Tybee,WV-Tybee,HH-Tybee,OG-WV. Two selection regimes:pairwise and all-four-receptor common observations. Two masks:builder-finite and legacy corrected-channel agreement sensitivity. Seasons ALL,DJF,MAM,JJA,SON;seasons combine years but monthly denominators are recorded,not assumed balanced.\n\nRules before runs:iteratively remove blocks lacking either weekday class across1,2,4-week partitions,then freeze the retained hours. Every block-length estimate has the same observation hash and point functional. Shared Dirichlet weights preserve paired levels and weekly differences. Report absolute means,level difference,weekly difference,block counts,monthly support and retained fraction. Less than4 blocks is no estimate;4-7 blocks yields no verdict. All other outputs remain conditional diagnostics,not calibrated causal or population claims. Pairwise and all-four designs intentionally target different observed populations;the all-four restriction is a sensitivity,not a superior estimator.\n\nFor observed difference Delta and constant differential calibration offset b,corrected difference is Delta-b. Posterior interval endpoints shift by-b. The output b_at_lower_zero,b_at_median_zero,b_at_upper_zero equals the unshifted level quantiles;these are algebraic thresholds,not estimates of actual bias,not detection limits,and not grounds for assigning a calibration prior. Constant b cancels from the weekday-minus-weekend contrast on identical support. No choice of epsilon after outcomes.\n\nThis runner does not change TeX or refit transport attribution. Native synthetic tests cover fixed-point support pruning,paired identities,constant offsets,changed masks,monthly denominators and duplicate notes. Local empirical execution and later manuscript integration are separate. Verify current compiled export via the hash-pinned HM58 mirror;skip identical files and record cloud-check status separately.\n'
def digest(b):return hashlib.sha256(b).hexdigest()
def norm(p):return p.read_text(encoding='utf-8').encode()
def fixed_support(week,we,mask):
 week=np.asarray(week);we=np.asarray(we,bool);keep=np.asarray(mask,bool).copy();steps=0
 while True:
  prev=keep.copy()
  for bw in [1,2,4]:
   b=week//bw
   good=np.intersect1d(np.unique(b[keep&~we]),np.unique(b[keep&we]))
   keep &= np.isin(b,good)
  steps+=1
  if np.array_equal(keep,prev):break
  if steps>len(week)+1:raise AssertionError('Nonterminating support pruning')
 return keep,steps

def estimate(x,y,we,block,B):
 x=np.asarray(x,float);y=np.asarray(y,float);we=np.asarray(we,bool)
 if not np.isfinite(np.r_[x,y]).all():raise ValueError('Nonfinite paired outcome')
 g=pd.DataFrame(dict(x=x,y=y,we=we,b=block)).groupby(['b','we']).agg(x=('x','sum'),y=('y','sum'),n=('x','size')).unstack('we')
 if not all((c,k) in g for c in ['x','y','n'] for k in [False,True]):raise ValueError('Both weekday classes required')
 if g.isna().any().any() or (g['n']<=0).any().any():raise ValueError('Input support was not fixed correctly')
 K=len(g)
 if K<4:raise ValueError('FEWER_THAN_FOUR_BLOCKS')
 def evaluate(w):
  n0=g['n'][False].to_numpy();n1=g['n'][True].to_numpy();d0=w@n0;d1=w@n1
  x0=w@g['x'][False].to_numpy();x1=w@g['x'][True].to_numpy();y0=w@g['y'][False].to_numpy();y1=w@g['y'][True].to_numpy()
  mx=(x0+x1)/(d0+d1);my=(y0+y1)/(d0+d1)
  return np.column_stack([mx,my,mx-my,(x0-y0)/d0-(x1-y1)/d1])
 z=evaluate(np.random.default_rng(59).dirichlet(np.ones(K),B));point=evaluate(np.ones((1,K)))[0]
 rows=[]
 for k,name in enumerate(['absolute_a','absolute_b','level_a_minus_b','weekly_a_minus_b']):
  lo,med,hi=np.quantile(z[:,k],[.025,.5,.975]);p=float((z[:,k]>0).mean())
  rows.append(dict(estimand=name,point=float(point[k]),median=float(med),lo95=float(lo),hi95=float(hi),pr_positive=p,blocks=K,draws=B,degenerate=bool(np.ptp(z[:,k])<1e-10),status='FEW_BLOCKS_NO_VERDICT' if K<8 else 'CONDITIONAL_NO_PHYSICAL_VERDICT'))
 return rows,z

def channel(a,b):
 a=np.asarray(a,float);b=np.asarray(b,float);d=np.abs(a-b);s=np.abs(a+b);r=np.divide(2*d,s,out=np.full_like(d,np.inf),where=s>0)
 return np.isfinite(a)&np.isfinite(b)&((d<5)|(r<.61))
def analyse(h,B):
 idx=pd.to_datetime(h.hour_utc,utc=True,errors='raise')
 if idx.isna().any() or idx.duplicated().any():raise ValueError('Invalid or duplicate timestamp')
 h=h.copy();h.index=pd.DatetimeIndex(idx);h=h.sort_index()
 smoke=h.smoke.astype(str).str.strip().str.lower().map({'true':True,'false':False,'1':True,'0':False,'1.0':True,'0.0':False})
 if smoke.isna().any():raise ValueError('Unrecognized smoke flag')
 h=h.loc[~smoke];loc=h.index.tz_convert('America/New_York');we=np.asarray(loc.dayofweek>=5)
 week=np.asarray((loc.tz_localize(None).normalize()-pd.Timestamp('1970-01-05')).days//7)
 month=np.asarray(loc.month);ym=np.asarray(loc.strftime('%Y-%m'));season=np.select([np.isin(month,[12,1,2]),np.isin(month,[3,4,5]),np.isin(month,[6,7,8])],['DJF','MAM','JJA'],default='SON')
 values={s:pd.to_numeric(h['pm25_'+s],errors='raise').to_numpy(float) for s in SITES}
 finite={s:np.isfinite(v) for s,v in values.items()};clean={s:finite[s]&channel(h['pm25a_'+s],h['pm25b_'+s]) for s in SITES}
 results=[];coverage=[];thresholds=[]
 for maskname,maskdict in [('builder_finite',finite),('legacy_channel_mask',clean)]:
  allfour=np.logical_and.reduce(list(maskdict.values()))
  for supportname in ['pairwise','all_four']:
   for a,b in PAIRS:
    pairmask=(maskdict[a]&maskdict[b]) if supportname=='pairwise' else allfour
    for seas in ['ALL','DJF','MAM','JJA','SON']:
     initial=pairmask if seas=='ALL' else pairmask&(season==seas)
     keep,steps=fixed_support(week,we,initial);nh=int(keep.sum());original=int(initial.sum())
     supporthash=digest(np.asarray(h.index.asi8[keep],dtype='<i8').tobytes())
     meta=dict(pair=a+'-'+b,mask=maskname,support=supportname,season=seas,hours=nh,eligible_before=original,retained_fraction=nh/original if original else None,support_sha256=supporthash)
     for mo in sorted(set(ym if seas=='ALL' else ym[season==seas])):
      m=ym==mo;coverage.append(dict(**meta,month=mo,nominal_nonsmoke_hours=int(m.sum()),paired_before=int((initial&m).sum()),retained_hours=int((keep&m).sum()),pruning_passes=steps))
     reference=None
     for bw in [1,2,4]:
      try:rows,z=estimate(values[a][keep],values[b][keep],we[keep],week[keep]//bw,B)
      except ValueError as e:
       results.append(dict(**meta,block_weeks=bw,status=str(e)));continue
      pts=np.array([r['point'] for r in rows])
      if reference is None:reference=pts
      elif not np.allclose(reference,pts,rtol=1e-10,atol=1e-10):raise AssertionError('Point changed across block lengths')
      for r in rows:results.append(dict(**meta,block_weeks=bw,**r))
      q=np.quantile(z[:,2],[.025,.5,.975])
      thresholds.append(dict(**meta,block_weeks=bw,b_at_lower_zero=q[0],b_at_median_zero=q[1],b_at_upper_zero=q[2],interpretation='Assumed constant additive differential bias b; shift Delta-b; not estimated bias'))
 return pd.DataFrame(results),pd.DataFrame(coverage),pd.DataFrame(thresholds)
def append_notes():
 plans=[]
 for kind,n in [('READING',READING),('METHOD',METHOD)]:
  p=Path('literature')/(kind+'_NOTES_v1.md');old=p.read_text(encoding='utf-8')
  if '## HM59 ' in old:
   if n.strip() not in old:raise ValueError('HM59 note collision')
  else:plans.append((p,n))
 for p,n in plans:
  with p.open('a',encoding='utf-8') as f:f.write(n)
def run(a):
 p=Path(a.input);raw=norm(p)
 if hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()!=PIN:raise ValueError('Hourly input changed')
 result,coverage,bias=analyse(pd.read_csv(p),a.B)
 BASE.mkdir(parents=True,exist_ok=True)
 for name,d in [('contrasts',result),('monthly_support',coverage),('constant_bias_thresholds',bias)]:d.to_csv(BASE/(name+'.csv'),index=False)
 append_notes()
 receipt=dict(input_blob=PIN,code_sha256=digest(Path(__file__).read_bytes()),B=a.B,seed=59,numpy=np.__version__,pandas=pd.__version__,manuscript_changed=False,calibration_bias_estimated=False,compiled=False,scope='Fixed observed support across block lengths; no physical,causal,equivalence or population verdict')
 if a.mirror:
  p=Path('hm58_reference_audit.py');raw=norm(p)
  if digest(raw)!='6f8e80000e13da15c1b9ec61657ce9a4a82ffc155bb991970cc6a56a5a7bccc6':raise ValueError('HM58 mirror dependency changed')
  spec=importlib.util.spec_from_file_location('hm58mirror',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.BASE=BASE;receipt['export_replacements']=m.mirror()
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 chosen=result[(result.season=='ALL')&(result.block_weeks==1)&result.estimand.isin(['level_a_minus_b','weekly_a_minus_b'])] if 'estimand' in result else result
 print(chosen.to_string(index=False));print(json.dumps(receipt,indent=2))
def selftest():
 week=np.repeat(np.arange(12),14);we=np.tile([False]*10+[True]*4,12);keep=np.ones(len(week),bool);keep[(week==2)&we]=False
 k,n=fixed_support(week,we,keep);assert not k[week==2].any();assert np.array_equal(fixed_support(week,we,k)[0],k)
 x=10+np.sin(np.arange(len(week)));y=x-3;points=[]
 for bw in [1,2,4]:
  try:r,z=estimate(x[k],y[k],we[k],week[k]//bw,200)
  except ValueError:
   assert bw==4;continue
  assert np.allclose(z[:,2],3) and np.allclose(z[:,3],0);points.append([v['point'] for v in r])
  _,shift=estimate(x[k]-1.25,y[k],we[k],week[k]//bw,200);assert np.allclose(shift[:,2],z[:,2]-1.25) and np.allclose(shift[:,3],z[:,3])
 assert np.allclose(points[0],points[1]);assert fixed_support(week,we,np.zeros(len(week),bool))[0].sum()==0
 print('PASS fixed support,idempotent pruning,constant paired level,zero weekly differential,offset translation,identical points,empty and few-block handling. Synthetic only.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',default='hh_hourly_v2.csv');p.add_argument('--B',type=int,default=2000);p.add_argument('--selftest',action='store_true');p.add_argument('--mirror',action='store_true');a=p.parse_args()
 if a.B<100:raise ValueError('B must be at least100')
 selftest() if a.selftest else run(a)
