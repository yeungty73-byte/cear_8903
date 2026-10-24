#!/usr/bin/env python
"""CEAR recovery: preserve local work, resolve the known ignore conflict, inspect actual Lane inputs.
Default is inspection only. --apply performs the documented local recovery. Never commits or pushes.
"""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime

RAW_REL = Path('open_data/HOLC_2022')
EXPECTED = ('HOLC.all.20220304.csv', 'HOLC.pwms.20220304.xlsx', 'README.HOLC.all.txt')
REQUIRED_IGNORES = ('open_data/lane2022/lane2022_HOLC_all_20220304.csv',
                    'open_data/HOLC_2022/HOLC.all.20220304.csv', 'dropbox_creds.txt')

def git(root, *args, check=True, binary=False):
    r = subprocess.run(['git', *args], cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if check and r.returncode:
        raise RuntimeError('git ' + ' '.join(args) + ': ' + r.stderr.decode('utf-8', 'replace'))
    return r.stdout if binary else r.stdout.decode('utf-8', 'replace')

def safe_relative(name):
    p = Path(name)
    if p.is_absolute() or '..' in p.parts:
        raise RuntimeError('Unsafe repository-relative path: ' + name)
    return p

def resolve_ignore(raw):
    text = raw.decode('utf-8-sig')
    nl = '\r\n' if b'\r\n' in raw else '\n'
    lines = text.splitlines()
    out, state, conflicts = [], None, 0
    for line in lines:
        if line.startswith('<<<<<<<'):
            if state is not None: raise RuntimeError('Nested ignore conflict; stopped')
            if line != '<<<<<<< Updated upstream': raise RuntimeError('Unexpected conflict label; stopped')
            state = 'upstream'; conflicts += 1
        elif line.startswith('|||||||'):
            raise RuntimeError('Unexpected diff3 conflict; stopped')
        elif line == '=======':
            if state != 'upstream': raise RuntimeError('Unexpected conflict separator')
            state = 'stashed'
        elif line.startswith('>>>>>>>'):
            if state != 'stashed' or line != '>>>>>>> Stashed changes':
                raise RuntimeError('Unexpected conflict terminator')
            state = None
        else:
            if state is not None and line.strip() and not line.startswith('#') and line not in REQUIRED_IGNORES:
                raise RuntimeError('Additional conflicting rule requires review: ' + line)
            out.append(line)
    if state is not None or conflicts > 1: raise RuntimeError('Unexpected ignore conflict shape')
    for line in REQUIRED_IGNORES:
        if line not in out: out.append(line)
    return (nl.join(out).rstrip() + nl).encode('utf-8'), conflicts

def changed_paths(root):
    raw = git(root, 'diff', '--name-only', '-z', 'HEAD', binary=True)
    return sorted(set(x.decode('utf-8', 'surrogateescape') for x in raw.split(b'\0') if x))

def backup(root):
    base = root.parent / (root.name + '_recovery_backups')
    base.mkdir(exist_ok=True)
    dest = Path(tempfile.mkdtemp(prefix=datetime.now().strftime('%Y%m%d_%H%M%S_'), dir=base))
    (dest / 'status_before.txt').write_text(git(root, 'status', '--short'), encoding='utf-8')
    (dest / 'stash_list.txt').write_text(git(root, 'stash', 'list'), encoding='utf-8')
    (dest / 'head.txt').write_text(git(root, 'rev-parse', 'HEAD'), encoding='utf-8')
    for name, args in [('staged.patch', ('diff', '--cached', '--binary')),
                       ('unstaged.patch', ('diff', '--binary'))]:
        (dest / name).write_bytes(git(root, *args, binary=True))
    ip = Path(git(root, 'rev-parse', '--git-path', 'index').strip())
    if not ip.is_absolute(): ip = root / ip
    if ip.exists(): shutil.copy2(ip, dest / 'index.before')
    saved = []
    for name in changed_paths(root):
        p = safe_relative(name); src = root / p
        if src.is_symlink(): raise RuntimeError('Symlink needs separate review: ' + name)
        if src.is_file():
            dst = dest / 'working_files' / p; dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst); saved.append(name)
    (dest / 'saved_paths.json').write_text(json.dumps(saved, indent=2), encoding='utf-8')
    return dest, len(saved)

def inspect_lane(root, emit):
    folder = root / RAW_REL
    emit('\nLANE ORIGINAL INPUTS: ' + str(folder))
    if not folder.exists():
        emit('Input folder missing. No extraction attempted.'); return
    for p in sorted(folder.iterdir()):
        if p.is_file(): emit(f'FILE {p.name} | {p.stat().st_size} bytes')
    rd = folder / EXPECTED[2]
    if rd.exists():
        emit('\nREADME (first 160 lines):')
        emit('\n'.join(rd.read_text(encoding='utf-8-sig', errors='replace').splitlines()[:160]))
    cp = folder / EXPECTED[0]
    if cp.exists():
        emit('\nCSV HEADER AND FIRST THREE OBSERVED ROWS:')
        with cp.open(encoding='utf-8-sig', errors='replace', newline='') as f:
            reader = csv.reader(f)
            for i, row in enumerate(reader):
                emit(json.dumps(row, ensure_ascii=True))
                if i >= 3: break
    xp = folder / EXPECTED[1]
    if xp.exists():
        emit('\nWORKBOOK SHEETS AND SAVANNAH ROWS:')
        try:
            import pandas as pd
            for sheet, d in pd.read_excel(xp, sheet_name=None, dtype=str).items():
                emit('SHEET ' + sheet + ' | columns ' + repr(list(d.columns)))
                mask = d.fillna('').apply(lambda col: col.str.contains('Savannah', case=False, regex=False)).any(axis=1)
                emit(d.loc[mask].head(20).to_csv(index=False) if mask.any() else 'No Savannah row under default header; preview:\n' + d.head(8).to_csv(index=False))
        except Exception as e:
            emit('Workbook inspection could not finish: ' + repr(e))
    emit('No source file moved, renamed, or edited; no analytical output generated.')

