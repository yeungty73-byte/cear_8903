r"""CEAR v7.100an: met83h literature integration and two inference corrections.
Content anchors; all checks precede writing; no external dependencies.
Tests cover missing anchors, reruns, brace balance and preservation of unrelated text.
Source locators 'extract p.' are PDF-extraction locators, not verified printed pages.
No claim of LaTeX compilation or rendered-page QA is made by this patch.
"""
import argparse, ast, hashlib, pathlib
CFG = {'ratio_prefix': '\\dl{$\\frac{\\sigma_v}{\\sigma_w}>1$ reads as the statically stable case', 'tke_prefix': '\\dl{$\\sigma_\\theta^2$ and $\\sigma_w^2$ are the lateral and vertical shares', 'ratio': '\\dl{\\textsc{Turbulence components.} $e_{\\mathrm{TKE}}=\\frac{1}{2}(\\sigma_u^2+\\sigma_v^2+\\sigma_w^2)$; $\\sigma_\\theta$ angular, $\\sigma_v,\\sigma_w$ velocity. $\\sigma_\\theta\\ne\\sigma_v$; anisotropy $\\nRightarrow$ a unique stability class; one-minute horizontal wind $\\nRightarrow\\sigma_w$ or surface heat flux}{\\cite[pp.~742, 725]{stull2015}; \\repofile{met/ksav_sigma_theta_v1.csv}}', 'tke': '\\dl{\\textsc{Budget, not attribution.} $S=u_\\ast^2\\frac{\\partial M}{\\partial z}$, $B=\\frac{|g|}{T_v}F_H$; near-neutral approximation $S\\propto M^3$. Day/night variation of $\\sigma_\\theta$ within a speed class $\\nRightarrow S$ fixed $\\nRightarrow B$ identified; heat flux and vertical velocity: unobserved in this input set}{\\cite[p.~725]{stull2015}; \\repofile{met/ksav_sigma_theta_v1.csv}}', 'sea_lines': ['\\dlw{\\textsc{Coastal dilution: model condition.} $z_{\\mathrm{TIBL}}(x)=\\left(\\frac{2F_Hx}{\\gamma M}\\right)^{\\frac{1}{2}}$, $\\gamma=\\frac{\\partial\\theta}{\\partial z}>0$, steady $F_H>0$, $M>0$; $x$: inland fetch. $\\theta$ profile and surface heat flux required; shoreline and upstream history required for Savannah application}{\\cite[eq.~17.10, extract p.~672]{stull2015}; \\chkref{C12}}', '\\dlw{\\textsc{Mixed-layer growth: reconstruction.} Early-morning $\\theta(z)$ and cumulative heating $Q_{Ak}$ $\\Rightarrow z_i(t)$ by encroachment; entrainment and subsidence $\\Rightarrow\\frac{\\mathrm{d}z_i}{\\mathrm{d}t}=w_e+w_s$. Onshore-indicator sensitivity $\\nRightarrow$ measured $z_i$; unchanged $\\delta_s$ under \\chkref{C12} $\\nRightarrow$ identified vertical mixing}{\\cite[extract pp.~713--714]{stull2015}; \\chkref{C12}}'], 'frs_old': "the sector regressions' non-port sectors are not freight-free, and the port-sector contrast is a lower bound on freight exposure, not its total", 'frs_new': 'registry-listed freight facilities occur outside the terminal wedge; facility presence $\\nRightarrow$ measured emissions or exposure. The sector contrast is not total freight exposure, and no lower-bound inequality follows without emission, transport and background assumptions'}
STAMP = '% v7.100an: met83h TIBL and encroachment conditions into C12; angular/velocity turbulence distinction; FRS lower-bound claim withdrawn. READING_NOTES BP; METHOD_NOTES BQ.'

def unique(lines, predicate, title):
    hits = [i for i,l in enumerate(lines) if predicate(l)]
    if len(hits) != 1: raise ValueError(f'{title}: expected 1 anchor, found {len(hits)}; file not changed')
    return hits[0]

def transform(text):
    if STAMP in text: raise ValueError('already applied; file not changed')
    lines=text.splitlines()
    ir=unique(lines,lambda l:l.startswith(CFG['ratio_prefix']),'turbulence ratio line')
    it=unique(lines,lambda l:l.startswith(CFG['tke_prefix']),'TKE line')
    ic=unique(lines,lambda l:l.startswith(r'\begin{derivation}{\chkref{C12}'),'C12 derivation')
    end=next((j for j in range(ic+1,len(lines)) if lines[j].strip()==r'\end{derivation}'),None)
    if end is None: raise ValueError('C12 end missing; file not changed')
    iff=unique(lines,lambda l:l.startswith(r'\dlw{\textsc{Freight land use.}'),'FRS line')
    if lines[iff].count(CFG['frs_old'])!=1: raise ValueError('FRS predicate differs; file not changed')
    for value in [CFG['ratio'],CFG['tke'],*CFG['sea_lines']]:
        if value.count('{')!=value.count('}'): raise ValueError('replacement braces differ')
    lines[ir]=CFG['ratio']; lines[it]=CFG['tke']
    lines[iff]=lines[iff].replace(CFG['frs_old'],CFG['frs_new'])
    lines[end:end]=CFG['sea_lines']
    stamps=[i for i,l in enumerate(lines) if l.startswith('% v7.100')]
    if not stamps: raise ValueError('version-comment anchor missing; file not changed')
    lines.insert(max(stamps)+1,STAMP)
    result='\n'.join(lines)+('\n' if text.endswith('\n') else '')
    return result,dict(ratio=ir+1,budget=it+1,C12_insert_before=end+1,FRS=iff+1)

def selftest():
    source='\n'.join(['% v7.100am: fixture','unrelated KEEP',CFG['ratio_prefix']+' old}{source}',CFG['tke_prefix']+' old}{source}',r'\begin{derivation}{\chkref{C12} sea-breeze term}',r'\dl{original}{source}',r'\end{derivation}',r'\dlw{\textsc{Freight land use.} '+CFG['frs_old']+'}{source}'])
    out,info=transform(source)
    assert 'unrelated KEEP' in out and r'\dl{original}{source}' in out
    assert CFG['frs_old'] not in out and all(s in out for s in CFG['sea_lines'])
    assert out.index(CFG['sea_lines'][0])<out.index(r'\end{derivation}')
    for bad in (out,source.replace(CFG['ratio_prefix'],'missing')):
        try: transform(bad)
        except ValueError: pass
        else: raise AssertionError('failed to reject unsafe input')
    print('selftest passed: all anchors; C12 placement; replacements; missing-anchor refusal; rerun refusal')

def main():
    p=argparse.ArgumentParser(); p.add_argument('--selftest',action='store_true'); p.add_argument('--tex',default='hh_preliminary_analysis.tex'); a=p.parse_args()
    if a.selftest: return selftest()
    path=pathlib.Path(a.tex); text=path.read_text(encoding='utf-8')
    out,info=transform(text)
    temporary=path.with_suffix(path.suffix+'.tmp'); temporary.write_text(out,encoding='utf-8',newline='\n'); temporary.replace(path)
    print('before',len(text),hashlib.sha256(text.encode()).hexdigest()[:16])
    print('after ',len(out),hashlib.sha256(out.encode()).hexdigest()[:16],info)
if __name__=='__main__': main()
