#!/usr/bin/env python
"""Reproduce Lane 2022 Savannah workbook from original block data, with PHOLC weights.
No Git operations, no source edits, no manuscript edits. Selftests use temporary directories only.
Production outputs are released only after all matching workbook entries pass validation.
"""
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import numpy as np
import pandas as pd

RACES = ('asian', 'black', 'hispanic', 'white', 'other', 'total')
REQUIRED = ('CUA','City','GEOID','grade','PHOLC',*RACES,'no2','pm25')
TARGET = 'Savannah, GA'
ATOL, RTOL = 1e-5, 1e-5

def sha256(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for buf in iter(lambda: f.read(1024*1024), b''): h.update(buf)
    return h.hexdigest()

def norm(s): return s.fillna('').astype(str).str.strip()

def collect(source, chunksize=100000):
    header = pd.read_csv(source, nrows=0).columns
    absent = set(REQUIRED) - set(header)
    if absent: raise ValueError('Missing source columns: ' + repr(sorted(absent)))
    parts, scanned = [], 0
    for chunk in pd.read_csv(source, dtype=str, usecols=list(REQUIRED), chunksize=chunksize):
        scanned += len(chunk)
        take = norm(chunk['CUA']).eq(TARGET)
        if take.any(): parts.append(chunk.loc[take].copy())
        print(f'Scanned {scanned:,} national rows; selected {sum(len(p) for p in parts):,} Savannah CUA rows', flush=True)
    if not parts: raise ValueError('No exact Savannah, GA CUA rows found; no output released')
    data = pd.concat(parts, ignore_index=True)
    for c in ('CUA','City','grade','GEOID'): data[c] = norm(data[c])
    data['grade'] = data['grade'].str.upper()
    for c in ('PHOLC',*RACES,'no2','pm25'):
        data[c] = pd.to_numeric(data[c], errors='raise')
        if not np.isfinite(data[c]).all(): raise ValueError('Nonfinite numeric values in ' + c)
    if not data['PHOLC'].between(0,1).all(): raise ValueError('PHOLC outside [0,1]')
    if (data[list(RACES)] < 0).any().any(): raise ValueError('Negative population')
    key = ['CUA','City','GEOID','grade']
    if data.duplicated(key).any(): raise ValueError('Repeated CUA/City/GEOID/grade rows require review; not silently deduplicated')
    return data, scanned

def weighted_mean(data, race, pollutant):
    weights = data[race].to_numpy() * data['PHOLC'].to_numpy()
    den = weights.sum()
    return (float(np.dot(weights, data[pollutant].to_numpy()) / den) if den > 0 else np.nan, float(den))

def calculate(data):
    mapped = data[data['grade'].isin(list('ABCD'))]
    city = mapped[mapped['City'].eq(TARGET)]
    if city.empty: raise ValueError('No mapped Savannah city rows')
    rows = []
    for pollutant in ('no2','pm25'):
        baseline, _ = weighted_mean(mapped, 'total', pollutant)
        for race in RACES:
            for grade in (*'ABCD','H'):
                group = city if grade == 'H' else city[city['grade'].eq(grade)]
                value, population = weighted_mean(group, race, pollutant)
                rows.append(dict(CUA=TARGET, City=TARGET, Year=2010, Pollutant=pollutant,
                    race=race, grade=grade, block_grade_rows=len(group),
                    allocated_population=population, pwm=value,
                    intraurban=value-baseline, mapped_CUA_total_baseline=baseline))
    return pd.DataFrame(rows)

def validate(calculated, workbook):
    expected = pd.read_excel(workbook, sheet_name='City PWM')
    need = ['City','Year','Pollutant','Race/Ethnicity','HOLC Grade','PWM','Intraurban (Adjusted) PWM']
    if set(need) - set(expected): raise ValueError('Unexpected City PWM workbook schema')
    expected = expected.loc[norm(expected['City']).eq(TARGET) & pd.to_numeric(expected['Year'],errors='coerce').eq(2010)].copy()
    expected = expected.rename(columns={'Race/Ethnicity':'race','HOLC Grade':'grade',
        'PWM':'published_pwm','Intraurban (Adjusted) PWM':'published_intraurban'})
    for c in ('race','Pollutant'): expected[c] = norm(expected[c]).str.lower()
    expected['grade'] = norm(expected['grade']).str.upper()
    keys = ['Pollutant','race','grade']
    expected = expected[expected['grade'].isin([*'ABCD','H']) & expected['race'].isin(RACES) & expected['Pollutant'].isin(['no2','pm25'])]
    if len(expected) != 60 or expected.duplicated(keys).any():
        raise ValueError(f'Expected 60 unique Savannah pollutant/race/grade rows, got {len(expected)}')
    comp = calculated.merge(expected[keys+['published_pwm','published_intraurban']],on=keys,how='outer',validate='one_to_one',indicator=True)
    for c in ('published_pwm','published_intraurban'): comp[c] = pd.to_numeric(comp[c],errors='raise')
    comp['pwm_abs_error'] = abs(comp['pwm']-comp['published_pwm'])
    comp['intraurban_abs_error'] = abs(comp['intraurban']-comp['published_intraurban'])
    comp['pwm_pass'] = np.isclose(comp['pwm'],comp['published_pwm'],atol=ATOL,rtol=RTOL,equal_nan=False)
    comp['intraurban_pass'] = np.isclose(comp['intraurban'],comp['published_intraurban'],atol=ATOL,rtol=RTOL,equal_nan=False)
    comp['pass'] = comp['_merge'].eq('both') & comp['pwm_pass'] & comp['intraurban_pass']
    return comp

def pipeline(source, workbook, destination, chunksize=100000):
    source, workbook, destination = Path(source), Path(workbook), Path(destination)
    if not source.is_file() or not workbook.is_file(): raise FileNotFoundError('Original CSV or workbook missing; no alternative path guessed')
    destination.mkdir(parents=True,exist_ok=False)
    data, scanned = collect(source,chunksize)
    data.to_csv(destination/'savannah_CUA_block_rows.csv',index=False)
    calculated = calculate(data)
    calculated.to_csv(destination/'CANDIDATE_pwm_NOT_YET_VALIDATED.csv',index=False)
    comparison = validate(calculated,workbook)
    comparison.to_csv(destination/'workbook_validation.csv',index=False)
    passed = bool(comparison['pass'].all())
    manifest = dict(status='PASS' if passed else 'FAIL_NO_RELEASE', target=TARGET, exposure_year=2010,
        source_csv=str(source.resolve()), source_csv_bytes=source.stat().st_size, source_csv_sha256=sha256(source),
        workbook=str(workbook.resolve()), workbook_sha256=sha256(workbook), national_rows_scanned=scanned,
        savannah_CUA_block_grade_rows=len(data), savannah_city_mapped_rows=int((data.City.eq(TARGET)&data.grade.isin(list('ABCD'))).sum()),
        population_weight='race_population * PHOLC', intraurban_baseline='all A-D mapped rows in Savannah CUA, total population',
        compared_rows=len(comparison),passed_rows=int(comparison['pass'].sum()),atol=ATOL,rtol=RTOL,
        interpretation='Descriptive reproduction of modeled 2010 concentrations; not 2026 observations or a causal estimate')
    (destination/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    print(f"WORKBOOK VALIDATION: {manifest['passed_rows']}/{len(comparison)} rows pass",flush=True)
    if passed:
        calculated.to_csv(destination/'VERIFIED_savannah_2010_pwm.csv',index=False)
        print(calculated[calculated.race.eq('total')][['Pollutant','grade','allocated_population','pwm','intraurban']].to_string(index=False))
        print('PASS: verified descriptive 2010 tables released in ' + str(destination))
    else:
        print(comparison.loc[~comparison['pass'],['Pollutant','race','grade','pwm_abs_error','intraurban_abs_error']].to_string(index=False))
        print('STOP: workbook mismatch. No VERIFIED output created; do not interpret candidate results.')
    return passed, manifest

def selftest():
    import contextlib, io
    with tempfile.TemporaryDirectory() as td:
        root=Path(td)
        rows=[]
        for i,g in enumerate('ABCD'):
            for j,(fraction,pop) in enumerate([(0.2,10),(0.8,90)]):
                row=dict(CUA=TARGET,City=TARGET,GEOID=f'0130510000000{i}{j}',grade=g,PHOLC=fraction,
                    no2=5+i+(3 if j else 0),pm25=9+0.2*i+0.3*j)
                for k,r in enumerate(RACES): row[r]=pop+(k if j else 2*k)
                rows.append(row)
        data=pd.DataFrame(rows)
        unrelated=data.iloc[[0]].copy(); unrelated['CUA']='Atlanta, GA'; unrelated['City']='Atlanta, GA'
        all_data=pd.concat([unrelated,data],ignore_index=True)
        source=root/'original.csv'; all_data.to_csv(source,index=False)
        expected=[]
        for pol in ('no2','pm25'):
            ww=data.total*data.PHOLC; base=float((ww*data[pol]).sum()/ww.sum())
            for race in RACES:
                for grade in (*'ABCD','H'):
                    d=data if grade=='H' else data[data.grade.eq(grade)]
                    w=d[race]*d.PHOLC; mean=float((w*d[pol]).sum()/w.sum())
                    expected.append({'City':TARGET,'Year':2010,'Pollutant':pol,'Race/Ethnicity':race,
                        'HOLC Grade':grade,'PWM':mean,'Intraurban (Adjusted) PWM':mean-base})
        book=root/'original.xlsx'
        with pd.ExcelWriter(book) as w: pd.DataFrame(expected).to_excel(w,sheet_name='City PWM',index=False)
        before=(sha256(source),sha256(book))
        with contextlib.redirect_stdout(io.StringIO()):
            ok,m=pipeline(source,book,root/'test_pass',chunksize=3)
        assert ok and m['passed_rows']==60 and m['savannah_CUA_block_grade_rows']==8
        out=pd.read_csv(root/'test_pass/VERIFIED_savannah_2010_pwm.csv')
        a=out[(out.race=='total')&(out.grade=='A')&(out.Pollutant=='no2')].pwm.iloc[0]
        naive=np.average([5,8],weights=[20,100])
        assert abs(a-naive)>0.1, 'Test did not distinguish PHOLC weighting'
        wrong=pd.DataFrame(expected); wrong.loc[0,'PWM']+=1
        badbook=root/'wrong.xlsx'
        with pd.ExcelWriter(badbook) as w: wrong.to_excel(w,sheet_name='City PWM',index=False)
        with contextlib.redirect_stdout(io.StringIO()):
            bad,_=pipeline(source,badbook,root/'test_fail',chunksize=3)
        assert not bad and not (root/'test_fail/VERIFIED_savannah_2010_pwm.csv').exists()
        assert before==(sha256(source),sha256(book))
    print('SELFTEST PASS: PHOLC weighting, exact city selection, all 60 workbook checks, wrong-workbook refusal, unchanged inputs; temporary outputs only.')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',default='.')
    ap.add_argument('--selftest',action='store_true')
    a=ap.parse_args()
    try:
        if a.selftest: selftest()
        else:
            root=Path(a.root).resolve(); raw=root/'open_data/HOLC_2022'
            dest=root/'met/lane2022_validation'/datetime.now().strftime('run_%Y%m%d_%H%M%S_%f')
            passed,_=pipeline(raw/'HOLC.all.20220304.csv',raw/'HOLC.pwms.20220304.xlsx',dest)
            sys.exit(0 if passed else 2)
    except Exception as e:
        print('STOP: '+repr(e),file=sys.stderr); sys.exit(1)
