"""HM48: integrate published HM47 sensitivity results, without refitting or publishing."""
from pathlib import Path
import argparse,hashlib,json
import numpy as np
import pandas as pd
BASE=Path('tex_staged/hm48')
TOKEN=b'\\input{met/hm45_weather/weather_results.tex}'
BEGIN=b'% HM48_WEATHER_BEGIN'
END=b'% HM48_WEATHER_END'

def summarize(r):
    keys=['site','basis','condition'];m=(r.block_days==7)&(r.RH_subset=='all')&(r.outcome=='site_minus_tybee')
    x=r[m].copy()
    if x.duplicated(keys+['target_mode']).any():raise ValueError('Duplicate comparison')
    f=x[x.target_mode=='fixed_observed_target'].set_index(keys).sort_index()
    t=x[x.target_mode=='reweighted_target_sensitivity'].set_index(keys).sort_index()
    if len(f)!=12 or not f.index.equals(t.index):raise ValueError('Expected12 paired target comparisons')
    if not np.isfinite(f[['point','lo95','hi95']]).all().all() or not np.isfinite(t[['point','lo95','hi95']]).all().all():raise ValueError('Non-finite result')
    if not np.allclose(f.point,t.point,rtol=1e-9,atol=1e-9):raise ValueError('Point functionals differ')
    a=pd.DataFrame({'point':f.point,'fixed_lo':f.lo95,'fixed_hi':f.hi95,'reweighted_lo':t.lo95,'reweighted_hi':t.hi95})
    if ((a.fixed_hi<a.fixed_lo)|(a.reweighted_hi<a.reweighted_lo)).any():raise ValueError('Reversed interval')
    a['fixed_excludes_zero']=(a.fixed_hi<0)|(a.fixed_lo>0)
    a['reweighted_excludes_zero']=(a.reweighted_hi<0)|(a.reweighted_lo>0)
    return a.reset_index()

def section(old,a,qualified):
    nf=int(a.fixed_excludes_zero.sum());nr=int(a.reweighted_excludes_zero.sum())
    lines=[old.rstrip(),r'\begin{tcolorbox}[breakable,title={Sensitivity to humidity provenance and target weights}]',r'For block weights $W_b$, distinguish the fixed empirical target $q_j$ above from',r'\[q_j^{(W)}=\frac{\sum_b W_b n_{1jb}}{\sum_{k,b}W_b n_{1kb}}.\]',r'The second target varies the condition-stratum proportions with the same block weights used for both group means. The point functional is unchanged; its distributional model is not.',f'Under seven-day blocks, {nf} of the 12 all-hours paired intervals exclude zero with the fixed target; {nr} exclude zero with the reweighted target. This sensitivity does not establish an absence of weather effects or identify a calibrated replacement model.',f'The row-level provenance check recovers {qualified:,} Tybee hours with observed humidity and matching derived and wide-panel particulate concentrations. The restricted analysis is time-selected and cannot be extrapolated to all panel years.',r'Single-observation and single-block group means remain conditional. Neither longer blocks nor the alternative target establishes correct uncertainty for atmospheric removal or source attribution.',r'\end{tcolorbox}',r'\begin{center}\scriptsize\setlength{\tabcolsep}{2pt}',r'\begin{tabular}{lllll}\toprule',r'Site & Correction & Condition & Fixed 95\% & Reweighted 95\% \\\midrule']
    names={'ogeecheeton':'og','hudson':'hh','woodville':'wv'}
    for x in a.itertuples():
        if x.site not in names or x.basis not in ['EPA','local'] or x.condition not in ['storm','fog']:raise ValueError('Unexpected text in result')
        lines.append(f'{names[x.site]} & {x.basis} & {x.condition} & [{x.fixed_lo:.3f}, {x.fixed_hi:.3f}] & [{x.reweighted_lo:.3f}, {x.reweighted_hi:.3f}] '+r'\\')
    lines.extend([r'\bottomrule\end{tabular}\end{center}',r'Intervals concern condition-minus-dry changes in site-minus-Tybee PM$_{2.5}$, in $\mu\mathrm{g\,m^{-3}}$. Fog denotes the humidity-and-wind proxy, not confirmed fog. These are model sensitivities, not causal verdicts. Sources: \repofile{met/hm47_weather/contrasts.csv} and \repofile{met/hm47_weather/provenance.json}.'])
    return '\n'.join(lines)+'\n'

