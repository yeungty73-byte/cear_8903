import os, sys, subprocess, json, hashlib, datetime as dt, shutil
from pathlib import Path

# CEAR checkpoint: finalise existing satellite tables, rebuild derived outputs, refresh git staging, and mirror to E:.
# No downloads, no deletions, no git commit/push. Store/run ONLY from C:\Users\TimothyLeung\cear_8903_repo.
HOME = Path(r"C:\Users\TimothyLeung")
REPO = HOME / "cear_8903_repo"
ARCHIVE = Path(r"E:\cear_8903")
ACTIVE_DIRS = ["sat_tempo", "sat_tropomi", "met", "purpleair", "ga511", "airq", "events"]


def run(cmd):
    print("\n> " + " ".join(map(str, cmd)), flush=True)
    subprocess.run(cmd, cwd=REPO, text=True, check=True)


def robocopy(src, dst, exclude_git=False):
    cmd = ["robocopy", str(src), str(dst), "/E", "/COPY:DAT", "/DCOPY:DAT", "/Z", "/R:2", "/W:2", "/FFT"]
    if exclude_git:
        cmd += ["/XD", ".git", "__pycache__"]
    print("\n> " + " ".join(cmd), flush=True)
    p = subprocess.run(cmd, text=True)
    if p.returncode >= 8:
        raise RuntimeError(f"robocopy failed ({p.returncode}) for {src}")
    print(f"robocopy exit {p.returncode} (0–7 = success)")


def stats(path):
    n = b = 0
    if not path.exists():
        return {"exists": False, "files": 0, "bytes": 0}
    for r, _, fs in os.walk(path):
        for f in fs:
            try:
                b += (Path(r) / f).stat().st_size; n += 1
            except OSError:
                pass
    return {"exists": True, "files": n, "bytes": b}


def main():
    if Path.cwd().resolve() != REPO.resolve():
        sys.exit(f"Run from {REPO}; current folder is {Path.cwd()}")
    if not ARCHIVE.exists():
        sys.exit(f"E: archive missing: {ARCHIVE}")
    run([sys.executable, "sat_finalize.py"])
    run([sys.executable, "hh_hourly_join.py"])
    run([sys.executable, "hms_smoke.py"])
    run([sys.executable, "repo_prep.py"])
    for d in ACTIVE_DIRS:
        src = HOME / d
        if src.exists():
            robocopy(src, ARCHIVE / "active" / d)
    robocopy(REPO, ARCHIVE / "repo_working", exclude_git=True)

    free = shutil.disk_usage(ARCHIVE.drive + "\\").free / 2**30
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    status = subprocess.run(["git", "status", "--short"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    lines = ["# CEAR checkpoint", "", f"Created: {dt.datetime.now().astimezone():%Y-%m-%d %H:%M %Z}",
             f"Git commit before next commit: `{head}`", "", "## Active archive", ""]
    for d in ACTIVE_DIRS:
        x = stats(HOME / d)
        lines.append(f"- `{d}`: {x['files']:,} files, {x['bytes']/2**30:.2f} GB")
    lines += ["", "## Backup", "", f"- E: free space after mirror: {free:.2f} GB", "- `E:\\cear_8903\\active` and `E:\\cear_8903\\repo_working` refreshed.",
              "- GitHub deliberately excludes satellite raw subsets; E: is the local raw-data backup.", "", "## Git status before next commit", "", "```text", status or "clean", "```"]
    (REPO / "CHECKPOINT.md").write_text("\n".join(lines), encoding="utf-8")
    print("\nWrote CHECKPOINT.md. Review git status, then commit/push manually. This script performed no GitHub action.")


if __name__ == "__main__":
    main()
