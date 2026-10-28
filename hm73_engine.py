from pathlib import Path
import hashlib,json,re

def sha(b):return hashlib.sha256(b).hexdigest()
def braced(s,pos):
 while pos<len(s) and s[pos].isspace():pos+=1
 if s[pos]!='{':raise ValueError('Missing TeX argument')
 depth=1;i=pos+1
 while depth:
  if s[i]=='{' and s[i-1]!='\\':depth+=1
  elif s[i]=='}' and s[i-1]!='\\':depth-=1
  i+=1
 return s[pos+1:i-1],i

def panels(s):
 out=[]
 for m in re.finditer(r'\\begin\{derivation\}',s):
  title,start=braced(s,m.end());close=s.index(r'\end{derivation}',start)
  out.append(dict(title=title,body=s[start:close],start=m.start(),body_start=start,close=close,end=close+len(r'\end{derivation}')))
 return out

def label(title):return 'dr:hm73:'+sha(title.encode())[:10]
def table_span(s,key):
 pos=s.index(r'\label{'+key+'}');a=s.rfind(r'\begin{table}',0,pos);b=s.index(r'\end{table}',pos)+len(r'\end{table}')
 if a<0:raise ValueError('Table start missing')
 return a,b

def apply(s,P):
 if sha(s.encode())!=P['before_sha256']:raise ValueError('Canonical source changed')
 edits=[]
 for e in P['literal_edits']:
  if s.count(e['old'])!=e['count']:raise ValueError('Literal edit mismatch:'+e['old'][:80])
  s=s.replace(e['old'],e['new']);edits.append(e)
 for p in reversed(panels(s)):
  if p['title'] in P['panel_replacements']:s=s[:p['start']]+P['panel_replacements'][p['title']]+s[p['end']:]
 a,b=table_span(s,'tab:honestdid');s=s[:a]+P['legacy_table']+s[b:]
 for key,line in P['guide_rows'].items():
  rx=r'(?m)^\\lnk\{'+key+r'\}[^\n]*$';s,n=re.subn(rx,lambda m:line,s)
  if n!=1:raise ValueError('Guide row missing')
 title='Network flow and freight dose';p=next(x for x in panels(s) if x['title']==title);s=s[:p['close']]+P['proxy_row']+'\n'+s[p['close']:]
 before=panels(s)
 if {p['title'] for p in before}!=set(P['conclusions']):raise ValueError('Panel inventory changed')
 for p in reversed(before):
  b=p['body'];head='\\phantomsection\\label{'+label(p['title'])+'}\n'
  if r'\dgoal{' not in b:
   if p['title'] not in P['missing_goals']:raise ValueError('Unauthored missing goal')
   head+='\\dgoal{'+P['missing_goals'][p['title']]+'}\n'
  replacement='\\begin{derivation}{'+p['title']+'}'+head+b+'\\dconclusion{'+P['conclusions'][p['title']]+'}\n\\end{derivation}'
  s=s[:p['start']]+replacement+s[p['end']:]
 # Relocate the legacy heuristic to model checks, outside Bayesian attribution.
 p=next(x for x in panels(s) if x['title']=='Parallel trends with a bounded departure');block=s[p['start']:p['end']];s=s[:p['start']]+s[p['end']:]
 a,b=table_span(s,'tab:honestdid');block=s[a:b]+'\n'+block+'\n';s=s[:a]+s[b:]
 anchor=r'\hypertarget{chk:C2}'
 if s.count(anchor)!=1:raise ValueError('C2 anchor missing')
 s=s.replace(anchor,block+'\n'+anchor,1)
 macro=r'\providecommand{\dconclusion}[1]{\par\vspace{2pt}\noindent{\footnotesize\textcolor{bbnavy}{\textbf{Conclusion.}}\ #1}\par}'+'\n'
 anchor=r'\begin{document}'
 if s.count(anchor)!=1:raise ValueError('Document anchor missing')
 s=s.replace(anchor,'% HM73_START\n'+macro+anchor,1)
 for key,brief in P['briefs'].items():
  anchor=r'\label{'+key+'}'
  if s.count(anchor)!=1:raise ValueError('Section anchor ambiguous:'+key)
  s=s.replace(anchor,anchor+'\n\\noindent '+brief+'\\par\n',1)
 q=panels(s)
 if len(q)!=49 or any(r'\dgoal{' not in p['body'] or p['body'].count(r'\dconclusion{')!=1 for p in q):raise ValueError('Goal/conclusion audit failed')
 clean=re.sub(r'(?m)(?<!\\)%[^\n]*','',s)
 keys=re.findall(r'\\bibitem\{([^}]+)\}',clean);used={x.strip() for g in re.findall(r'\\cite(?:\[[^\]]*\])*\{([^}]+)\}',clean) for x in g.split(',')};labels=re.findall(r'\\label\{([^}]+)\}',clean)
 if used-set(keys) or len(labels)!=len(set(labels)):raise ValueError('Citation/label audit failed')
 newlinks=re.findall(r'\\hyperref\[(dr:hm73:[^\]]+)\]',s)
 if set(newlinks)-set(labels):raise ValueError('Broken new prose link')
 if 'R002587' in clean:raise ValueError('Unrevised GPA request dependency')
 return s,dict(boxes=len(q),goals=49,explicit_conclusions=49,section_briefs=len(P['briefs']),new_links=len(newlinks),unique_new_links=len(set(newlinks)),references=len(keys),undefined_citations=[],legacy_band_moved_to_checks=True)