def integrate(raw,body):
    nl=b'\r\n' if b'\r\n' in raw else b'\n';payload=body.replace('\r\n','\n').encode().replace(b'\n',nl)
    replacement=BEGIN+nl+payload+END
    if BEGIN in raw:
        if raw.count(BEGIN)!=1 or raw.count(END)!=1:raise ValueError('Ambiguous existing amendment')
        actual=raw.split(BEGIN,1)[1].split(END,1)[0]
        if actual!=nl+payload:raise ValueError('Existing amendment differs; prepare a new version')
        return raw
    if raw.count(TOKEN)!=1:raise ValueError('Expected exactly one HM45 input; no guessed placement')
    return raw.replace(TOKEN,replacement,1)

def main(apply):
    paths=[Path('met/hm47_weather/contrasts.csv'),Path('met/hm47_weather/qualified_RH.csv'),Path('met/hm47_weather/provenance.json')]
    for p in paths:
        if not p.is_file():raise ValueError('Missing input '+str(p))
    oldpath=Path('met/hm45_weather/weather_results.tex');old=oldpath.read_text(encoding='utf-8');b=old.encode()
    if hashlib.sha1(b'blob '+str(len(b)).encode()+bytes([0])+b).hexdigest()!='0e1789f10bf0e42ca5134e78fbd312e69db20230':raise ValueError('HM45 fragment changed')
    a=summarize(pd.read_csv(paths[0]));q=pd.read_csv(paths[1]);ty=q[q.site=='tybee']
    if len(ty)!=1:raise ValueError('Tybee qualification row ambiguous')
    body=section(old,a,int(ty.qualified_observed_hours.iloc[0]));source=Path('hh_preliminary_analysis.tex');raw=source.read_bytes();candidate=integrate(raw,body)
    BASE.mkdir(parents=True,exist_ok=True);a.to_csv(BASE/'target_comparison.csv',index=False);(BASE/'weather_section.tex').write_text(body,encoding='utf-8');(BASE/'hh_preliminary_analysis_candidate.tex').write_bytes(candidate)
    manifest={'inputs':[{'path':p.as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in paths+[oldpath]],'source_sha256':hashlib.sha256(raw).hexdigest(),'candidate_sha256':hashlib.sha256(candidate).hexdigest(),'compiled':False,'visual_QA':False,'applied':False}
    if apply and candidate!=raw:
        backup=source.with_name(source.name+'.pre_HM48.bak')
        if backup.exists():raise ValueError('Backup already exists; inspect rather than overwrite')
        backup.write_bytes(raw);source.write_bytes(candidate);manifest['applied']=True
    elif apply:manifest['applied']=True
    (BASE/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    print(a.to_string(index=False));print('Applied:',manifest['applied'],'compiled:False visual_QA:False; original HM45 fragment preserved')

def selftest():
    raw=b'prefix\r\n'+TOKEN+b'\r\nsuffix';body='verified section\n'
    a=integrate(raw,body);assert TOKEN not in a and b'\r\n' in a and integrate(a,body)==a
    try:integrate(b'no anchor',body);raise AssertionError('Missing anchor accepted')
    except ValueError:pass
    try:integrate(a,'different section\n');raise AssertionError('Changed amendment accepted')
    except ValueError:pass
    print('PASS: targeted insertion, CRLF preservation, idempotence, missing-anchor and changed-amendment refusal; synthetic only')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');p.add_argument('--apply',action='store_true');args=p.parse_args();selftest() if args.selftest else main(args.apply)
