import os, re, shutil, glob, sys

# Refreshes the git working folder, runs a secret scan, and (with --mirror) mirrors the active data set to E:.
# RULE: scripts and docs (*.py, *.md) live ONLY in REPO (C:\Users\TimothyLeung\cear_8903_repo) - this script never
# copies code. DATA lives in HOME (C:\Users\TimothyLeung) because the scripts write there; small derived data is
# copied into REPO here. Large/raw data stays off-repo (E:\cear_8903 + .gitignore).
HOME = r"C:\Users\TimothyLeung"
REPO = os.path.join(HOME, "cear_8903_repo")
ARCHIVE, MIN_FREE_GB = r"E:\cear_8903", 0.5   # mirror copies deltas only; the guard is against a full disk, not a quota
MAX_MB = 50  # GitHub warns at 50 MiB, blocks at 100 MiB per file
EXPECT = ["hpms_panel_v11.py", "hpms_xwalk_geo.py", "hpms_fetch_bts.py", "hpms_truck_probe.py", "sat_batch.py",
          "airq_pull.py", "aqs_clean.py", "ga511_poll.py", "ksav_pull.py", "purpleair_pull.py", "hh_hourly_join.py",
          "hms_smoke.py", "repo_prep.py", "README.md"]
DATA = ["hpms_chatham_201[1-5]_zip.csv", "hpms_chatham_2017_zip.csv", "hpms_chatham_2016_v[34].csv",
        "hpms_chatham_20[12][0-9].csv", "hpms_chatham_20??.gpkg", "hpms_geo_*.gpkg", "hpms_offset_*.csv",
        "hpms_fs_transition_*.csv", "hpms_*_v11.csv", "hpms_xwalk_geo_v5.csv", "hpms_gain_check_2022_2024.csv",
        "hpms_aadt_default_flags.csv", "hpms_truck_*_probe.csv", "sat_collocated.csv.gz", "harmony_capabilities_*.json",
        "aqs_chatham_*_2008_2025.csv", "epa_*_2026.csv", "airnow_monthly_savannah.csv", "airnow_pull.csv",
        "airgeorgia_aqi_snapshot.csv", "gdot_aadt_*.csv", "gdot_corridors_long.csv", "report_aadt_extract.csv",
        "mpc_hits.csv", "tmas_ga_interstate.csv", "savannah_ksav_2008_2017.csv", "savannah_weather_paginated_2026.csv",
        "hh_*_v2.csv", r"sat_*\versions.csv"]
DIRS = ["airq", "ga511", "sat_tempo", "sat_tropomi", "met", "purpleair", "events"]
SKIP_IN_DIRS = re.compile(r"(?i)[\\/]raw[\\/]")

def env(name):
    v = os.environ.get(name)
    if v:
        return v
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            return winreg.QueryValueEx(k, name)[0]
    except Exception:
        return None

SECRET = [("hex32_key", re.compile(rb"(?<![0-9a-fA-F])[0-9a-f]{32}(?![0-9a-fA-F])")),
          ("uuid_key", re.compile(rb"[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}")),
          ("jwt", re.compile(rb"eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}")),
          ("key_assign", re.compile(rb"(?i)(api[_-]?key|token|password|passwd|secret)\s*[=:]\s*['\"][^'\"]{6,}"))]
for n in ("AQS_KEY", "AIRNOW_KEY", "GA511_KEY", "EARTHDATA_TOKEN", "PURPLEAIR_READ_KEY"):
    v = env(n)
    if v:
        SECRET.append((f"{n}_value", re.compile(re.escape(v.encode()))))
ALLOW = {b"5e6a977c2d7c4ec1bdc82e684d3384f2", b"c199f2799b724ffbacf4cafe3ee03e55"}  # public BTS item ids

