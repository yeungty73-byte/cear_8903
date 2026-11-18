import os,sys,re,json,hashlib,subprocess,shutil,time
from pathlib import Path
EXPECTED='5d1a1107697aeef2c4cdd00e37b18ea42b4fd4b099fa01c8c5dc55756db27773'
ROOT=Path.cwd();BASE='hh_preliminary_analysis';SRC=Path(BASE+'.tex');PDF=Path(BASE+'.pdf')
def stop(msg):raise SystemExit('STOP: '+msg)
def git(*args):return subprocess.check_output(['git',*args],text=True,encoding='utf-8',errors='replace').strip()
def run(*args):subprocess.run(list(args),check=True)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def inspect_source(s):
    labels=re.findall(r'\\label\{([^}]+)\}',re.sub(r'(?<!\\)%[^\n]*','',s))
    if len(labels)!=len(set(labels)):stop('Duplicate TeX labels')
    counts={'table':0,'figure':0}
    for m in re.finditer(r'\\begin\{(table\*?|figure\*?)\}(.*?)\\end\{\1\}',s,re.S):
        kind='table' if m[1].startswith('table') else 'figure';counts[kind]+=1
        if kind=='table' and (r'\takeaway{' not in m[2] or re.search(r'Judgement[.:]|Verdict[.:]',m[2],re.I) or r'\judgement{' in m[2]):stop('Table role violation: '+m[2][:100])
        if kind=='figure' and (r'\takeaway{' in m[2] or r'\judgement{' not in m[2]):stop('Figure role violation: '+m[2][:100])
    if r'\textcolor{bbcrimson}{\itshape Finding.}\ {\color{ink}' not in s:stop('Finding color scope differs from repaired source')
    return counts

def inspect_log(log):
    patterns=[r'^!',r'Undefined control sequence',r'LaTeX Error',r'There were undefined references',r'There were multiply-defined labels',r'(?:Reference|Citation).*undefined',r'Overfull \\[hv]box',r'Float too large',r'Missing character:']
    bad=[line for line in log.splitlines() if any(re.search(p,line) for p in patterns)]
    if bad:stop('Build needs repair; no staging or push.\n'+'\n'.join(bad[:40]))

def pdf_audit(path):
    import pdfplumber
    rust=(156/255,59/255,30/255);ink=(20/255,20/255,26/255)
    def near(color,target):
        return isinstance(color,(list,tuple)) and len(color)==3 and max(abs(float(a)-b) for a,b in zip(color,target))<.015
    pages=[];findings=[];bad=[]
    with pdfplumber.open(path) as doc:
        if not doc.pages:stop('Empty PDF')
        for num,p in enumerate(doc.pages,1):
            chars=[c for c in p.chars if c['text'].strip()]
            pages.append({'page':num,'characters':len(chars),'rust_characters':sum(near(c.get('non_stroking_color'),rust) for c in chars)})
            for line in p.extract_text_lines(layout=False,return_chars=True):
                cs=line.get('chars',[]);text=''.join(c['text'] for c in cs)
                for m in re.finditer(r'Finding\.',text):
                    label=cs[m.start():m.end()];after=[c for c in cs[m.end():] if c['text'].strip()][:12]
                    marker_ok=all(near(c.get('non_stroking_color'),rust) for c in label)
                    ink_after=sum(near(c.get('non_stroking_color'),ink) for c in after)
                    findings.append({'page':num,'label_rust':marker_ok,'following_ink_chars':ink_after,'sample':text[m.start():m.start()+110]})
                    if not marker_ok:bad.append('Finding label not rust on page '+str(num))
                    if len(after)>=6 and all(near(c.get('non_stroking_color'),rust) for c in after):bad.append('Rust continues after Finding on page '+str(num))
            for c in chars:
                if c['x0'] < -1 or c['x1'] > p.width+1 or c['top'] < -1 or c['bottom'] > p.height+1:bad.append('Character outside page '+str(num));break
    if not findings:bad.append('No Finding markers extracted; cannot certify color scope')
    return {'pages':pages,'findings':findings,'blocking':bad,'limits':'Automated text/color checks do not replace rendered visual inspection.'}


# REMOTE_IDENTITY_FIX_V1
from urllib.parse import urlsplit

