"""Verify the versioned CEAR bundle and optionally install exactly those bytes."""
import argparse,ast,hashlib,json,shutil
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('--install'); a=p.parse_args()
root=Path(__file__).resolve().parent
m=json.loads((root/'MANIFEST_COUNT_NIGHT_v021.json').read_text())
for f,expected in m.items():
    data=(root/f).read_bytes()
    assert len(data)==expected['bytes'], f+' size mismatch'
    assert hashlib.sha256(data).hexdigest()==expected['sha256'], f+' hash mismatch'
    ast.parse(data.decode('utf-8'))
    print('VERIFIED',f,len(data),'bytes',expected['sha256'],flush=True)
if a.install:
    target=Path(a.install).resolve(); assert target.is_dir(),target
    for f,expected in m.items():
        dst=target/f; backup=target/(f+'.pre_countnight_v021.bak')
        if dst.exists() and not backup.exists(): shutil.copy2(dst,backup)
        shutil.copyfile(root/f,dst)
        assert hashlib.sha256(dst.read_bytes()).hexdigest()==expected['sha256']
        print('INSTALLED',dst,flush=True)
