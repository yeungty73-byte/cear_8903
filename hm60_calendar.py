"""HM60: calendar-weight sensitivity and guarded manuscript integration."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys
import numpy as np
import pandas as pd
BASE=Path('met/hm60_calendar')
HPIN='3b295576c0d87557a82feae4f6b5d75931b2c72e'
RPIN='2cf723a6108d1149c53350af2b0c3198957a4a37'
TPIN='e432380391c6af86bb07be007bab837d9fc872fb1d04f846d8c2a3cfd6902844'
PAIRS=[('ogeecheeton','tybee'),('woodville','tybee'),('hudson','tybee'),('ogeecheeton','woodville')]
READING='\n## HM60 calendar weighting and manuscript milestone\n\nBarkjohn et al.(2021),DOI10.5194/amt-14-4617-2021,subsection Subsetting the Iowa dataset in repository full-text blobc67f38d7113c569f5ab838ce16b47b44d249dcc1. Selected extraction-page3 paragraphs processed natively:10 graph nodes,3 PMI edges,radius1.820,three paragraphs covering4 phrases. Their deliberate rebalancing and comparison of meteorological distributions motivate examining our observation weights. Equal-year-month standardization below is our sensitivity specification,not a method attributed to that paper. No national RMSE is used as a local calibration prior.\n'
METHOD='\n## HM60 calendar standardization and paper integration\n\nKeep HM58-HM59. Input hourly blob3b295576c0d87557a82feae4f6b5d75931b2c72e;HM59 contrasts blob2cf723a6108d1149c53350af2b0c3198957a4a37. Use builder-finite nonsmoke observations,strict paired inputs,and only months fully spanned by the nominal timestamp panel. Do not impute missing months. Pairwise and all-four masks define separate observed populations. Within each mask,each retained year-month has equal target weight for the calendar-standardized sensitivity. Original observed-hour weighting is retained beside it. Shared positive calendar-block weights re-estimate month means and paired outcomes;winter-minus-summer and spring-minus-summer use the same draws. No independent-interval subtraction.\n\nMissing months,days and blocks per month,year coverage and fraction of equal-month target in single-block months are exposed. Different seasons can represent different years;equal observed-month weighting does not solve that identification problem. Some month means freeze under reweighting;do not treat resulting intervals as calibrated. Fixed sensor corrections;spatial representativeness and missingness unvalidated. Constant differential calibration bias cancels only from contrasts using the same additive bias in both seasons.\n\nManuscript milestone adds HM59 matched-level results and HM60 calendar sensitivity in native derivations and striped tables;no existing numerical result is overwritten. Source hash and insertion anchors guarded. Compile after hygiene;rendered review remains required before mirroring this new manuscript. Current shared PDF stays untouched until that review. This is a development checkpoint,not a release certification.\n'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,pin):
 b=p.read_text(encoding='utf-8').encode()
 if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!=pin:raise ValueError('Input changed: '+str(p))
 return pd.read_csv(p)
def posterior(delta,months,week,bw,B):
 delta=np.asarray(delta,float);months=np.asarray(months)
 if not len(delta) or not np.isfinite(delta).all():raise ValueError('No finite paired support')
 blocks,bi=np.unique(np.asarray(week)//bw,return_inverse=True);mm,mi=np.unique(months,return_inverse=True);K,J=len(blocks),len(mm)
 if K<4:raise ValueError('FEWER_THAN_FOUR_BLOCKS')
 n=np.zeros((K,J));s=n.copy();np.add.at(n,(bi,mi),1);np.add.at(s,(bi,mi),delta)
 W=np.random.default_rng(60).exponential(size=(B,K));dn=W@n;sn=W@s;mu=sn/dn
 observed=sn.sum(1)/dn.sum(1);equal=mu.mean(1)
 values={'observed_hours':observed,'equal_observed_months':equal,'equal_minus_observed':equal-observed}
 season=np.array(['DJF' if int(m[-2:]) in [12,1,2] else 'MAM' if int(m[-2:]) in [3,4,5] else 'JJA' if int(m[-2:]) in [6,7,8] else 'SON' for m in mm])
 for a,b in [('DJF','JJA'),('MAM','JJA')]:
  if (season==a).any() and (season==b).any():values[a+'_minus_'+b]=mu[:,season==a].mean(1)-mu[:,season==b].mean(1)
 rows=[];single=(n>0).sum(0)==1
 for name,z in values.items():
  lo,med,hi=np.quantile(z,[.025,.5,.975]);active=np.ones(J,bool) if name not in ['DJF_minus_JJA','MAM_minus_JJA'] else np.isin(season,[name[:3],'JJA']);ka=int((n[:,active].sum(1)>0).sum());rows.append(dict(estimand=name,median=float(med),lo95=float(lo),hi95=float(hi),pr_positive=None if np.max(np.abs(z))<1e-10 else float((z>0).mean()),degenerate=bool(np.ptp(z)<1e-10),blocks=ka,months=int(active.sum()),hours=int(n[:,active].sum()),block_weeks=bw,single_block_month_fraction=float(single[active].mean()),status='CONDITIONAL_ONLY_NO_PHYSICAL_VERDICT' if ka>=8 else 'FEW_BLOCKS_NO_VERDICT'))
 support=pd.DataFrame(dict(month=mm,hours=n.sum(0).astype(int),blocks=(n>0).sum(0),season=season,year=[m[:4] for m in mm],equal_weight=1/J))
 return rows,support,values

def analyse(h,B):
 idx=pd.to_datetime(h.hour_utc,utc=True,errors='raise')
 if idx.isna().any() or idx.duplicated().any():raise ValueError('Invalid timestamps')
 h=h.copy();h.index=pd.DatetimeIndex(idx);h=h.sort_index();loc=h.index.tz_convert('America/New_York');ym=np.asarray(loc.strftime('%Y-%m'));complete=[]
 for mo in sorted(set(ym)):
  period=pd.Period(mo,freq='M');start=period.start_time.tz_localize('America/New_York');end=(period+1).start_time.tz_localize('America/New_York')
  if loc.min()<=start and loc.max()>=end-pd.Timedelta(hours=1) and int((ym==mo).sum())==len(pd.date_range(start,end,freq='h',inclusive='left')):complete.append(mo)
 smoke=h.smoke.astype(str).str.strip().str.lower().map({'true':True,'false':False,'1':True,'0':False,'1.0':True,'0.0':False})
 if smoke.isna().any():raise ValueError('Unknown smoke flag')
 allowed=(~smoke.to_numpy(bool))&np.isin(ym,complete)
 V={s:pd.to_numeric(h['pm25_'+s],errors='raise').to_numpy(float) for s in ['ogeecheeton','woodville','hudson','tybee']};all4=np.logical_and.reduce([np.isfinite(v) for v in V.values()]);week=np.asarray((loc.tz_localize(None).normalize()-pd.Timestamp('1970-01-05')).days//7)
 rows=[];supports=[];missing=[]
 for a,b in PAIRS:
  for mode in ['pairwise','all_four']:
   keep=allowed&(np.isfinite(V[a])&np.isfinite(V[b]) if mode=='pairwise' else all4)
   meta=dict(pair=a+'-'+b,support=mode,support_sha256=sha(np.asarray(h.index.asi8[keep],dtype='<i8').tobytes()))
   for mo in complete:missing.append(dict(**meta,month=mo,paired_hours=int((keep&(ym==mo)).sum())))
   for bw in [1,2,4]:
    try:r,s,z=posterior(V[a][keep]-V[b][keep],ym[keep],week[keep],bw,B)
    except ValueError as e:rows.append(dict(**meta,block_weeks=bw,status=str(e)));continue
    for x in r:rows.append(dict(**meta,**x))
    for k,v in meta.items():s[k]=v
    s['days']=[int(pd.DatetimeIndex(loc[keep&(ym==mo)]).normalize().nunique()) for mo in s['month']];s['block_weeks']=bw;supports.extend(s.to_dict('records'))
 return pd.DataFrame(rows),pd.DataFrame(supports),pd.DataFrame(missing)

def section(old,new):
 names={'ogeecheeton-tybee':'og--ty','woodville-tybee':'wv--ty','hudson-tybee':'hh--ty','ogeecheeton-woodville':'og--wv'}
 lines=[r'\goalsubsub{8.4.7\ \ Receptor levels and calendar sensitivity}{8.4.7 --- Receptor levels and calendar sensitivity}\label{sec:levels}',r'\begin{derivation}{Level, cycle and observation support}\phantomsection\label{dr:levels}',r'\dgoal{Distinguish retained-hour concentration differences from weekly changes and source attribution.}',r'\dlw{\textsc{Pair.} $D_{ab,t}=C_{a,t}-C_{b,t}$ on jointly observed hours.}{No second reference subtraction.}',r'\dlw{\textsc{Level.} $\Delta_{ab}=\operatorname{Mean}(D_{ab,t})$.}{\tabref{tab:levels60}; fixed corrections and observed support.}',r'\dlw{\textsc{Cycle.} $A_{ab}=\operatorname{Mean}_{\rm weekday}(D_{ab})-\operatorname{Mean}_{\rm weekend}(D_{ab})$.}{A small cycle difference does not establish a small level difference.}',r'\dlw{\textsc{Calendar.} For observed year-months $\mathcal M$, let $\mu_m^{(w)}$ be their paired means under shared block weights.}{The calendar sensitivity excludes partial boundary months and retains finite nonsmoke pairs without the weekly-completeness restriction of the preceding table. Absent months are not imputed.}',r'\dlw{\textsc{Targets.} $\Delta_{\rm equal}^{(w)}=\frac{1}{|\mathcal M|}\sum_{m\in\mathcal M}\mu_m^{(w)}$.}{Observed-hour weighting remains beside this equal-month sensitivity in \tabref{tab:calendar60}.}',r'\dlw{\textsc{Season.} $\Theta^{(w)}=\Delta_{\rm DJF}^{(w)}-\Delta_{\rm JJA}^{(w)}$.}{Shared draws, not subtraction of independent interval endpoints; seasons may represent different years.}',r'\dlw{\textsc{Restriction.} Empirical support, block exchangeability, calibration and spatial representation remain conditions.}{Neither a receptor contrast nor calendar standardization identifies freight emissions or a population-wide causal effect. \cite{barkjohn2021}\dqed}',r'\end{derivation}',r'\begin{table*}[tp]\centering\footnotesize',r'\caption{Matched receptor level and weekly differences in $\mu\mathrm{g\,m^{-3}}$. Comparison: pairwise and all-four support, one-week blocks, builder-finite mask. Rule: common hours and shared weights; the sensitivity outputs do not discharge calibration or causal assumptions. Judgement: the level contrasts and weekly contrasts support different statements; an unresolved weekly contrast does not establish no level disparity. \tabback{sec:levels}{8.4.7\ Receptor levels}}\label{tab:levels60}',r'\stripesmetx\renewcommand{\arraystretch}{1.10}\begin{tabular}{@{}llrll@{}}\toprule',r'\headrow Pair & Support & Hours & Level median [95\%] & Weekly median [95\%]\\\midrule']
 for pair in names:
  for support in ['pairwise','all_four']:
   q=old[(old.pair==pair)&(old.support==support)&(old['mask']=='builder_finite')&(old.season=='ALL')&(old.block_weeks==1)]
   a=q[q.estimand=='level_a_minus_b'];b=q[q.estimand=='weekly_a_minus_b']
   if len(a)!=1 or len(b)!=1:raise ValueError('HM59 table rows ambiguous')
   a=a.iloc[0];b=b.iloc[0];fmt=lambda r:f"{r['median']:.3f} [{r['lo95']:.3f}, {r['hi95']:.3f}]"
   lines.append(f'{names[pair]} & '+('pairwise' if support=='pairwise' else 'all four')+f' & {int(a['hours'])} & {fmt(a)} & {fmt(b)} '+chr(92)*2)
 lines += [r'\bottomrule\end{tabular}\end{table*}',r'\begin{table*}[tp]\centering\footnotesize',r'\caption{Calendar-target sensitivity of paired PM$_{2.5}$ levels, $\mu\mathrm{g\,m^{-3}}$. Comparison: observed-hour and equal observed-year-month targets on the same retained hours, one-week blocks. Rule: preserve missing-month and single-block limitations. Judgement: differences between the two target summaries remain conditional on the observed months; neither target resolves missing periods or calibration bias. \tabback{sec:levels}{8.4.7\ Receptor levels}}\label{tab:calendar60}',r'\stripesmetx\renewcommand{\arraystretch}{1.10}\begin{tabular}{@{}llrll@{}}\toprule',r'\headrow Pair & Support & Months & Observed-hour median [95\%] & Equal-month median [95\%]\\\midrule']
 for pair in names:
  for support in ['pairwise','all_four']:
   q=new[(new.pair==pair)&(new.support==support)&(new.block_weeks==1)]
   a=q[q.estimand=='observed_hours'];b=q[q.estimand=='equal_observed_months']
   if len(a)!=1 or len(b)!=1:raise ValueError('Calendar table rows unavailable')
   a=a.iloc[0];b=b.iloc[0];fmt=lambda r:f"{r['median']:.3f} [{r['lo95']:.3f}, {r['hi95']:.3f}]"
   lines.append(f'{names[pair]} & '+('pairwise' if support=='pairwise' else 'all four')+f' & {int(a['months'])} & {fmt(a)} & {fmt(b)} '+chr(92)*2)
 lines += [r'\bottomrule\end{tabular}\end{table*}',r'\noindent\footnotesize og: Ogeecheeton; wv: Woodville; hh: Hudson Hill; ty: Tybee. Calibration evidence requires true collocation, not proximity alone \cite{barkjohn2021}. Monthly coverage and seasonal joint contrasts: \repofile{met/hm60_calendar/contrasts.csv} and \repofile{met/hm60_calendar/month_coverage.csv}.\par\normalsize']
 return '\n'.join(lines)+'\n'
def patch(t,body):
 begin='% HM60_BEGIN';end='% HM60_END';payload=begin+'\n'+body+end+'\n'
 if begin in t:
  m=re.search(re.escape(begin)+'.*?'+re.escape(end)+'\n',t,re.S)
  if not m or m.group()!=payload:raise ValueError('Existing HM60 differs')
  return t
 if sha(t.encode())!=TPIN:raise ValueError('Manuscript changed since inspected HM54')
 anchor=r'\mappedsubsection{8.5\ \ Bayesian attribution}'
 if t.count(anchor)!=1:raise ValueError('Insertion anchor differs')
 return t.replace(anchor,payload+'\n'+anchor,1)
def main(a):
 if a.build and not a.apply:raise ValueError('--build requires --apply')
 BASE.mkdir(parents=True,exist_ok=True)
 h=read(Path('hh_hourly_v2.csv'),HPIN);old=read(Path('met/hm59_fixed_support/contrasts.csv'),RPIN)
 R,S,M=analyse(h,a.B)
 for name,d in [('contrasts',R),('month_support',S),('month_coverage',M)]:d.to_csv(BASE/(name+'.csv'),index=False)
 body=section(old,R);f=Path('hh_preliminary_analysis.tex');raw=f.read_bytes();t=raw.decode('utf-8').replace('\r\n','\n');candidate=patch(t,body)
 plans=[]
 for kind,note in [('READING',READING),('METHOD',METHOD)]:
  p=Path('literature')/(kind+'_NOTES_v1.md');s=p.read_text(encoding='utf-8')
  if '## HM60 ' in s:
   if note.strip() not in s:raise ValueError('Note collision')
  else:plans.append((p,note))
 receipt=dict(input_blob=HPIN,HM59_blob=RPIN,B=a.B,seed=60,applied=False,compiled=False,visual_QA=False,mirror_pending=True,candidate_sha256=sha(candidate.encode()))
 if a.apply:
  if not Path('.git').is_dir():raise ValueError('Canonical repository required')
  back=Path('.git/hm60_backup');back.mkdir(exist_ok=True)
  if candidate!=t:
   b=back/(sha(raw)+'.tex')
   if not b.exists():b.write_bytes(raw)
   f.write_bytes(candidate.replace('\n','\r\n' if b'\r\n' in raw else '\n').encode())
  for p,note in plans:
   with p.open('a',encoding='utf-8') as stream:stream.write(note)
  receipt['applied']=True
 (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if a.build:
  if not a.apply:raise ValueError('--build requires --apply')
  for i in [1,2]:
   for label,cmd in [('hygiene',[sys.executable,'hh_tex_hygiene.py']),('compile',['pdflatex','-halt-on-error','-interaction=nonstopmode',str(f)])]:
    with (BASE/f'{label}{i}.txt').open('w',encoding='utf-8') as stream:subprocess.run(cmd,stdout=stream,stderr=subprocess.STDOUT,check=True)
  pdf=f.with_suffix('.pdf');log=(BASE/'compile2.txt').read_text(encoding='utf-8',errors='replace');match=re.search(r'Output written on .*? \((\d+) pages?, (\d+) bytes\)',log)
  if not match or int(match[2])!=pdf.stat().st_size:raise ValueError('PDF completion mismatch')
  receipt.update(compiled=True,pages=int(match[1]),pdf_bytes=pdf.stat().st_size,pdf_sha256=sha(pdf.read_bytes()),source_sha256=sha(f.read_text(encoding='utf-8').encode()))
  L=f.with_suffix('.log').read_text(encoding='utf-8',errors='replace').splitlines();lines=f.read_text(encoding='utf-8').splitlines();c=[]
  for i,l in enumerate(L):
   if re.search(r'Warning:|Overfull|Underfull|^!',l):
    block='\n'.join(L[max(0,i-1):i+5]);c.append(block)
    for n in set(map(int,re.findall(r'(?:input line|at lines?)\s+(\d+)',block))):c.append('\n'.join(f'{j+1}: {lines[j]}' for j in range(max(0,n-3),min(len(lines),n+2))))
  (BASE/'warning_context.txt').write_text('\n\n'.join(c) or 'No matched warnings.',encoding='utf-8');receipt['warning_review_pending']=bool(c)
  (BASE/'execution.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 print(R[(R.block_weeks==1)&R.estimand.isin(['observed_hours','equal_observed_months','DJF_minus_JJA'])].to_string(index=False));print(json.dumps(receipt,indent=2))
def selftest():
 months=np.array(['2025-01']*24+['2025-07']*72);week=np.repeat(np.arange(8),12);y=np.r_[np.ones(24)*3,np.ones(72)]
 r,s,z=posterior(y,months,week,1,300)
 assert np.allclose(z['equal_observed_months'],2) and np.allclose(z['DJF_minus_JJA'],2)
 _,_,shift=posterior(y-1.25,months,week,1,300)
 assert np.allclose(shift['equal_observed_months'],z['equal_observed_months']-1.25) and np.allclose(shift['DJF_minus_JJA'],z['DJF_minus_JJA'])
 assert (s.blocks>1).all()
 _,single,_=posterior(np.ones(8),np.array(['2025-%02d'%i for i in range(1,9)]),np.arange(8),1,100);assert (single.blocks==1).all()
 print('PASS equal-month functional,joint seasonal contrast,constant bias cancellation,single-block diagnostic. Synthetic only.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');p.add_argument('--apply',action='store_true');p.add_argument('--build',action='store_true');p.add_argument('--B',type=int,default=2000);a=p.parse_args()
 if a.B<100:raise ValueError('At least100 draws')
 selftest() if a.selftest else main(a)