def checked_repo_url(value):
    value=value.strip()
    wrapped=re.fullmatch(r'\[([^\]\r\n]+)\]\(([^)\r\n]+)\)',value)
    if wrapped:
        if wrapped[1]!=wrapped[2]:stop('Remote Markdown label and destination disagree')
        value=wrapped[2]
    if any(c.isspace() for c in value):stop('Whitespace in remote URL')
    scp=re.fullmatch(r'git@github\.com:([^?#]+)',value)
    if scp:
        path=scp[1]
    else:
        try:u=urlsplit(value);port=u.port
        except ValueError:stop('Malformed remote URL')
        if u.scheme not in ('https','ssh') or u.hostname!='github.com':stop('Remote host or protocol is not approved')
        if u.query or u.fragment or port is not None:stop('Unexpected remote query, fragment or port')
        if u.password is not None:stop('Embedded password/token in remote; configure credential manager instead')
        if u.scheme=='ssh' and u.username!='git':stop('Unexpected SSH account')
        path=u.path.lstrip('/')
    path=path.rstrip('/')
    if path.endswith('.git'):path=path[:-4]
    if path.lower()!='yeungty73-byte/cear_8903':stop('Remote points to another repository')
    return value

def configure_verified_origin():
    fetch=git('remote','get-url','--all','origin').splitlines()
    push=git('remote','get-url','--push','--all','origin').splitlines()
    if len(fetch)!=1 or len(push)!=1:stop('Expected exactly one fetch URL and one push URL')
    clean_fetch=checked_repo_url(fetch[0]);clean_push=checked_repo_url(push[0])
    # Command-process overrides only: do not rewrite persistent Git configuration.
    count=int(os.environ.get('GIT_CONFIG_COUNT','0'))
    for key,value in [('remote.origin.url',clean_fetch),('remote.origin.pushurl',clean_push)]:
        os.environ['GIT_CONFIG_KEY_'+str(count)]=key
        os.environ['GIT_CONFIG_VALUE_'+str(count)]=value
        count+=1
    os.environ['GIT_CONFIG_COUNT']=str(count)
    return 'github.com/yeungty73-byte/cear_8903 (verified origin)'

