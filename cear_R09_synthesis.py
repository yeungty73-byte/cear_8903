'''R09 verifies R08 draws and stages synthesis; no refit or manuscript promotion.'''
from pathlib import Path
import hashlib,json
import numpy as np,pandas as pd
OUT=Path('met/R09_synthesis')
BASE=Path('met/field_weight_R08_exec')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ratios(S):
 if S.duplicated(['source','model','block_days']).any():raise ValueError('Duplicate summary rows')
 P=S.pivot(index=['source','block_days'],columns='model',values=['supnorm_q95_SD','bottleneck_q95_SD','long_bars_above_2q'])
 if P.isna().any().any():raise ValueError('Unpaired model rows')
 R=pd.DataFrame(index=P.index)
 for field,label in [('supnorm_q95_SD','field_ratio'),('bottleneck_q95_SD','diagram_ratio')]:
  if not (P[field]['background']>0).all():raise ValueError('Undefined ratio')
  R[label]=P[field]['quadratic_1.0']/P[field]['background']
 R['background_screen']=P['long_bars_above_2q']['background'];R['quadratic_screen']=P['long_bars_above_2q']['quadratic_1.0']
 return R.reset_index()
def audit(root,expected=24):
 root=Path(root);S=pd.read_csv(root/'summary.csv');sources=sorted(S.source.unique());results=[];checked=[dict(path=str(root/'summary.csv'),sha256=sha(root/'summary.csv'))]
 if len(sources)!=expected or len(S)!=4*expected:raise ValueError('Incomplete summaries')
 for source in sources:
  stem=Path(source).stem;meta_path=root/(stem+'_case.json');checked.append(dict(path=str(meta_path),sha256=sha(meta_path)));meta=json.loads(meta_path.read_text());files={Path(p.replace('\\','/')).name:h for p,h in meta['files'].items()};wanted={stem+'_'+s+'.csv' for s in ['draws','summary','predictions']}
  if set(files)!=wanted:raise ValueError('Unexpected cached file set')
  for name,h in files.items():
   p=root/name;b=p.read_bytes();lf=b.replace(b'\r\n',b'\n')
   if h not in [hashlib.sha256(x).hexdigest() for x in [b,lf,lf.replace(b'\n',b'\r\n')]]:raise ValueError('Changed cached file: '+name)
   checked.append(dict(path=str(p),sha256=sha(p)))
  D=pd.read_csv(root/(stem+'_draws.csv'));P=pd.read_csv(root/(stem+'_predictions.csv'),parse_dates=['day']);case=S[S.source.eq(source)]
  if len(D)!=800 or P.day.isna().any() or P.day.duplicated().any() or not np.isfinite(P[['y','background','quadratic_1.0']].to_numpy()).all():raise ValueError('Bad case shape')
  cached=pd.read_csv(root/(stem+'_summary.csv'));pd.testing.assert_frame_equal(case.sort_values(['model','block_days']).reset_index(drop=True),cached.sort_values(['model','block_days']).reset_index(drop=True),check_dtype=False)
  if set(zip(case.model,case.block_days))!={(m,L) for m in ['background','quadratic_1.0'] for L in [14,28]} or not case.test_days.eq(len(P)).all():raise ValueError('Unexpected case settings')
  if not np.isfinite(D[['supnorm_SD','bottleneck_SD']].to_numpy()).all() or not ((D.bottleneck_SD>=0)&(D.bottleneck_SD<=D.supnorm_SD+1e-8)).all():raise ValueError('Draw stability failed')
  for r in case.itertuples():
   d=D[D.model.eq(r.model)&D.block_days.eq(r.block_days)]
   if len(d)!=200 or set(d.draw)!=set(range(200)):raise ValueError('Draw index mismatch')
   if not np.allclose([d.supnorm_SD.quantile(.95),d.bottleneck_SD.quantile(.95)],[r.supnorm_q95_SD,r.bottleneck_q95_SD],rtol=1e-9,atol=1e-10):raise ValueError('Quantile reproduction failed')
  e0=(P.background-P.y).to_numpy();e1=(P['quadratic_1.0']-P.y).to_numpy();rm0=float(np.sqrt(np.mean(e0**2)));rm1=float(np.sqrt(np.mean(e1**2)))
  results.append(dict(source=source,last_fold_days=len(P),background_RMSE=rm0,quadratic_RMSE=rm1,last_fold_RMSE_gain_pct=100*(1-rm1/rm0) if rm0>0 else np.nan))
 for item in checked:
  if sha(item['path'])!=item['sha256']:raise ValueError('Input changed during audit')
 return S,ratios(S).merge(pd.DataFrame(results),on='source',validate='many_to_one'),pd.DataFrame(checked)
