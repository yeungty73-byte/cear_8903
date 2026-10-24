from pathlib import Path
import re

def arg(s,i):
    while i<len(s) and s[i].isspace(): i+=1
    if i>=len(s) or s[i]!='{': raise ValueError('Expected braced argument')
    start=i+1; depth=1; i+=1
    while i<len(s):
        if s[i]=='\\': i+=2; continue
        if s[i]=='{': depth+=1
        elif s[i]=='}':
            depth-=1
            if depth==0:return s[start:i],i+1
        i+=1
    raise ValueError('Unbalanced argument')

def split_row(s,heading,cuts):
    anchor=r'\dl{\textsc{'+heading+'}'
    if s.count(anchor)!=1:raise ValueError('Row missing or duplicated: '+heading)
    i=s.index(anchor);a,j=arg(s,i+3);b,k=arg(s,j)
    positions=[0]+[a.index(x) for x in cuts]+[len(a)]
    if positions!=sorted(set(positions)):raise ValueError('Split anchors out of order')
    parts=[a[x:y].strip() for x,y in zip(positions,positions[1:])]
    if ' '.join(' '.join(parts).split())!=' '.join(a.split()):raise ValueError('Text preservation failed')
    replacement=chr(10).join(r'\dlw{'+v+'}{'+(b if n==len(parts)-1 else '')+'}' for n,v in enumerate(parts))
    return s[:i]+replacement+s[k:]

def apply(s):
    if '% HM39 LAYOUT' in s:return s
    s=split_row(s,'Scale, heavy counts.',['19 decomposed,','2025 against 2024','the triple reads class-mix','five unresolved,'])
    s=split_row(s,'Class boundary (rule F10k).',['Record (','At 2026Q1','Rule: every'])
    label=r'\label{fig:weeklycycle}'
    if s.count(label)!=1:raise ValueError('Expected exactly one weekly-cycle figure')
    i=s.index(label);a=s.rfind(r'\begin{figure}',0,i);b=s.index(r'\end{figure}',i)+len(r'\end{figure}')
    if a<0:raise ValueError('Expected single-column weekly figure')
    block=s[a:b]
    if block.count(r'\begin{figure}')!=1 or 'fig_weekly_cycle.pdf' not in block:raise ValueError('Figure bounds fail')
    block=block.replace(r'\begin{figure}',r'\begin{figure*}').replace(r'\end{figure}',r'\end{figure*}').replace(r'width=\linewidth',r'width=\textwidth')
    return '% HM39 LAYOUT: count rows segmented without changing their content; weekly figure widened'+chr(10)+s[:a]+block+s[b:]

def main():
    p=Path('hh_preliminary_analysis.tex');raw=p.read_bytes();s=raw.decode('utf-8').replace(chr(13)+chr(10),chr(10));new=apply(s)
    if new==s:print('HM39 layout already applied; no changes');return
    backup=Path('tex_staged/hh_preliminary_analysis_before_HM39_layout.tex')
    if backup.exists():raise SystemExit('Backup exists; source unchanged')
    backup.parent.mkdir(parents=True,exist_ok=True);backup.write_bytes(raw)
    p.write_bytes(new.replace(chr(10),chr(13)+chr(10)).encode('utf-8') if bytes([13,10]) in raw else new.encode('utf-8'))
    print('HM39 layout applied. Numerical results, existing captions and figure generator unchanged. Recompile and inspect the resulting PDF; analytical corrections remain outstanding.')
if __name__=='__main__':main()
