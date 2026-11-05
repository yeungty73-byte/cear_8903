from pathlib import Path
import argparse,ast,hashlib,json,sys,types
import numpy as np
import pandas as pd
BASE='met/MANUSCRIPT_RECONNECT_V2_20261104T224855784512Z/runner_source.py'
ORDER=[('pm_all','All PM hours'),('pm_solar_positive','Positive solar elevation'),('pm_joint_dates','Shared dates'),('pm_no2_any','Any-site NO2 availability'),('pm_no2_all','All-site NO2 availability')]

def summaries(P):
 rows=[]
 for mask,label in ORDER:
  found=[r for r in P['results'] if r.get('mask')==mask and r.get('block_hours')==168 and r.get('status')=='CONDITIONAL_BB_COMPUTED']
  if len(found)!=1:raise ValueError('Missing or duplicate result: '+mask)
  r=found[0];q=r['isolation_margin'];p=float(r['Pr_reference_isolation'])
  if not 0<=p<=1 or not q['q05']<=q['median']<=q['q95']:raise ValueError('Invalid posterior summary')
  rows.append(dict(mask=mask,label=label,hours=int(r['common_hours']),blocks=int(r['n_observed_blocks']),draws=int(r['draws']),probability=p,q05=q['q05'],median=q['median'],q95=q['q95']))
 return pd.DataFrame(rows)

def make_panel(root,dest):
 import matplotlib;matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 import hh_style
 path=root/'met/T39F/selection_posterior.json';raw=path.read_bytes();df=summaries(json.loads(raw))
 hh_style.apply();plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'axes.labelsize':9,'xtick.labelsize':9,'ytick.labelsize':9,'pdf.fonttype':42})
 fig,ax=plt.subplots(figsize=(7.2,3.5));fig.subplots_adjust(left=.34,right=.97,bottom=.21,top=.88)
 y=np.arange(len(df));ax.errorbar(df['median'],y,xerr=np.vstack([df['median']-df.q05,df.q95-df['median']]),fmt='o',color=hh_style.NAVY,capsize=3,lw=1.5)
 ax.axvline(0,color=hh_style.INK,lw=.9,ls='--');ax.set_yticks(y,df.label);ax.invert_yaxis()
 ax.set_xlabel('Isolation margin: reference attachment minus mainland connection')
 lo=min(float(df.q05.min()),0.);hi=max(float(df.q95.max()),0.);pad=max((hi-lo)*.12,.01)
 ax.set_xlim(lo-pad,hi+pad);ticks=np.linspace(lo,hi,5);ax.set_xticks(ticks,[f'{x:.2f}' for x in ticks])
 ax.set_title('Conditional PM2.5 geometry on observed support',fontsize=10);ax.spines[['top','right']].set_visible(False);ax.grid(axis='x',color=hh_style.PARCH,lw=.7);ax.grid(axis='y',visible=False)
 fig.canvas.draw();renderer=fig.canvas.get_renderer()
 for text in fig.findobj(matplotlib.text.Text):
  if not text.get_visible() or not text.get_text().strip():continue
  b=text.get_window_extent(renderer)
  if b.x0<-1 or b.y0<-1 or b.x1>fig.bbox.width+1 or b.y1>fig.bbox.height+1:raise ValueError('Figure text outside canvas: '+text.get_text())
 pdf=dest/'fig_selection_result.pdf';fig.savefig(pdf);fig.savefig(pdf.with_suffix('.png'),dpi=180);plt.close(fig)
 df.to_csv(dest/'selection_result_table.csv',index=False)
 (dest/'selection_result_provenance.json').write_text(json.dumps(dict(source=str(path.relative_to(root)),sha256=hashlib.sha256(raw).hexdigest(),new_fit=False,visual_QA=False),indent=2))
 stem=pdf.relative_to(root).as_posix()
 text=r'\begin{tcolorbox}[breakable,title={Observation selection and the common model},colback=pale,colframe=bbnavy]'+'\n'
 text+=r'\textbf{Objects.} \(\gamma(A)=\tau_r(A)-\tau_M(A)\), with \(\tau_M\) the induced-mainland connection threshold and \(\tau_r\) the first Tybee attachment. The event \(\gamma>0\) means Tybee remains isolated until mainland connection.\par '
 text+=r'\textbf{Rule.} Figure~\ref{fig:selection_result} and Table~\ref{tab:selection_result} use the same stored seven-day block-model results. Intervals are conditional posterior quantiles for each mask, not a paired posterior for differences between masks.\par '
 text+=r'\textbf{Boundary.} Selection changes conditional geometry, not identified freight causation. Block exchangeability remains unverified and substantive grades remain withheld. Source-specific observation operators must preserve the union of usable observations. Concentration geometry is not activity-weighted personal exposure\cite{@@KEY@@}.\end{tcolorbox}'+'\n'
 text+=r'\begin{figure*}[tp]\centering\includegraphics[width=\textwidth]{'+stem+r'}\caption{Object: PM$_{2.5}$ isolation margin. Comparison: observation masks. Rule: dots are posterior medians and bars the 5th--95th percentiles under the seven-day conditional block model. Judgement: broad-support and shared-date summaries differ without establishing freight causation. See Table~\ref{tab:selection_result} and \hyperref[sec:model]{the common-model formulation}.}\label{fig:selection_result}\end{figure*}'+'\n'
 text+=r'\begin{table*}[tp]\centering\small\caption{Object: support and isolation probabilities behind Figure~\ref{fig:selection_result}. Comparison: the same model form on different masks. Rule: probabilities summarize stored draws; zero and one do not imply certainty. Judgement: unequal support prevents automatic transfer to a population contrast. See \hyperref[sec:s86]{the exposure and decision analysis}.}\label{tab:selection_result}\begin{tabular}{lrrrr}\toprule Support & Hours & Blocks & Draws & Isolation probability\\\midrule'+'\n'
 for r in df.itertuples():text+=f'{r.label} & {r.hours} & {r.blocks} & {r.draws} & {r.probability:.4f}'+r'\\'+'\n'
 return text+r'\bottomrule\end{tabular}\end{table*}'+'\n'