def main(root, apply=False):
    root = Path(root).resolve()
    actual = Path(git(root, 'rev-parse', '--show-toplevel').strip()).resolve()
    if actual != root: raise RuntimeError('Run at the repository root, not a subfolder')
    unresolved = git(root, 'diff', '--name-only', '--diff-filter=U').splitlines()
    if set(unresolved) - {'.gitignore'}:
        raise RuntimeError('Other unmerged paths need review: ' + repr(unresolved))
    for op in ('MERGE_HEAD', 'rebase-merge', 'rebase-apply', 'CHERRY_PICK_HEAD'):
        p = Path(git(root, 'rev-parse', '--git-path', op).strip())
        if not p.is_absolute(): p = root / p
        if p.exists(): raise RuntimeError('An active Git operation needs review: ' + op)
    ignore = root / '.gitignore'
    repaired, count = resolve_ignore(ignore.read_bytes())
    report = []
    def emit(s): report.append(str(s)); print(s)
    emit('CEAR RECOVERY | ' + ('APPLY' if apply else 'INSPECTION ONLY'))
    emit('Current HEAD: ' + git(root, 'rev-parse', '--short', 'HEAD').strip())
    emit('Unmerged paths: ' + repr(unresolved))
    if apply:
        dest, n = backup(root)
        emit(f'BACKUP OUTSIDE REPOSITORY: {dest} ({n} working files plus index and patches)')
        if count or ignore.read_bytes() != repaired:
            ignore.write_bytes(repaired)
        git(root, 'reset', 'HEAD', '--', '.gitignore')
        git(root, 'restore', '--staged', '--', '.')
        left = git(root, 'diff', '--name-only', '--diff-filter=U').strip()
        staged = git(root, 'diff', '--cached', '--name-only').strip()
        if left or staged: raise RuntimeError('Recovery verification failed: unmerged/staged paths remain')
        emit('IGNORE: both Lane raw exclusions and Dropbox-credentials exclusion retained.')
        emit('GIT: no unmerged paths; staging area empty. Working files and stash entries preserved.')
        bad = root / 'met/lane2022_savannah_pwm_v1.csv'
        if bad.exists():
            emit('CAUTION: production PWM filename still exists; not moved automatically. Treat as unverified.')
        emit('No pull, commit, push, stash apply/drop, or working-tree reset performed.')
    inspect_lane(root, emit)
    if apply:
        rp = dest / 'CEAR_recovery_report.txt'
        rp.write_text('\n'.join(report) + '\n', encoding='utf-8')
        shutil.copy2(rp, root / 'CEAR_recovery_report.txt')
        print('REPORT: CEAR_recovery_report.txt (also preserved in the backup)')
    return report

def selftest():
    conflict = b'__pycache__/\r\n<<<<<<< Updated upstream\r\nopen_data/lane2022/lane2022_HOLC_all_20220304.csv\r\nopen_data/HOLC_2022/HOLC.all.20220304.csv\r\n=======\r\ndropbox_creds.txt\r\n>>>>>>> Stashed changes\r\n'
    fixed, n = resolve_ignore(conflict)
    assert n == 1 and b'<<<<<<<' not in fixed and all(x.encode() in fixed for x in REQUIRED_IGNORES)
    assert resolve_ignore(fixed)[0] == fixed
    try: resolve_ignore(conflict.replace(b'dropbox_creds.txt', b'!special-case.csv'))
    except RuntimeError: pass
    else: raise AssertionError('Unexpected conflict rule was accepted')
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / 'repo'; root.mkdir()
        git(root, 'init'); git(root, 'config', 'user.email', 'test@example.invalid'); git(root, 'config', 'user.name', 'Test')
        (root / '.gitignore').write_bytes(b'__pycache__/\n')
        (root / 'work.txt').write_text('committed')
        git(root, 'add', '.gitignore', 'work.txt'); git(root, 'commit', '-m', 'fixture')
        (root / 'work.txt').write_text('staged version'); git(root, 'add', 'work.txt')
        (root / 'work.txt').write_text('newest local version')
        (root / '.gitignore').write_bytes(conflict)
        head = git(root, 'rev-parse', 'HEAD')
        main(root, True)
        assert git(root, 'rev-parse', 'HEAD') == head
        assert (root / 'work.txt').read_text() == 'newest local version'
        assert not git(root, 'diff', '--cached', '--name-only').strip()
        b = next((root.parent / 'repo_recovery_backups').iterdir())
        assert (b / 'working_files/work.txt').read_text() == 'newest local version'
        assert b'staged version' in (b / 'staged.patch').read_bytes()
        assert (root / 'CEAR_recovery_report.txt').exists()
    print('SELFTEST PASS: exclusion union, idempotence, unexpected-rule refusal, backups, index-only unstage, unchanged HEAD and working file.')

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default='.')
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    try:
        if a.selftest: selftest()
        else: main(a.root, a.apply)
    except Exception as e:
        print('STOP: ' + str(e), file=sys.stderr); sys.exit(1)
