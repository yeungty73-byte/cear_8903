import os, sys, subprocess, json, hashlib, datetime as dt, shutil
from pathlib import Path

# CEAR checkpoint: process completed satellite raw files, rebuild derived outputs, refresh git staging, and mirror the
# working project to E:. It NEVER runs git commit/push and NEVER deletes source files. Store/run ONLY from:
#   C:\Users\TimothyLeung\cear_8903_repo\checkpoint.py
HOME = Path(r"C:\Users\TimothyLeung")
REPO = HOME / "cear_8903_repo"
ARCHIVE = Path(r"E:\cear_8903")
ACTIVE_DIRS = ["sat_tempo", "sat_tropomi", "met", "purpleair", "ga511", "airq", "events"]
RAW_DIRS = ["sat_tempo", "sat_tropomi"]


def run(cmd, cwd=REPO, check=True):
    print("\n> " + " ".join(map(str, cmd)), flush=True)
    return subprocess.run(cmd, cwd=cwd, text=True, check=check)


def robocopy(src, dst, exclude_git=False):
    cmd = ["robocopy", str(src), str(dst), "/E", "/COPY:DAT", "/DCOPY:DAT", "/Z", "/R:2", "/W:2", "/FFT"]
    if exclude_git:
        cmd += ["/XD", ".git", "__pycache__"]
    print("\n> " + " ".join(cmd), flush=True)
    p = subprocess.run(cmd, text=True)
    # Robocopy 0=no change, 1=files copied, <=7=successful copy with minor differences; >=8=failure.
    if p.returncode >= 8:
        raise RuntimeError(f"robocopy failed ({p.returncode}) for {src}")
    print(f"robocopy exit {p.returncode} (0-7 is success)")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def file_stats(path):
    if not path.exists():
        return {"exists": False}
    if path.is_file():
        return {"exists": True, "files": 1, "bytes": path.stat().st_size}
    n, b = 0, 0
    for r, _, fs in os.walk(path):
        for f in fs:
            p = Path(r) / f
            try:
                b += p.stat().st_size; n += 1
            except OSError:
                pass
    return {"exists": True, "files": n, "bytes": b}


def check_sat(product):
    d = HOME / product
    raw = d / "raw"
    fetched = d / "fetched.json"
    processed = d / "processed.json"
    daily = d / "daily.csv"
    out = {"raw": file_stats(raw), "daily": file_stats(daily)}
    for name, p in [("fetched_blocks", fetched), ("processed_files", processed)]:
        try:
            out[name] = len(json.load(open(p)))
        except Exception:
            out[name] = None
    return out


def main():
    if Path.cwd().resolve() != REPO.resolve():
        sys.exit(f"Run this from {REPO}; current folder is {Path.cwd()}")
    if not ARCHIVE.exists():
        sys.exit(f"E: archive missing: {ARCHIVE}")
    # No downloads: process all existing raw subsets, then refresh the HH derived files and event flags.
    run([sys.executable, "sat_batch.py", "--tempo", "--tropomi", "--process-only"])
    run([sys.executable, "hh_hourly_join.py"])
    run([sys.executable, "hms_smoke.py"])
    # repo_prep copies small derived DATA from HOME to this repository and scans it for secrets.
    run([sys.executable, "repo_prep.py"])

    # Mirror C working data plus source-controlled working tree to E. Raw satellite subsets are included in active
    # archive but excluded by .gitignore from GitHub. Existing E archive/raw material is never touched.
    for d in ACTIVE_DIRS:
        src = HOME / d
        if src.exists():
            robocopy(src, ARCHIVE / "active" / d)
    robocopy(REPO, ARCHIVE / "repo_working", exclude_git=True)

    sat = {p: check_sat(p) for p in ("sat_tempo", "sat_tropomi")}
    free = shutil.disk_usage(ARCHIVE.drive + "\\").free
    status = subprocess.run(["git", "status", "--short"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    now = dt.datetime.now().astimezone()
    lines = ["# CEAR checkpoint", "", f"Created: {now:%Y-%m-%d %H:%M %Z}", f"Git commit before next commit: `{head}`", "",
             "## Satellite processing", ""]
    for p, x in sat.items():
        lines += [f"- **{p}**: raw {x['raw'].get('files', 0):,} files / {x['raw'].get('bytes', 0)/2**30:.2f} GB; "
                  f"fetched blocks {x['fetched_blocks']}; processed files {x['processed_files']}; daily summary exists {x['daily'].get('exists')}"]
    lines += ["", "## Backup", "", f"- E: free space after mirror: {free/2**30:.2f} GB", "- E: locations refreshed: `active\\{sat_tempo,sat_tropomi,met,purpleair,ga511,airq,events}` and `repo_working`.",
              "- GitHub remains code/small-derived data only. Raw satellite data is deliberately not committed.", "",
              "## Git status before next commit", "", "```text", status or "clean", "```", "",
              "## Next manual commands", "", "```text", "git add .", "git status", "git commit -m \"Checkpoint: processed satellite data and HH diagnostics\"", "git push", "```"]
    (REPO / "CHECKPOINT.md").write_text("\n".join(lines), encoding="utf-8")
    print("\nWrote CHECKPOINT.md. Review git status, then commit/push manually. No GitHub action was performed by this script.")


if __name__ == "__main__":
    main()