def rewrite(source):
 tree=ast.parse(source);found=[n for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='obs' for t in n.targets)]
 if len(found)!=1:raise ValueError('Observation-panel assignment changed')
 n=found[0];lines=source.splitlines(keepends=True);lines[n.lineno-1:n.end_lineno]=[' '*n.col_offset+'obs=make_panel(root,out)\n'];source=''.join(lines)
 if source.count("tag='MANUSCRIPT_RECONNECT_V2_'")!=1:raise ValueError('Review-source version changed')
 return source.replace("tag='MANUSCRIPT_RECONNECT_V2_'","tag='RESULTS_INTEGRATION_'")

def selftest():
 P={'results':[dict(mask=k,block_hours=168,status='CONDITIONAL_BB_COMPUTED',common_hours=300,n_observed_blocks=12,draws=400,Pr_reference_isolation=.5,isolation_margin=dict(q05=-.1,median=0,q95=.1)) for k,_ in ORDER]}
 assert len(summaries(P))==5
 P['results'].append(P['results'][0])
 try:summaries(P);raise AssertionError('Duplicate accepted')
 except ValueError:pass
 return dict(status='PASS',new_model_fit=False,tex_compilation_tested=False)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--selftest',action='store_true');p.add_argument('--publish',action='store_true');a=p.parse_args()
 if a.selftest:print(json.dumps(selftest(),indent=2))
 else:
  root=Path(a.root).resolve();sys.path.insert(0,str(root));source=(root/BASE).read_text(encoding='utf-8');m=types.ModuleType('results_integration');m.__file__=str(Path(__file__).resolve());exec(compile(rewrite(source),str(root/BASE),'exec'),m.__dict__);m.make_panel=make_panel;m.review(root,a.publish)