def main():
    try:import pdfplumber
    except ImportError:stop('pdfplumber is required in geo; install it before release')
    if Path(git('rev-parse','--show-toplevel')).resolve()!=ROOT.resolve():stop('Run from repository root')
    remote=configure_verified_origin()
    if git('branch','--show-current')!='main':stop('Expected main; do not switch branches automatically')
    staged=git('diff','--cached','--name-only')
    if staged:stop('Existing staged work is preserved. Review it first:\n'+staged)
    s=SRC.read_text(encoding='utf-8')
    if hashlib.sha256(s.encode()).hexdigest()!=EXPECTED:stop('TeX changed since the inspected upload; do not overwrite it with an old copy')
    source_raw=sha(SRC);counts=inspect_source(s)
    for p in ['literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']:
        if '## BASELINE_SUPPORT_SYNTHESIS_20261109' not in Path(p).read_text(encoding='utf-8'):stop('Missing integrated principal note: '+p)
    run('git','fetch','origin','main')
    if subprocess.run(['git','merge-base','--is-ancestor','origin/main','HEAD']).returncode:stop('Remote main is not an ancestor; reconcile without discarding local edits')
    engine=shutil.which('xelatex')
    if not engine:
        candidates=list((Path(os.environ.get('APPDATA',''))/'TinyTeX'/'bin').glob('*/xelatex.exe'))
        if candidates:engine=str(candidates[0])
    if not engine:stop('XeLaTeX not found; no PDF or Git changes performed')
    work=Path('tex_staged');work.mkdir(exist_ok=True)
    output=work/'release_20261109_build.txt'
    old_aux=None;converged=False;started=time.time()
    with output.open('w',encoding='utf-8') as stream:
        for iteration in range(1,6):
            cmd=[engine,'-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder',str(SRC)]
            run(sys.executable,'-B','hh_tex_hygiene.py')
            print('BUILD PASS',iteration,flush=True)
            res=subprocess.run(cmd,stdout=stream,stderr=subprocess.STDOUT)
            stream.flush()
            if res.returncode:stop('TeX failed; see '+str(output)+' and '+BASE+'.log. Nothing staged or pushed.')
            now=Path(BASE+'.aux').read_bytes()
            log=Path(BASE+'.log').read_text(encoding='utf-8',errors='replace')
            rerun=bool(re.search(r'Rerun to get|Label\(s\) may have changed|rerunfilecheck Warning',log))
            if iteration>=2 and now==old_aux and not rerun:converged=True;break
            old_aux=now
    if not converged:stop('References did not converge in five passes')
    inspect_log(log)
    if sha(SRC)!=source_raw:stop('TeX changed during build')
    if not PDF.is_file() or PDF.stat().st_size==0 or PDF.stat().st_mtime<started-2:stop('Fresh root PDF not established')
    Path('prelim_log.txt').write_text(log,encoding='utf-8')
    audit=pdf_audit(PDF)
    audit.update({'source_sha256':source_raw,'pdf_sha256':sha(PDF),'floats':counts,'engine':engine})
    report=work/'release_20261109_audit.json';report.write_text(json.dumps(audit,indent=2),encoding='utf-8')
    if audit['blocking']:stop('PDF QA failed:\n'+'\n'.join(audit['blocking']))
    selected={str(SRC),str(PDF),'prelim_log.txt','literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md',str(report).replace('\\','/'),str(output).replace('\\','/'),Path(__file__).name}
    # Include locally resolved build inputs, including untracked figure assets.
    for line in Path(BASE+'.fls').read_text(errors='replace').splitlines():
        if not line.startswith('INPUT '):continue
        p=Path(line[6:]).resolve()
        try:rel=p.relative_to(ROOT.resolve())
        except ValueError:continue
        if p.is_file() and p.suffix.lower() in {'.tex','.pdf','.png','.jpg','.jpeg','.sty','.cls','.bib','.bst','.eps'}:selected.add(rel.as_posix())
    for name in ['repair_float_roles.py','integrate_support_synthesis.py','support_synthesis_payload.json','reproduce_baseline_audit.py','baseline_paired_audit.csv','baseline_window_audit.csv','baseline_unavailable_cells.csv','baseline_input_sha256.json']:
        if Path(name).is_file():selected.add(name)
    for p in Path('.').glob('baseline_*.csv'):selected.add(p.as_posix())
    selected.update(['coherence_notes.json','apply_coherence_revision.py','tensor_response_operators.py','tensor_operator_checks.json','float_argument_audit.json'])
    selected.update(['ess_irregular_oracle.py','ess_irregular_oracle.json','text_lit/repo/2010_Elliptical_slice_sampling.txt','inventory/ESS10_SUPPORT_20261110.csv'])
    selected.update(p.as_posix() for p in Path('text_lit/graph').glob('*ESS10_SUPPORT_20261110*'))
    selected.update(p.as_posix() for p in Path('tex_staged').glob('ESS10_SUPPORT_20261110_run_*.txt'))
    selected.update(['reconcile_empirical_tensor.py','empirical_tensor_section.tex','empirical_reconciliation_notes.json','empirical_persistence_replay.csv','replay_empirical_persistence.py','dist_response_PM25.csv','dist_response_NO2.csv'])
    selected.update(['hh_tex_hygiene.py','apply_section10_revision.py','section10_notes.json','section10_conclusion.tex','section10_checks.json','four_site_cycle_audit.py','four_site_cycle_sensitivity.csv','four_site_cycle_checks.json','identification_functional_check.json','text_lit/repo/Stan_identification_section10.txt','inventory/SECTION10_20261110.csv'])
    selected.update(p.as_posix() for p in Path('text_lit/graph').glob('*SECTION10_20261110*'))
    selected.update(p.as_posix() for p in Path('tex_staged').glob('SECTION10_20261110_run_*.txt'))
    selected.update(['apply_abstract_revision.py','guide_abstract.tex','abstract_notes.json','abstract_checks.json','abstract_observation_audit.csv','break_prior_normalization_check.csv'])
    selected=sorted(selected);hashes={p:sha(p) for p in selected}
    print('\nAUTOMATED CHECKS PASSED; VISUAL REVIEW REQUIRED.\n',flush=True)
    print('Exact publication target:',remote,'main')
    for p in selected:print(hashes[p],p)
    print('\nOther worktree changes are NOT automatically staged:');run('git','status','--short')
    if os.name=='nt':os.startfile(str(PDF.resolve()))
    response=input('\nInspect the NEW PDF: table findings, Figure 23, new table, color scopes and all changed page layouts. Type PUBLISH to commit this listed bundle and push origin/main; anything else stops: ')
    if response!='PUBLISH':stop('Built and audited; publication not approved. No staging or push.')
    if any(sha(p)!=h for p,h in hashes.items()):stop('Bundle changed after inspection; rebuild and review again')
    if git('diff','--cached','--name-only'):stop('Index changed during review; preserve it')
    run('git','fetch','origin','main')
    if subprocess.run(['git','merge-base','--is-ancestor','origin/main','HEAD']).returncode:stop('Remote changed; reconcile before publication')
    run('git','add','-f','--',*selected)
    actual=set(git('diff','--cached','--name-only').splitlines())
    if not actual<=set(selected):stop('Unexpected staged path; no commit or push')
    if actual:run('git','commit','-m','Integrate support synthesis, float roles, and verified root PDF')
    run('git','push','origin','HEAD:main')
    head=git('rev-parse','HEAD');remote_head=git('ls-remote','origin','refs/heads/main').split()[0]
    if head!=remote_head:stop('Remote SHA verification failed; inspect repository state')
    print('PUBLISHED AND VERIFIED',head,'PDF SHA256',hashes[str(PDF)],flush=True)
if __name__=='__main__':main()
