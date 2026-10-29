"""Single FEM figure owner:v2 paired Bayesian contrasts from the maintained producer."""
from pathlib import Path
import argparse,json
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import hh_style

def draw(out='fig_femrecon.pdf',met='met'):
 base=Path(met)/'fem_reconcile_v2';receipt=json.loads((base/'execution.json').read_text(encoding='utf-8'))
 if receipt.get('status')!='PAIRED_BAYESIAN_FUNCTIONALS_COMPUTED':raise ValueError('No completed paired FEM calculation')
 r=pd.read_csv(base/'paired_bayes_v2.csv');r=r[(r.basis=='pm25loc')&(r.comparison=='post26_minus_ctrl25')&(r.min_hours==1)]
 if r.duplicated(['receptor','block_days']).any():raise ValueError('Duplicate figure cells')
 hh_style.apply();plt.rcParams.update({'font.size':8,'axes.labelsize':8,'xtick.labelsize':8,'ytick.labelsize':8,'axes.titlesize':9,'legend.fontsize':8})
 fig,(a,b)=plt.subplots(1,2,figsize=(7.2,3.1),gridspec_kw={'wspace':.42});fig.subplots_adjust(left=.085,right=.985,top=.85,bottom=.28)
 def mark(ax,row,prefix,y,colour,mk):
  v=np.array([row[prefix+'_median'],row[prefix+'_lo95'],row[prefix+'_hi95']],float)
  if not np.isfinite(v).all():return False
  ax.errorbar(v[0],y,xerr=[[v[0]-v[1]],[v[2]-v[0]]],fmt=mk,color=colour,ms=5,capsize=3,lw=1.1,mfc='white' if mk=='s' else colour)
  return True
 for y,site in enumerate(['og','hh','wv']):
  x=r[r.receptor==site].set_index('block_days')
  if 4 not in x.index or 7 not in x.index:raise ValueError('Missing block sensitivity rows')
  good=mark(a,x.loc[4],'sensor',y-.13,hh_style.NAVY,'o');good2=mark(a,x.loc[4],'fem',y+.13,hh_style.GREY,'s')
  if not(good and good2):a.text(.03,y,'Insufficient support',transform=a.get_yaxis_transform(),fontsize=8)
  marked=False
  for L,dy,mk in [(4,-.12,'o'),(7,.12,'s')]:
   marked=mark(b,x.loc[L],'difference',y+dy,hh_style.RUST,mk) or marked
  if not marked:b.text(.03,y,'Insufficient support',transform=b.get_yaxis_transform(),fontsize=8)
 for ax in [a,b]:
  ax.axvline(0,color=hh_style.INK,lw=.7);ax.set_yticks(range(3));ax.set_yticklabels(['OG','HH','WV']);ax.set_ylim(2.5,-.5);ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(4))
 a.set_title('(a) Paired changes');b.set_title('(b) Difference in changes')
 a.set_xlabel('Change in excess (µg m⁻³)');b.set_xlabel('Sensor change − FEM change (µg m⁻³)')
 handles=[Line2D([],[],color=hh_style.NAVY,marker='o',ls='none',label='Sensor'),Line2D([],[],color=hh_style.GREY,marker='s',mfc='white',ls='none',label='Paired FEM'),Line2D([],[],color=hh_style.RUST,marker='o',ls='none',label='4-day blocks'),Line2D([],[],color=hh_style.RUST,marker='s',mfc='white',ls='none',label='7-day blocks')]
 fig.legend(handles=handles,loc='lower center',bbox_to_anchor=(.5,.02),ncol=4,frameon=False)
 try:rows=hh_style.save_checked(fig,Path(out).with_suffix(''))
 finally:plt.close(fig)
 return rows
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',default='fig_femrecon.pdf');p.add_argument('--met',default='met');a=p.parse_args();draw(a.out,a.met)