def chart(R,path):
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 A=R[R.source.str.contains('_F8_')].copy();A['case']=A.source.str.replace('_F8_daily.csv','',regex=False);cases=sorted(A['case'].unique());fig,axes=plt.subplots(1,2,figsize=(7.2,6.4),sharey=True)
 for ax,col,title in zip(axes,['field_ratio','diagram_ratio'],['Fitted-field deviation','H0 diagram displacement']):
  for L,color,marker in [(14,'#93286B','o'),(28,'#2B3F7A','s')]:
   V=A[A.block_days.eq(L)].set_index('case').loc[cases];ax.scatter(V[col],np.arange(len(cases)),color=color,marker=marker,label=f'{L}-day blocks',s=25)
  ax.axvline(1,color='#777777',ls=':',lw=1);ax.set_title(title,fontsize=10);ax.set_xlabel('Quadratic / background q95',fontsize=8);ax.tick_params(labelsize=8);ax.spines[['top','right']].set_visible(False)
 axes[0].set_yticks(np.arange(len(cases)),[x.replace('_',' ').upper() for x in cases]);axes[0].invert_yaxis();axes[1].legend(fontsize=7,loc='lower right');fig.suptitle('Conditional sensitivity of the fitted response',fontsize=12)
 fig.text(.025,.025,'200 block-weight draws; last forward training fold; fixed full-design k=12 graph.\nF8/F9 collapsed only after equality checks. Ratios above 1 mean larger perturbation.\nConditional reweighting summaries: not population confidence or independent trials.',fontsize=7)
 fig.tight_layout(rect=(0,.105,1,.95));fig.savefig(path);plt.close(fig)
