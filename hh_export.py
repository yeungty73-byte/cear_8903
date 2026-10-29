r"""
hh_export.py -- mirror the readable half of cear_8903 into the Dropbox research folder.

Destination (default): C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\cear_8903
Copies only: *.py, *.tex, *.md, fig*.pdf, fig*.png, cear_8903_prelim.pdf, DATA_REQUESTS.md, hh_*_v1.csv / hh_*_v2.csv under 300 kB.
Never copies: .git, books/, *.gpkg, *.csv.gz, *.nc, sat_*/, purpleair/, met/, airq/, ga511/, events/, anything over 300 kB,
set_keys.cmd, or any file whose text matches the secret patterns below.  Data stays on E: and in cear_8903_repo.

Usage:  python hh_export.py            (from the repo directory)
        python hh_export.py "D:\other\path"
"""
import os, re, shutil, sys, fnmatch

REPO = os.path.dirname(os.path.abspath(__file__))
DEST = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\cear_8903"
MAX_BYTES = 300_000
INCLUDE = ["*.py", "*.tex", "*.md", "fig*.pdf", "fig*.png", "cear_8903_prelim.pdf", "hh_*_v1.csv", "hh_*_v2.csv"]
EXCLUDE_FILES = ["set_keys.cmd", "hh_tempo_field_v2.csv", "hh_hourly_v2.csv", "*.gpkg", "*.csv.gz", "*.nc", "*.pyc"]
SECRET = re.compile(r"(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36}|eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}|[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}|\b[0-9a-f]{32}\b)", re.I)

def wanted(name):
    return any(fnmatch.fnmatch(name, p) for p in INCLUDE) and not any(fnmatch.fnmatch(name, p) for p in EXCLUDE_FILES)

def clean(path):
    if not path.lower().endswith((".py", ".tex", ".md", ".csv", ".cmd", ".txt")): return True
    try:
        return SECRET.search(open(path, encoding="utf-8", errors="ignore").read()) is None
    except OSError:
        return False

def main():
    os.makedirs(DEST, exist_ok=True)
    copied, skipped = [], []
    for name in sorted(os.listdir(REPO)):
        src = os.path.join(REPO, name)
        if not os.path.isfile(src) or not wanted(name): continue
        if os.path.getsize(src) > MAX_BYTES: skipped.append((name, "size")); continue
        if not clean(src): skipped.append((name, "secret pattern")); continue
        dst = os.path.join(DEST, name)
        if not os.path.exists(dst) or os.path.getmtime(src) > os.path.getmtime(dst) or os.path.getsize(src) != os.path.getsize(dst):
            shutil.copy2(src, dst); copied.append(name)
    total = sum(os.path.getsize(os.path.join(DEST, f)) for f in os.listdir(DEST) if os.path.isfile(os.path.join(DEST, f)))
    print(f"export -> {DEST}\n  copied/updated {len(copied)}: {', '.join(copied) if copied else 'nothing new'}")
    for n, why in skipped: print(f"  skipped {n} ({why})")
    print(f"  folder now {total/1e6:.1f} MB")

if __name__ == "__main__":
    main()
