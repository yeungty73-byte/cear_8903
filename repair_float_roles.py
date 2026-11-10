import argparse,re,json,hashlib,difflib
from pathlib import Path
PAT=r'\\begin\{(table\*?|figure\*?)\}(.*?)\\end\{\1\}'
def group(t,start):
    assert t[start]=='{'
    depth=0
    for i in range(start,len(t)):
        if i and t[i-1]=='\\': continue
        if t[i]=='{': depth+=1
        elif t[i]=='}':
            depth-=1
            if depth==0:return i+1
    raise ValueError('Unbalanced TeX argument')
def argument(t,cmd):
    a=t.index(cmd)+len(cmd)-1;return a,group(t,a)
FINDINGS={
 'tab:honestdid':r'The calendar-month envelope reaches zero at $\bar M=0.25$; the year-month envelope already includes zero at $\bar M=0$. These are arithmetic sensitivities, not calibrated robustness thresholds.',
 'tab:calibration74':r'At $\rho=0.9$, coverage falls to 56.50--77.50\% across the displayed CR1 groupings, versus 95.25\% with known covariance; nominal coverage is not reproduced by those groupings in this simulation.',
 'tab:refits80':r'Predictive gains depend on receptor, pollutant and route: traffic improves the HH--510129 PM$_{2.5}$ error from 1.941 to 1.824 but worsens its NO$_2$ error from 0.723 to 0.762. No uniform predictive gain or source attribution follows.',
 'tab:femrecon':r'WV has conditional negative mass 1.000, versus 0.727 at OG and 0.827 at HH; calibration and non-colocation prevent treating these probabilities as validated sensor-bias or source-effect findings.',
 'tab:overlay77':r'The union overlap is 0.439 and 56.00\% of the proxy lies outside the municipal union; the proxy and municipal footprints are not interchangeable. This is a deterministic support check, not an exposure-effect test.',
 'tab:integration79':r'The WV--510129 sensor-to-centroid ratio is 0.403 while OG ratios are near one; coordinate sensitivity is receptor- and route-specific, not a measured pollution reduction.'}
def repair(src):
    macro=r'\DeclareRobustCommand{\takeaway}[1]{\ \textcolor{bbcrimson}{\itshape Finding.}\ {\color{ink}\normalfont #1}}'
    head=r'\DeclareRobustCommand{\takeaway}[1]'
    a=src.index(head);b=group(src,a+len(head));text=src[:a]+macro+src[b:]
    report=[]
    for m in reversed(list(re.finditer(PAT,text,re.S))):
        block=m[0];old=block;kind='table' if m[1].startswith('table') else 'figure'
        labs=re.findall(r'\\label\{([^}]+)\}',block);label=labs[0] if labs else ''
        if kind=='table':block=block.replace(r'\judgement{',r'\takeaway{')
        else:block=block.replace(r'\takeaway{',r'\textnormal{')
        # Match literal and formatted role labels anywhere in the float, not only captions.
        role=r'(?:\\text(?:sc|bf|it)\{(?:Judgement|Judgment|Verdict)[.:]\}|\b(?:Judgement|Judgment|Verdict)[.:])\s*'
        while True:
            hit=re.search(role,block,re.I)
            if not hit:break
            start=hit.end();depth=0;end=start
            while end<len(block):
                if depth==0 and (block.startswith(r'\tabback',end) or block.startswith(r'\textsc{Status',end) or block.startswith(r'\end{',end) or block.startswith(r'\\',end) or block[end] in '}&'):break
                if block[end]=='{' and (end==0 or block[end-1]!='\\'):depth+=1
                elif block[end]=='}' and block[end-1]!='\\':depth-=1
                end+=1
            content=block[start:end].strip()
            if not content:raise ValueError('Empty labelled result: '+label)
            cmd=r'\takeaway{' if kind=='table' else r'\judgement{'
            block=block[:hit.start()]+cmd+content+'} '+block[end:]
        if kind=='table' and r'\takeaway{' not in block:
            if label not in FINDINGS:raise ValueError('Needs substantive finding, not boilerplate: '+label)
            a,b=argument(block,r'\caption{');cap=block[a+1:b-1]
            mark=cap.find(r'\tabback');mark=mark if mark>=0 else len(cap)
            cap=cap[:mark]+r'\takeaway{'+FINDINGS[label]+'} '+cap[mark:]
            block=block[:a+1]+cap+block[b-1:]
        prefix=''
        if label=='fig:so2cp':
            a,b=argument(block,r'\caption{');cap=block[a+1:b-1];k=cap.find(' Rule F10f:')
            if k>=0:
                tail=cap[k:].strip().replace('graded under tab:programme',r'graded under \hyperref[dr:grade]{the grading rule}')
                prefix=r'\par\noindent\textit{Temporal support of Fig.~\ref{fig:so2cp}.} '+tail+'\n\n'
                cap=cap[:k];block=block[:a+1]+cap+block[b-1:]
        report.append({'label':label,'kind':kind,'changed':block!=old or bool(prefix),'finding_count':block.count(r'\takeaway{'),'judgement_count':block.count(r'\judgement{')})
        text=text[:m.start()]+prefix+block+text[m.end():]
    for m in re.finditer(PAT,text,re.S):
        if m[1].startswith('table'):
            assert r'\takeaway{' in m[2]
            assert not re.search(r'judg(?:e)?ment|verdict[.:]',m[2],re.I),m[2][:120]
        else:assert r'\takeaway{' not in m[2]
    return text,list(reversed(report))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--apply',action='store_true');p.add_argument('source',nargs='?',default='hh_preliminary_analysis.tex');a=p.parse_args()
    path=Path(a.source);raw=path.read_bytes();src=raw.decode('utf-8').replace('\r\n','\n');new,report=repair(src)
    patch=''.join(difflib.unified_diff(src.splitlines(True),new.splitlines(True),fromfile='a/'+path.name,tofile='b/'+path.name))
    Path('float_style_review.diff').write_text(patch,encoding='utf-8')
    Path('float_style_audit.json').write_text(json.dumps({'source_sha256':hashlib.sha256(raw).hexdigest(),'floats':report,'rendered_candidate_checked':False},indent=2),encoding='utf-8')
    if a.apply:
        assert path.read_bytes()==raw,'Source changed during audit'
        newline='\r\n' if b'\r\n' in raw else '\n'
        path.write_bytes(new.replace('\n',newline).encode('utf-8'))
    print(('APPLIED' if a.apply else 'REVIEW ONLY'),len(report),'floats;',sum(r['changed'] for r in report),'changed; rendered candidate NOT certified')
