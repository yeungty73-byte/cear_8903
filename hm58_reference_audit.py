"""HM58: inspect reference lineage; retain old methods; no manuscript edits."""
from pathlib import Path
import argparse,hashlib,json,re
import numpy as np
import pandas as pd
BASE=Path('met/hm58_reference')
PIN='3b295576c0d87557a82feae4f6b5d75931b2c72e'
READING='\n## HM58 transport reading and reference semantics\n\nNative preparation used selected extraction-page10-13 prose from Venkatram and Schulte(2018),Urban Transportation and Air Pollution,repository text blob9f29e5671bbb93f3348133fd84c90a2c7735446b. Graph36 nodes,118 PMI edges;initial radius1.747,expanded3.493. Phrase coverage still omitted the page11 scale-and-steadiness premises,which were inspected explicitly. Extraction labels are not printed book pagination. The full-book local graph is a separate retrieval product,not a claim of exhaustive manual reading.\n\nImplemented consequence:separate emissions from counts and receptor concentrations;verify what a reference-subtracted variable contains before subtracting another reference. The native fixtures distinguish persistent level differences,weekly differences,and double-reference cancellation. No unverified numerical validity radius is taken from the damaged OCR comparison sign.\n'
METHOD='\n## HM58 reference audit and paired diagnostics\n\nInput hourly table pinned to Git blob3b295576c0d87557a82feae4f6b5d75931b2c72e. Verify excess_site=pm25_site-pm25_tybee over finite overlaps before computing contrasts. Reject duplicate timestamps,unrecognized smoke flags and inconsistent lineage. Keep old results untouched. The legacy reference anomaly is computed before common-hour filtering,as in HM35.\n\nFor each receptor,compare builder-finite support and the legacy additional channel mask,with1,2,4-week calendar blocks and common weights. Report retained-hours level difference,single-reference weekly difference,legacy extra-reference weekly difference,and the extra reference term. The additional5ug/m3-or0.61 rule operates on the stored corrected channels to reproduce legacy selection;it is a sensitivity,not a newly validated raw-channel or hourly calibration rule. Matched blocks require both weekday classes and at least4 blocks.\n\nIntervals condition on observed support,fixed corrections and exchangeable blocks;no physical or causal verdict is assigned. The level statistic describes retained observations,not a population-representative annual community mean. No practical-equivalence threshold is selected after observing results. Legacy0.975 grading is not silently reinterpreted as the manuscript0.95 rule. Native synthetic tests establish estimator identities,not Savannah effect sizes.\n\nNo TeX edits or compilation in this runner. The optional mirror verifies the existing compiled PDF and TeX against met/hm54_style/execution.json,then refreshes only referenced figure PDFs,the legacy weekly alias,TeX,and preliminary PDF. Unchanged destinations are not rewritten;online-only placeholders stop before hydration. Local byte verification is distinct from cloud synchronization.\n'
def sha(b):return hashlib.sha256(b).hexdigest()
def flags(s):
 z=s.astype(str).str.lower().str.strip().map({'true':True,'false':False,'1':True,'0':False,'1.0':True,'0.0':False})
 if z.isna().any():raise ValueError('Unknown smoke flag')
 return z.to_numpy(bool)
def ab(a,b):
 a=np.asarray(a,float);b=np.asarray(b,float);diff=np.abs(a-b);den=np.abs(a+b)
 rel=np.divide(2*diff,den,out=np.full_like(diff,np.inf),where=den>0)
 return np.isfinite(a)&np.isfinite(b)&((diff<5)|(rel<.61))
def lineage(site,reference,excess):
 s,r,e=map(lambda x:np.asarray(x,float),(site,reference,excess));pair=np.isfinite(s)&np.isfinite(r);ok=pair&np.isfinite(e)
 match=bool(ok.any() and np.allclose(e[ok],s[ok]-r[ok],rtol=1e-8,atol=1e-8))
 return dict(paired_hours=int(pair.sum()),overlap_hours=int(ok.sum()),excess_missing_on_pairs=int((pair&~np.isfinite(e)).sum()),max_abs_error=float(np.max(np.abs(e[ok]-s[ok]+r[ok]))) if ok.any() else None,matches=match)