def stage():
    os.makedirs(REPO, exist_ok=True)
    copied, skipped = 0, []
    for pat in DATA:
        for f in glob.glob(os.path.join(HOME, pat)):
            if os.path.getsize(f) / 2**20 > MAX_MB:
                skipped.append(f)
                continue
            dst = os.path.join(REPO, os.path.relpath(f, HOME))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(f, dst)
            copied += 1
    for d in DIRS:
        for r, _, fs in os.walk(os.path.join(HOME, d)):
            for f in fs:
                p = os.path.join(r, f)
                if SKIP_IN_DIRS.search(p):
                    continue
                if os.path.getsize(p) / 2**20 > MAX_MB:
                    skipped.append(p)
                    continue
                dst = os.path.join(REPO, os.path.relpath(p, HOME))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(p, dst)
                copied += 1
    return copied, skipped

def scan():
    hits, scanned = [], 0
    for r, ds, fs in os.walk(REPO):
        ds[:] = [d for d in ds if d != ".git"]
        for f in fs:
            p = os.path.join(r, f)
            if not p.endswith((".py", ".csv", ".json", ".md", ".txt", ".log", ".gitignore")):
                continue
            scanned += 1
            raw = open(p, "rb").read()
            for n, rx in SECRET:
                if next((m for m in rx.finditer(raw) if m.group(0) not in ALLOW), None):
                    hits.append((os.path.relpath(p, REPO), n))
    return hits, scanned

def mirror():
    """Mirror HOME working data and the repo working tree to E:. Never deletes (no /MIR, no /PURGE)."""
    import subprocess
    if not os.path.isdir(ARCHIVE):
        sys.exit(f"archive missing: {ARCHIVE}")
    free = shutil.disk_usage(ARCHIVE).free / 2**30
    need = sum(os.path.getsize(os.path.join(r, f)) for d in DIRS for r, _, fs in os.walk(os.path.join(HOME, d))
               for f in fs) / 2**30
    print(f"\nE: free {free:.2f} GB | active data {need:.2f} GB")
    if free < MIN_FREE_GB:
        sys.exit(f"E: free space {free:.2f} GB is below {MIN_FREE_GB} GB; clear space before mirroring")
    def robocopy(src, dst, exclude=()):
        cmd = ["robocopy", src, dst, "/E", "/COPY:DAT", "/DCOPY:DAT", "/Z", "/R:2", "/W:2", "/FFT"]
        if exclude:
            cmd += ["/XD", *exclude]
        rc = subprocess.run(cmd, text=True, capture_output=True).returncode
        print(f"  robocopy {os.path.basename(src):14s} -> {dst}  exit {rc} ({'ok' if rc < 8 else 'FAILED'})")
        if rc >= 8:
            sys.exit(f"robocopy failed ({rc}) for {src}")
    for d in DIRS:
        if os.path.isdir(os.path.join(HOME, d)):
            robocopy(os.path.join(HOME, d), os.path.join(ARCHIVE, "active", d))
    robocopy(REPO, os.path.join(ARCHIVE, "repo_working"), exclude=(".git", "__pycache__"))
    print(f"mirror complete | E: free now {shutil.disk_usage(ARCHIVE).free / 2**30:.2f} GB")

def main():
    copied, skipped = stage()
    dups = [f for f in EXPECT if os.path.exists(os.path.join(HOME, f))]
    missing = [f for f in EXPECT if not os.path.exists(os.path.join(REPO, f))]
    hits, scanned = scan()
    tot = sum(os.path.getsize(os.path.join(r, f)) for r, ds, fs in os.walk(REPO) if ".git" not in r for f in fs) / 2**20
    print(f"copied {copied} data files | working tree {tot:.1f} MB (excl .git) | scanned {scanned} text files")
    for s in skipped:
        print(f"  skipped (> {MAX_MB} MB):", s)
    if missing:
        print("  expected in cear_8903_repo but not found:", ", ".join(missing))
    if dups:
        print("  stale duplicates in C:\\Users\\TimothyLeung (NOT used; delete after checking the repo copy is current):")
        for f in dups:
            print(f"    {f}")
    if hits:
        print("\nSECRET-LIKE STRINGS FOUND - do NOT commit until fixed:")
        for h in sorted(set(hits)):
            print(f"  {h[0]}: {h[1]}")
        sys.exit(1)
    print("\nsecret scan clean.")
    if "--mirror" in sys.argv:
        mirror()
    print("Then:  git add .   git status   git commit -m \"<what changed>\"   git push")

if __name__ == "__main__":
    main()
