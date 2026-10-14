"""CEAR count/night runner v1: inspect scripts, capture both logs, and verify outputs.
Standard library only. No changes to analysis scripts, TeX, data, or Git state.
"""
import argparse, ast, hashlib, subprocess, sys, traceback
from pathlib import Path

SPECS = [
 ('hh_count_septest.py', {'load_daily','block_means','compute','selftest'},
  'count_covdiagnostics_stdout_v2.txt', ['met/hh_count_covdiagnostics_v2.csv','met/hh_count_input_qa_v2.csv']),
 ('hh_night_grid_v02.py', {'panels','compute','selftest'},
  'night_grid_stdout_v2.txt', ['met/hh_night_grid_v2.csv','met/hh_night_coverage_v2.csv',
   'met/hh_night_jointcorr_v2.csv','met/hh_heavy_bin_proxy_v2.csv','met/hh_night_input_qa_v2.csv'])]

def inspect_script(p, required):
    data=p.read_bytes(); source=data.decode('utf-8-sig'); tree=ast.parse(source,filename=str(p))
    funcs={n.name for n in tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))}
    guards=[n for n in tree.body if isinstance(n,ast.If) and '__name__' in ast.unparse(n.test) and '__main__' in ast.unparse(n.test)]
    report=[f'file={p}',f'bytes={len(data)}',f'sha256={hashlib.sha256(data).hexdigest()}',
            f'functions={sorted(funcs)}',f'main_guard_count={len(guards)}',
            f'first_line={source.splitlines()[0] if source.splitlines() else "EMPTY"}']
    missing=required-funcs
    if missing: report.append(f'INVALID: missing functions {sorted(missing)}')
    if not guards: report.append('INVALID: missing top-level main guard')
    return not missing and bool(guards),report

def run_step(root, script, args, logfile, timeout):
    command=[sys.executable,'-u',str(root/script)]+args
    with (root/logfile).open('w',encoding='utf-8') as f:
        f.write('COMMAND: '+repr(command)+'\n'); f.flush()
        try:
            r=subprocess.run(command,cwd=root,stdout=f,stderr=subprocess.STDOUT,timeout=timeout)
            code=r.returncode
        except Exception:
            traceback.print_exc(file=f); code=998
        f.write(f'\nRUNNER_EXIT_CODE={code}\n')
    text=(root/logfile).read_text(encoding='utf-8',errors='replace')
    return code,text

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',default='.'); ap.add_argument('--timeout',type=int,default=1800)
    a=ap.parse_args(); root=Path(a.root).resolve()
    report=[f'ROOT={root}',f'PYTHON={sys.executable}',f'VERSION={sys.version}',
            'Expected last-delivery sizes: count 8733 bytes; night 7889 bytes (size alone is not an integrity proof).']
    print('\n'.join(report),flush=True)
    all_ok=True
    for script,required,logfile,outputs in SPECS:
        print('\nINSPECT '+script,flush=True)
        try: valid,lines=inspect_script(root/script,required)
        except Exception:
            valid=False; lines=[traceback.format_exc()]
        report+=lines; print('\n'.join(lines),flush=True)
        if not valid:
            report.append('SKIPPED: script validation failed'); all_ok=False; continue
        testlog=script.removesuffix('.py')+'_selftest_v2.txt'
        code,text=run_step(root,script,['--selftest'],testlog,a.timeout)
        passed=code==0 and 'selftest passed' in text.lower()
        report.append(f'{script}: selftest exit={code}, success_marker={passed}, log={testlog}')
        print(text,flush=True)
        if not passed:
            report.append('SKIPPED: no successful selftest marker'); all_ok=False; continue
        print('RUN '+script+' -> '+logfile,flush=True)
        before={name:(root/name).stat().st_mtime_ns if (root/name).exists() else None for name in outputs}
        code,text=run_step(root,script,[],logfile,a.timeout)
        report.append(f'{script}: data run exit={code}, log={logfile}')
        print('\n'.join(text.splitlines()[-35:]),flush=True)
        all_ok &= code==0
        for name in outputs:
            p=root/name
            fresh=p.exists() and p.stat().st_size>0 and p.stat().st_mtime_ns!=before[name]
            report.append(f'OUTPUT {name}: exists={p.exists()}, fresh_nonempty={fresh}')
            all_ok &= fresh
    report.append(f'ALL_STEPS_OK={all_ok}')
    (root/'count_night_run_report_v2.txt').write_text('\n'.join(report)+'\n',encoding='utf-8')
    print('\n'.join(report[-12:]),flush=True)
    return 0 if all_ok else 1

if __name__=='__main__': raise SystemExit(main())