def compare(delta,ref_anomaly,wend,block,B=2000):
 d=pd.DataFrame(dict(d=delta,r=ref_anomaly,we=wend,block=block));d=d[np.isfinite(d.d)&np.isfinite(d.r)]
 g=d.groupby(['block','we']).agg(ds=('d','sum'),rs=('r','sum'),n=('d','size')).unstack('we')
 if not all((a,b) in g for a in ['ds','rs','n'] for b in [False,True]):raise ValueError('Both weekday classes required')
 g=g[(g['n'][False]>=1)&(g['n'][True]>=1)];K=len(g)
 if K<4:raise ValueError('Fewer than4 paired blocks')
 w=np.random.default_rng(35).dirichlet(np.ones(K),B)
 n0=g['n'][False].to_numpy();n1=g['n'][True].to_numpy();den0=w@n0;den1=w@n1
 ds0=g['ds'][False].to_numpy();ds1=g['ds'][True].to_numpy();rs0=g['rs'][False].to_numpy();rs1=g['rs'][True].to_numpy()
 weekly=(w@ds0)/den0-(w@ds1)/den1;reference=(w@rs0)/den0-(w@rs1)/den1
 values={'retained_hours_level_difference':(w@(ds0+ds1))/(den0+den1),'single_reference_weekly_raw':weekly,'legacy_extra_reference_weekly':weekly-reference,'extra_reference_weekly_term':reference}
 rows=[]
 for name,z in values.items():
  lo,med,hi=np.quantile(z,[.025,.5,.975]);p=float((z>0).mean())
  rows.append(dict(estimand=name,median=float(med),lo95=float(lo),hi95=float(hi),pr_positive=p,blocks=K,hours=int(n0.sum()+n1.sum()),draws=B,degenerate=bool(np.ptp(z)<1e-10),status='CONDITIONAL_DIAGNOSTIC_NO_PHYSICAL_VERDICT'))
 return rows,values

def mirror(dest=None):
 dest=Path(r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR") if dest is None else Path(dest)
 if not dest.is_dir():raise ValueError('Dropbox destination absent')
 meta=json.loads(Path('met/hm54_style/execution.json').read_text(encoding='utf-8'))
 pdf=Path('hh_preliminary_analysis.pdf');tex=Path('hh_preliminary_analysis.tex')
 if not meta.get('compiled') or sha(pdf.read_bytes())!=meta['pdf_sha256'] or sha(tex.read_text(encoding='utf-8').encode())!=meta['source_sha256']:raise ValueError('Current report differs from compiled manifest')
 body=tex.read_text(encoding='utf-8').split(r'\begin{document}',1)[1];body=re.sub(r'(?<!\\)%[^\n]*','',body)
 names=sorted(set(a or b for a,b in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^{}]+)\}|\\figfile\{([^{}]+)\}',body)))
 if not names or not all(re.fullmatch(r'fig_[A-Za-z0-9_]+(?:\.pdf)?',x) for x in names):raise ValueError('Unexpected figure reference')
 figs=[x if x.endswith('.pdf') else x+'.pdf' for x in names]
 pairs=[(x,x) for x in figs]+[('fig_weekly_cycle_HM53.pdf','fig_weekly_cycle.pdf'),(str(tex),str(tex)),(str(pdf),'cear_8903_prelim.pdf')]
 if not all(Path(s).is_file() for s,n in pairs):raise ValueError('Missing export input')
 paths=[Path(s) for s,n in pairs]+[dest/n for s,n in pairs if (dest/n).exists()]
 if any(getattr(p.stat(),'st_file_attributes',0)&0x441000 for p in paths):raise ValueError('Online-only path; no hydration authorized')
 data={s:Path(s).read_bytes() for s,n in pairs};plan=[dict(source=s,destination=str(dest/n),bytes=len(data[s]),sha256=sha(data[s])) for s,n in pairs]
 receipt=BASE/'export_receipt.json';receipt.write_text(json.dumps(dict(status='PLANNED',files=plan),indent=2),encoding='utf-8');changed=0
 for s,n in pairs:
  p=dest/n
  if not p.exists() or p.read_bytes()!=data[s]:p.write_bytes(data[s]);changed+=1
 if not all(sha((dest/n).read_bytes())==sha(data[s]) for s,n in pairs):raise ValueError('Export verification failed')
 receipt.write_text(json.dumps(dict(status='LOCAL_BYTES_VERIFIED_CLOUD_CHECK_SEPARATE',changed=changed,files=plan),indent=2),encoding='utf-8');return changed

