import re,json,hashlib,argparse,os,tempfile,ast
from pathlib import Path
TAG='EMPIRICAL_TENSOR_RECONCILIATION_20261110'
CANON=r"\bibitem{murray2010slice} Murray, I., Adams, R.~P., \& MacKay, D.~J.~C. (2010). Elliptical slice sampling. In Y.~W. Teh \& M. Titterington (Eds.), \textit{Proceedings of the Thirteenth International Conference on Artificial Intelligence and Statistics} (Vol.~9, pp.~541--548). PMLR. \url{https://proceedings.mlr.press/v9/murray10a.html}."
def group(s,a):
 d=0
 for i in range(a,len(s)):
  if s[i] in '{}' and (i==0 or s[i-1]!='\\'):
   d+=1 if s[i]=='{' else -1
   if not d:return i+1
 raise ValueError('Unbalanced argument')
def replace_source(s,section):
 if '% '+TAG in s:return s,''
 original=s
 s=re.sub(r'\\cite((?:\[[^]]*\])?)\{([^}]+)\}',lambda m:r'\cite'+m[1]+'{'+','.join(dict.fromkeys('murray2010slice' if k.strip()=='murray2010ess' else k.strip() for k in m[2].split(',')))+'}',s)
 matches=list(re.finditer(r'\\bibitem\{([^}]+)\}',s));ess=[]
 for i,m in enumerate(matches):
  e=matches[i+1].start() if i+1<len(matches) else s.index(r'\end{thebibliography}',m.end())
  if re.search('elliptical slice sampling',s[m.end():e],re.I):ess.append((m.start(),e,m[1]))
 assert ess and any(k=='murray2010slice' for _,_,k in ess),'Canonical ESS key missing'
 assert all(k in ('murray2010slice','murray2010ess') for _,_,k in ess),'Unknown ESS citation key: review before merge'
 for a,b,k in reversed(ess):s=s[:a]+(CANON+'\n' if k=='murray2010slice' else '')+s[b:]
 a=s.index(r'\goalsubsub{8.5.3');nexthead=re.search(r'\\(?:mappedsubsection|goalsubsub|subsubsection\*?)\{',s[a+20:]);assert nexthead
 end=a+20+nexthead.start();b=s.rfind(r'\end{derivation}',a,end)+len(r'\end{derivation}');assert b>a
 archived=s[a:b]
 removed=set(re.findall(r'\\label\{([^}]+)\}',archived))-{'sec:jointdisparity'}
 s=s[:a]+section+'\n'+s[b:]
 for lab in removed:
  token=r'\hyperref['+lab+']'
  while token in s:
   q=s.index(token);p=q+len(token);e=group(s,p)
   s=s[:q]+r'\secref{sec:jointdisparity}{\S8.5.3 Empirical tensor results}'+s[e:]
  # A direct numeric reference to a removed definition is not silently redirected.
  assert not re.search(r'\\(?:ref|eqref|tabref)\{'+re.escape(lab)+r'\}',s),'Numeric reference requires review: '+lab
 summaries={
 'sec:policy71':('Distinguish historical policy, measured exposure disparity and infrastructure need.','Historical classification does not identify a zoning or connector effect. Comparator-specific disparities and documented service gaps remain separate evidentiary claims.',r'\secref{sec:s86}{\S8.6}; \tabref{tab:weights72}; \tabref{tab:gaps71}.'),
 'sec:s852':('Separate clock construction, observation selection and counted-road evidence.','The baseline audit contains eight mean-sign changes and seven conditional directional-class changes. The fitted road coefficient and residual topology do not establish source attribution.',r'\tabref{tab:baseline_support_audit}; \tabref{tab:hn31beta}; Fig.~\ref{fig:hn31beta}.')}
 for lab,(goal,status,rests) in summaries.items():
  token=r'\label{'+lab+'}';q=s.index(token)+len(token)
  h=re.search(r'\\(?:mappedsection|mappedsubsection|goalsubsub|subsubsection\*?)\{',s[q:]);end=q+h.start() if h else len(s)
  seg=s[q:end]
  while r'\goalbar{' in seg:
   a=seg.index(r'\goalbar{');b=a+len(r'\goalbar')
   for _ in range(3):b=group(seg,b)
   seg=seg[:a]+seg[b:]
  bar='\n'+r'\goalbar{'+goal+'}{'+status+'}{'+rests+'}\n'
  s=s[:q]+bar+seg+s[end:]
 s='% '+TAG+'\n'+s
 clean=re.sub(r'(?<!\\)%[^\n]*','',s);labs=re.findall(r'\\label\{([^}]+)\}',clean)
 assert len(labs)==len(set(labs)),'Duplicate labels'
 refs=set(re.findall(r'\\(?:ref|eqref|tabref|secref|eqnref)\{([^}]+)\}',clean));assert not refs-set(labs),refs-set(labs)
 bibs=set(re.findall(r'\\bibitem\{([^}]+)\}',s));cites={k.strip() for z in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',s) for k in z.split(',')};assert not cites-bibs,cites-bibs
 assert len(re.findall(r'\\bibitem\{murray2010(?:slice|ess)\}',s))==1
 return s,archived

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args()
 p=Path('hh_preliminary_analysis.tex');raw=p.read_bytes();s=p.read_text(encoding='utf-8')
 new,archived=replace_source(s,Path('empirical_tensor_section.tex').read_text(encoding='utf-8'))
 if not archived:print('Already reconciled; no changes');return
 if not a.apply:print('Validated reconciliation; use --apply to write current TeX and append notes');return
 runner=Path('finish_cear_release.py');rt=runner.read_text(encoding='utf-8');match=re.search(r"EXPECTED='([a-f0-9]+)'",rt)
 oldhash=hashlib.sha256(s.encode()).hexdigest();newhash=hashlib.sha256(new.encode()).hexdigest()
 assert match and match[1]==oldhash,'Release hash and source disagree; preserve both'
 notes=json.loads(Path('empirical_reconciliation_notes.json').read_text(encoding='utf-8'))
 pending=[(p,raw,new)]
 for name,key in [('READING_NOTES_v1.md','reading'),('METHOD_NOTES_v1.md','method')]:
  f=Path('literature')/name;r=f.read_bytes();text=f.read_text(encoding='utf-8')
  if '## '+TAG not in text:
   add=notes[key]+('\n### Archived, unexecuted specification removed from main analysis\n```tex\n'+archived+'\n```\n' if key=='method' else '')
   pending.append((f,r,text+add))
 rt=rt[:match.start(1)]+newhash+rt[match.end(1):]
 extra="    selected.update(['reconcile_empirical_tensor.py','empirical_tensor_section.tex','empirical_reconciliation_notes.json','empirical_persistence_replay.csv','replay_empirical_persistence.py','dist_response_PM25.csv','dist_response_NO2.csv'])\n"
 anchor='    selected=sorted(selected);';assert anchor in rt
 if extra not in rt:rt=rt.replace(anchor,extra+anchor)
 ast.parse(rt);pending.append((runner,runner.read_bytes(),rt))
 for f,r,text in pending:assert f.read_bytes()==r,'Concurrent modification: '+str(f)
 for f,r,text in pending:
  nl='\r\n' if b'\r\n' in r else '\n';fd,tmp=tempfile.mkstemp(dir=f.parent,suffix='.tmp')
  with os.fdopen(fd,'wb') as h:h.write(text.replace('\n',nl).encode('utf-8'))
  os.replace(tmp,f);print('UPDATED',f)
 print('One ESS bibliography entry; leading summaries restored; empirical results replace the proposal-only subsection. Build and review before publication.')
if __name__=='__main__':main()
