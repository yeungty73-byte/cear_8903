"""Require non-empty files before running a command; never stage, commit, or push.
Usage: python hh_require_artifacts_v1.py file1 file2 -- python command.py
"""
from pathlib import Path
import subprocess
import sys

def missing_files(paths):
    return [str(p) for p in map(Path, paths) if not p.is_file() or p.stat().st_size == 0]

def main(argv):
    if "--" not in argv:
        print("STOP: provide required files, then -- and the command", file=sys.stderr)
        return 2
    cut = argv.index("--")
    required, command = argv[:cut], argv[cut + 1:]
    if not required or not command:
        print("STOP: required-file list and command must both be non-empty", file=sys.stderr)
        return 2
    bad = missing_files(required)
    if bad:
        print("STOP: missing or empty files: " + ", ".join(bad), file=sys.stderr)
        return 2
    print("Verified non-empty files: " + ", ".join(required), flush=True)
    try:
        return subprocess.run(command).returncode
    except OSError as exc:
        print("STOP: " + str(exc), file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