def run(a):
 p=Path(a.input);raw=p.read_text(encoding='utf-8').encode()
 if hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()!=PIN:raise ValueError('Hourly input changed; no silent repinning')
 h=pd.read_csv(p);idx=pd.to_datetime(h.hour_utc,utc=True,errors='raise')
 if idx.isna().any() or idx.duplicated().any():raise ValueError('Invalid hourly timestamps')
 h.index=pd.DatetimeIndex(idx);h=h.sort_index();reports=[]
 for site in ['ogeecheeton','woodville','hudson']:reports.append(dict(site=site,**lineage(h['pm25_'+site],h.pm25_tybee,h['excess_'+site])))
 BASE.mkdir(parents=True,exist_ok=True);pd.DataFrame(reports).to_csv(BASE/'lineage.csv',index=False)
 if not all(x['matches'] and x['excess_missing_on_pairs']==0 for x in reports):raise ValueError('Input lineage differs; contrasts not computed')
 h=h.loc[~flags(h.smoke)];loc=h.index.tz_convert('America/New_York');week=np.asarray((loc.tz_localize(None).normalize()-pd.Timestamp('1970-01-05')).days//7);we=np.asarray(loc.dayofweek>=5)
 T=h.pm25_tybee.to_numpy(float);R=T-pd.Series(T).groupby([loc.month,loc.hour]).transform('mean').to_numpy();rows=[];coverage=[]
 for site in ['ogeecheeton','woodville','hudson']:
  S=h['pm25_'+site].to_numpy(float);delta=S-T;finite=np.isfinite(S)&np.isfinite(T)&np.isfinite(R)
  masks={'builder_finite':finite,'legacy_channel_mask':finite&ab(h['pm25a_'+site],h['pm25b_'+site])&ab(h.pm25a_tybee,h.pm25b_tybee)}
  for label,mask in masks.items():
   coverage.append(dict(site=site,mask=label,hours=int(mask.sum())))
   for bw in [1,2,4]:
    try:
     result,_=compare(delta[mask],R[mask],we[mask],week[mask]//bw,a.B)
     for r in result:r.update(site=site,mask=label,block_weeks=bw);rows.append(r)
    except ValueError as e:rows.append(dict(site=site,mask=label,block_weeks=bw,status=str(e)))
 pd.DataFrame(rows).to_csv(BASE/'contrasts.csv',index=False);pd.DataFrame(coverage).to_csv(BASE/'coverage.csv',index=False)
 for kind,note in [('READING',READING),('METHOD',METHOD)]:
  p=Path('literature')/(kind+'_NOTES_v1.md');existing=p.read_text(encoding='utf-8');heading=note.strip().splitlines()[0]
  if '## HM58 ' in existing:
   if note.strip() not in existing:raise ValueError('Note identifier collision')
  else:
   with p.open('a',encoding='utf-8') as f:f.write(note)
 receipt=dict(input_blob=PIN,code_sha256=sha(Path(__file__).read_bytes()),numpy_version=np.__version__,pandas_version=pd.__version__,seed=35,B=a.B,notes_appended_or_already_identical=True,manuscript_changed=False,compiled=False,mirror_requested=a.mirror,assumptions='Observed support,fixed corrections,exchangeable blocks;not validated causal or population effects')
 if a.mirror:receipt['local_export_replacements']=mirror()
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8');print(pd.DataFrame(reports).to_string(index=False));print(pd.DataFrame(rows).to_string(index=False))

def selftest():
 idx=pd.date_range('2024-06-03',periods=52*168,freq='h',tz='America/New_York');we=np.asarray(idx.dayofweek>=5);week=np.asarray((idx.tz_localize(None).normalize()-pd.Timestamp('1970-01-05')).days//7)
 T=10+.4*(~we);R=T-pd.Series(T).groupby([idx.month,idx.hour]).transform('mean').to_numpy();D=3+R
 assert lineage(T+D,T,D)['matches'] and not lineage(T+D,T,D+.1)['matches']
 _,z=compare(D,R,we,week,4000);assert np.max(np.abs(z['legacy_extra_reference_weekly']))<1e-12 and np.min(z['single_reference_weekly_raw'])>.35
 _,c=compare(np.full(len(T),3.),R,we,week,1000);assert np.allclose(c['retained_hours_level_difference'],3) and np.allclose(c['single_reference_weekly_raw'],0)
 report={'synthetic_only':True,'single_reference_weekly_median':float(np.median(z['single_reference_weekly_raw'])),'extra_reference_max_abs':float(np.max(np.abs(z['legacy_extra_reference_weekly']))),'constant_level_difference':3,'constant_weekly_difference':0,'lineage_mismatch_rejected':True}
 print(json.dumps(report,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',default='hh_hourly_v2.csv');p.add_argument('--B',type=int,default=2000);p.add_argument('--selftest',action='store_true');p.add_argument('--mirror',action='store_true');a=p.parse_args()
 if a.B<100:raise ValueError('At least100 draws required')
 selftest() if a.selftest else run(a)
