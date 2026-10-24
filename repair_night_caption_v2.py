r"""repair_night_caption_v2.py: Figure 17 only; dry run unless --apply.
Parses balanced caption arguments; preserves the figure environment and user edits elsewhere.
"""
import re, argparse, hashlib, os
from pathlib import Path

def endgroup(s,k):
    depth=0
    for i in range(k,len(s)):
        n=0; j=i-1
        while j>=0 and s[j]=='\\': n+=1; j-=1
        if n%2: continue
        if s[i]=='{': depth+=1
        elif s[i]=='}':
            depth-=1
            if depth==0: return i+1
    raise ValueError('Unbalanced caption; no write')

def repair(t):
    assert len(t)>300000,'Not the full paper'
    found=[]
    for m in re.finditer(r'\\begin\{figure\*?\}',t):
        e=re.search(r'\\end\{figure\*?\}',t[m.end():]); assert e
        b=m.end()+e.end(); block=t[m.start():b]
        if r'\figfile{fig_night_grid}' in block: found.append((m.start(),b,block))
    assert len(found)==1,'Expected exactly one night-grid figure'
    a,b,block=found[0]
    m=re.search(r'\\caption\s*\{',block); assert m
    e=endgroup(block,m.end()-1)
    assert re.findall(r'\\label\{([^}]+)\}',block)==['fig:nightgrid']
    caption=r''
    caption=(r'\caption{Weekday traffic outside the 06:00--18:00 daytime band. '
        r'(a) Hourly all-vehicle volume shares on Brampton and Louisville Roads. '
        r'(b) Descriptive direction-average night shares; inference below uses the direction-specific bootstrap intervals in the source table, not a pooled interval. '
        r'FHWA class 8--13 counts are daily: allocating them to hours by volume share produces a proxy, not an observed hourly truck count. '
        r'\judgement{The post26-minus-ctrl25 night-share contrasts are $-0.003$ $[-0.009,0.003]$ eastbound and $+0.018$ $[0.011,0.024]$ westbound on Brampton; '
        r'$-0.000$ $[-0.013,0.012]$ eastbound and $-0.007$ $[-0.019,0.003]$ westbound on Louisville. '
        r'Only westbound Brampton has an interval excluding zero, and its share increases; these contrasts provide no evidence of a lower night share on either street, but do not establish equivalence, truck staging, gate-related waiting or a causal effect of the connector.} '
        r'\repofile{met/hh_night_grid_v1.csv}; \repofile{met/hh_night_profile_v1.csv}. '
        r'\tabback{sec:s82}{8.2\ Network flow and freight dose}}')
    tail=block[e:]
    if r'\label{fig:nightgrid}' not in tail: caption+=r'\label{fig:nightgrid}'
    block=block[:m.start()]+caption+tail
    t=t[:a]+block+t[b:]
    lines=t.splitlines(keepends=True)
    targets=[i for i,l in enumerate(lines) if l.startswith('The hour of day says the same from another side:')]
    assert len(targets)==1,'Reasoning paragraph not unique'
    lines[targets[0]]=(r'The judgement of Fig.~\ref{fig:nightgrid} leaves the legacy streets within the temporal scope of the coalition case, but because the counters observe passing vehicles rather than waiting, payment or destination, the resident-side exposure question can be joined to the driver-side scheduling question only as a hypothesis to test, not as a shared loss already measured.'+'\n')
    return ''.join(lines)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--apply',action='store_true'); p.add_argument('--file',default='hh_preliminary_analysis.tex'); a=p.parse_args()
    f=Path(a.file); old=f.read_text(encoding='utf-8'); new=repair(old)
    h=hashlib.sha256(old.encode()).hexdigest()[:12]
    print('Validated caption + reasoning paragraph; input SHA256',h,'; chars',len(old),'->',len(new))
    if a.apply:
        backup=f.with_name(f.stem+'.before_night_caption_'+h+f.suffix)
        if not backup.exists(): backup.write_text(old,encoding='utf-8')
        tmp=f.with_name(f.name+'.tmp'); tmp.write_text(new,encoding='utf-8'); os.replace(tmp,f)
        print('Applied; versioned backup retained')
