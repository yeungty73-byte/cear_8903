"""Figure 24 correction. New review candidate only; canonical manuscript unchanged."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys
TAG='FIG24_STYLE20261109'
BASE='815b64c5ccedb192ae90b15960adb3d5f716b26b249a8a73ba4773c9eeb17f68'
BLOCK='\\begin{figure*}[tp]\\centering\n\\includegraphics[width=.88\\textwidth,height=.25\\textheight,keepaspectratio]{met/FIG24_STYLE20261109/fig24_compact.pdf}\n\\caption{\\textsc{Object:} $\\widetilde\\beta_X$, $[q(0.05),q(0.95)]$, $\\nu=3$; \\textsc{Comparison:} time rule $\\times$ exposure mask; \\textsc{Rule:} common coefficient scale; \\textsc{Verdict:} $\\forall j,\\ q_j(0.05)<0<q_j(0.95)\\ \\not\\Rightarrow\\ \\beta_X=0$; \\tabback{sec:s852}{8.5.2 Counted-road comparisons}}\\label{fig:hn31beta}\\end{figure*}'
def draw(dest):
 import matplotlib;matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 import numpy as np
 import hh_style as s
 s.apply()
 values=np.array([[.04838641284197011,-.008033068406256333,.10217866835598974],[.048073470375953324,-.007785506965997518,.10154399472132444],[.049740358673135796,-.010893881709406323,.10869475991727119],[.02636892524250735,-.03458450402650663,.08382735864471899]])
 fig,ax=plt.subplots(figsize=(6.4,2.65));fig.subplots_adjust(left=.31,right=.97,bottom=.27,top=.80)
 for i,(m,l,u) in enumerate(values):
  c=s.NAVY if i in [0,2] else s.RUST
  ax.errorbar(m,3-i,xerr=[[m-l],[u-m]],fmt='o' if i<2 else 's',mfc='white' if i<2 else c,mec=c,ecolor=c,capsize=3,ms=5.5,lw=1.4)
 ax.set_yticks([3,2,1,0],['Row step; zero fill','Elapsed time; zero fill','Row step; strict mask','Elapsed time; strict mask'],fontsize=9)
 ax.set_xlim(-.04,.12);ax.set_ylim(-.5,3.5);ax.set_xticks(np.arange(-.04,.121,.04));ax.tick_params(axis='x',labelsize=9);ax.grid(axis='y',visible=False)
 ax.axvline(0,color=s.INK,lw=.8,ls=':');ax.set_xlabel(r'$\beta_X$',fontsize=12,labelpad=3);ax.set_title('Counted-road slope',fontsize=11,pad=14)
 fig.text(.31,.045,r'$\nu\;=\;3\qquad [q(0.05),\,q(0.95)]$',fontsize=10,color=s.INK)
 pdf=dest/'fig24_compact.pdf';fig.savefig(pdf);fig.savefig(dest/'fig24_compact.png',dpi=180);plt.close(fig)
 rows=s.audit([str(pdf)],verbose=True)
 if any(r[k] for r in rows for k in ['sans','cm_or_stix','n_small','n_offpage','n_collisions','n_tight','n_wide','n_overlap','n_walls','text_colours_off_palette','parchment']):raise RuntimeError('Figure style gate failed')
 return rows

def main(a):
 root=Path(a.root).resolve();sys.path.insert(0,str(root));dest=root/'met'/TAG
 def git(*args):return subprocess.check_output(['git',*args],cwd=root,text=True).strip()
 if git('status','--porcelain','--untracked-files=no') or git('branch','--show-current')!='main':raise RuntimeError('Require clean tracked main')
 if any((root/git('rev-parse','--git-path',p)).exists() for p in ['rebase-merge','rebase-apply','MERGE_HEAD']):raise RuntimeError('Git operation in progress')
 src=root/'met/UNIFIED_SUPPORT20261109_XETEXFIX1/hh_preliminary_analysis_candidate.tex';text=src.read_text(encoding='utf-8')
 if hashlib.sha256(text.encode()).hexdigest()!=BASE:raise RuntimeError('Source changed; patch stopped')
 if dest.exists():raise RuntimeError('Review output exists; do not overwrite')
 pos=text.index(r'\label{fig:hn31beta}');start=text.rfind(r'\begin{figure*}',0,pos);end=text.index(r'\end{figure*}',pos)+len(r'\end{figure*}')
 if start<0:raise ValueError('Figure float missing')
 dest.mkdir(parents=True);print('DRAW AND STYLE GATE',flush=True);audit=draw(dest)
 (dest/'style_audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
 candidate=dest/'candidate.tex';changed=text[:start]+BLOCK+text[end:];candidate.write_bytes(changed.encode())
 import hh_tex_hygiene as hygiene
 for i in [1,2]:
  print('HYGIENE AND XELATEX',i,flush=True)
  _,aa,bb,cc,rr=hygiene.run(changed);hygiene.report(aa,bb,cc,rr,fp=str(dest/f'hygiene_{i}.md'))
  p=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-output-directory='+dest.as_posix(),candidate.as_posix()],cwd=root,capture_output=True,text=True,encoding='utf-8',errors='replace')
  result=p.stdout+'\n'+p.stderr;(dest/f'compile_{i}.txt').write_bytes(result.encode())
  if p.returncode:print(result[-12000:],flush=True);raise RuntimeError('Compile failed; canonical source and notes unchanged')
 for name in ['READING_NOTES_v1.md','METHOD_NOTES_v1.md']:
  f=root/'literature'/name;b=f.read_bytes()
  if b'## FIG24_STYLE20261109 ' not in b:
   note='\n\n## FIG24_STYLE20261109 - figure correction\nInspected the exact 83-page review PDF, page 72, fig:hn31beta. The original standalone figure failed hh_style: off-page text, glyph overlap, sans font and off-palette text. Regenerated the same four stored coefficient summaries with hh_style palette and serif fonts, a short noun-phrase title, labels and mathematical interval key. No full sentences in the replacement graphic or caption. The new standalone figure passed all style gates. Caption and figure bounds changed; no coefficients or new inference. Two review compiles completed; full-document visual QA and canonical promotion remain pending.\n'
   f.write_bytes(b+note.encode())
 status=dict(compiled=True,standalone_figure_style_pass=True,whole_document_visual_qa=False,canonical_promoted=False)
 (dest/'status.json').write_text(json.dumps(status,indent=2),encoding='utf-8')
 if a.publish:
  if git('diff','--cached','--name-only'):raise RuntimeError('Concurrent staged changes')
  paths=[f'literature/{n}' for n in ['READING_NOTES_v1.md','METHOD_NOTES_v1.md']]+[p.relative_to(root).as_posix() for p in dest.rglob('*') if p.is_file()]
  for p in paths:git('add','-f','--',p)
  if set(git('diff','--cached','--name-only').splitlines())-set(paths):raise RuntimeError('Unexpected staging')
  git('commit','-m','Figure 24: compact symbolic design, style audit and direct notes');git('fetch','origin','main')
  subprocess.run(['git','merge-base','--is-ancestor','origin/main','HEAD'],cwd=root,check=True)
  git('push','origin','HEAD:main');status['commit']=git('rev-parse','HEAD')
 print(json.dumps(status,indent=2),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--publish',action='store_true');main(p.parse_args())