def panel(R):
 A=R[R.source.str.contains('_F8_')&R.block_days.eq(28)].sort_values('source');lines=[]
 for r in A.itertuples():
  road,site,pollutant,_=r.source.replace('_daily.csv','').split('_');lines.append(f'{road} & {site} & {pollutant} & {r.field_ratio:.2f} & {r.diagram_ratio:.2f} & {r.last_fold_RMSE_gain_pct:.2f} '+r'\\')
 return r'''\subsection{Prediction and conditional field sensitivity}
\label{sec:r09synthesis}
\begin{derivation}{Keep the inferential targets distinct}
\textsc{Object.} Both fields use the same last-fold training observations and graph. Prediction losses use their common subsequent test dates.

\textsc{Comparison.} Ratios compare quadratic and background 0.95 perturbation quantiles. They describe the specified block-weight distribution, not a population posterior. The point-process construction in \cite{r07maroulas2020} requires its own observation model and independence assumptions; it is not implemented by these weights.

\textsc{Rule.} Retain both block lengths and all cases. F8 and F9 are collapsed for display only after equality checks; overlapping road supports do not become independent replications. Failure of the sufficient long-bar screen does not prove absence of topology.

\textsc{Conclusion.} Structural sensitivity and realized predictive loss are separate assessments. The stability bound does not make a field-sensitive predictor inaccurate, or turn a stable fitted feature into a physical mechanism.
\end{derivation}

Table~\ref{tab:r09paired} and Figure~\ref{fig:r09sensitivity} use the same case labels. Positive prediction gain means lower quadratic RMSE on that last test fold; it is not a causal effect or untouched validation.
\begin{table*}[tp]\centering\scriptsize
\caption{Object: paired last-fold results, F8 design, 28-day block weights. Ratios compare quadratic to background perturbation quantiles. Prediction gains use matched test observations. Rule: retain every row without selecting a favourable block length. Judgement: field sensitivity and predictive performance are distinct assessments. \hyperref[sec:r09synthesis]{Return to the derivation.}}
\label{tab:r09paired}\begin{tabular}{lllrrr}\toprule
Road & Site & Pollutant & Field ratio & Diagram ratio & RMSE gain (\%)\\\midrule
'''+ '\n'.join(lines)+r'''\bottomrule\end{tabular}\end{table*}
\begin{figure*}[tp]\centering
\includegraphics[width=.98\textwidth]{met/R09_synthesis/fig_R09_full_sensitivity.pdf}
\caption{Object: conditional fitted-field and diagram displacement ratios. Comparison: 14- and 28-day weighting blocks on the fixed graph. Rule: ratios above one indicate larger quadratic perturbation, not population uncertainty or poorer prediction. Judgement: fitted-shape sensitivity cannot be omitted from interpretation. \hyperref[sec:r09synthesis]{Return to the derivation.}}
\label{fig:r09sensitivity}\end{figure*}
'''
def main():
 import cear_R08_runlane as L
 L.guard();L.git('pull','--rebase','--autostash','origin','main');L.guard();OUT.mkdir(parents=True,exist_ok=True);before={k:(Path('literature')/(k+'_NOTES_v1.md')).read_bytes() for k in ['METHOD','READING']}
 if json.loads((BASE/'execution.json').read_text())['status']!='R08_EXECUTED':raise ValueError('R08 incomplete')
 S,R,I=audit(BASE);cols=['supnorm_q95_SD','bottleneck_q95_SD','long_bars_above_2q']
 for a in sorted(S.source[S.source.str.contains('_F8_')].unique()):
  b=a.replace('_F8_','_F9_');x=S[S.source.eq(a)].sort_values(['model','block_days']);y=S[S.source.eq(b)].sort_values(['model','block_days'])
  if not np.allclose(x[cols],y[cols],rtol=1e-10,atol=1e-10):raise ValueError('Do not collapse unequal F8/F9 results')
 L.csv(OUT/'verified_inputs.csv',I);L.csv(OUT/'paired_results.csv',R);L.reading(OUT);chart(R,OUT/'fig_R09_full_sensitivity.pdf');L.write(OUT/'R09_panel.tex',panel(R).encode())
 L.js(OUT/'execution.json',dict(status='R09_AUDIT_AND_SYNTHESIS_COMPLETE',cases=24,draw_rows_verified=19200,new_fits=False,TeX_promoted=False,population_confidence=False))
 addition=('\n\n## R09_FULL_CASE_SYNTHESIS\n\nVerified all R08 cached draw, summary and prediction files and recomputed both 0.95 perturbation quantiles. Paired last-fold prediction scores and sensitivity ratios: met/R09_synthesis/paired_results.csv. F8/F9 equality was checked before display collapse; no independence across roads is assumed. Native Maroulas reading examined M1-M3 and Theorem 3.1; the local pass reruns established Chazal graph/radius reading. No point-process posterior or population confidence is claimed. TeX panel and PDF figure staged only; R07 warnings and visual review remain unresolved.\n').encode()
 for kind in ['METHOD','READING']:
  p=Path('literature')/(kind+'_NOTES_v1.md');old=p.read_bytes()
  if old!=before[kind]:raise ValueError('Concurrent master-note edit')
  if b'## R09_FULL_CASE_SYNTHESIS' not in old:L.write(p,old+addition)
  elif addition not in old.replace(b'\r\n',b'\n'):raise ValueError('Notes collision')
 L.publish_files([str(OUT),'literature/METHOD_NOTES_v1.md','literature/READING_NOTES_v1.md'],'R09 verified draw audit, paired prediction scores and staged TeX synthesis')
 L.git('pull','--rebase','--autostash','origin','main')
 if L.git('diff','--name-only','--diff-filter=U').stdout.strip():raise ValueError('Unresolved working-tree changes')
 L.git('push','origin','HEAD:main');h=L.git('rev-parse','HEAD').stdout.strip();remote=L.git('ls-remote','origin','refs/heads/main').stdout.split()[0]
 if h!=remote:raise ValueError('Remote mismatch')
 print('R09_COMPLETE\nVERIFIED_REMOTE_HEAD='+h)
if __name__=='__main__':main()
