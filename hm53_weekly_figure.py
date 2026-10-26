"""HM53: redraw unchanged legacy summaries; no refit, no stacked medians."""
from pathlib import Path
import argparse,hashlib,json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import hh_style

def verify(p,pin):
 b=Path(p).read_text(encoding='utf-8').encode()
 h=hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()
 if h!=pin:raise ValueError('Input changed: '+str(p))
def draw(A,E,out):
 hh_style.apply();plt.rcParams.update({'font.size':8,'axes.labelsize':8,'xtick.labelsize':8,'ytick.labelsize':8,'legend.fontsize':8,'axes.titlesize':9})
 fig=plt.figure(figsize=(7.2,4.9));gs=fig.add_gridspec(2,2,height_ratios=[1,1.8],hspace=.72,wspace=.38)
 ax=fig.add_subplot(gs[0,0]);bx=fig.add_subplot(gs[0,1]);cx=fig.add_subplot(gs[1,:])
 for i,k in enumerate(['og','wv','hh','ty']):
  r=A.set_index('series').loc[k];colour=hh_style.GREY if k=='ty' else hh_style.RUST
  ax.errorbar(i,r.A,yerr=[[r.A-r.lo],[r.hi-r.A]],fmt='o',color=colour,capsize=3,lw=1.2)
 ax.set(xticks=range(4),xticklabels=['OG','WV','HH','TY'],ylabel='PM₂.₅ contrast (µg m⁻³)',title='(a) Receptor weekly contrasts')
 ax.axhline(0,color=hh_style.INK,lw=.7)
 for i,k in enumerate(['510649','510107','510129']):
  r=A.set_index('series').loc[k];bx.errorbar(i,r.A,yerr=[[r.A-r.lo],[r.hi-r.A]],fmt='s',color=hh_style.NAVY,capsize=3,lw=1.2)
 bx.set(xticks=range(3),xticklabels=['0649','0107','0129'],ylabel='Heavy-count contrast (SD)',title='(b) Counted-road weekly contrasts',ylim=(0,1.4))
 bx.axhline(0,color=hh_style.INK,lw=.7)
 order=[(s,r) for s in ['og','wv','hh'] for r in ['510649','510107','510129']]
 e=E.set_index(['receptor','road']).loc[order].reset_index();y=np.arange(len(e))
 cx.errorbar(e.whole,y-.2,xerr=[e.whole-e.lo,e.hi-e.whole],fmt='o',color=hh_style.INK,ms=3,capsize=2,lw=.9,label='Whole: median and 95% interval')
 cx.errorbar(e.profile_part,y,xerr=[e.profile_part-e.profile_lo,e.profile_hi-e.profile_part],fmt='^',color=hh_style.RUST,ms=4,capsize=2,lw=.8,label='Profile: median and 95% interval')
 cx.scatter(e.mean_part,y+.2,color=hh_style.NAVY,s=16,marker='s',label='Mean: median only')
 cx.set(yticks=y,yticklabels=[s.upper()+' · '+r[-4:] for s,r in zip(e.receptor,e.road)],xlabel='E6 contribution (µg m⁻³ per count SD)',title='(c) E6 components',xlim=(-.62,.45),xticks=[-.6,-.4,-.2,0,.2,.4])
 cx.invert_yaxis();cx.axvline(0,color=hh_style.INK,lw=.7);cx.legend(loc='upper center',bbox_to_anchor=(.5,-.27),ncol=2,handlelength=1.5,columnspacing=1.4)
 fig.subplots_adjust(left=.13,right=.97,top=.93,bottom=.19)
 fig.savefig(out);fig.savefig(str(Path(out).with_suffix('.png')),dpi=160);plt.close(fig)
 row=hh_style.audit([str(out)])[0]
 if hh_style.flagged(row):raise ValueError('Figure geometry gate failed; do not integrate')
 return row
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--amplitude',default='met/weekly_amplitude_v1_abclean.csv');p.add_argument('--e6',default='met/weekly_structure_e6_v1.csv');p.add_argument('--out',default='fig_weekly_cycle_HM53.pdf');a=p.parse_args()
 verify(a.amplitude,'48402da2077363022ac103041d7896cbad371374');verify(a.e6,'8f4858e9aa3a1d153f32f75c7f007b013db227ff')
 A=pd.read_csv(a.amplitude,dtype={'series':str});E=pd.read_csv(a.e6,dtype={'road':str})
 if len(A)!=7 or len(E)!=9 or A.series.duplicated().any() or E.duplicated(['road','receptor']).any():raise ValueError('Input schema or identities differ')
 print(json.dumps(draw(A,E,a.out),indent=2))
