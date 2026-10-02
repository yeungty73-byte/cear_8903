import os, re, shutil, glob, sys

# Builds a clean git staging folder from the ACTIVE working set and refuses to finish if anything looks like a secret.
HOME = r"C:\Users\TimothyLeung"
REPO = os.path.join(HOME, "cear_8903_repo")
MAX_MB = 50  # GitHub warns at 50 MiB and blocks at 100 MiB per file
CODE = ["hpms_panel_v11.py", "hpms_xwalk_geo.py", "hpms_fetch_bts.py", "sat_batch.py", "airq_pull.py", "aqs_clean.py",
        "ga511_poll.py", "inventory.py", "migrate.py", "repo_prep.py"]
DATA = ["hpms_chatham_201[1-5]_zip.csv", "hpms_chatham_2017_zip.csv", "hpms_chatham_2016_v[34].csv",
        "hpms_chatham_20[12][0-9].csv", "hpms_chatham_20??.gpkg", "hpms_geo_*.gpkg", "hpms_offset_*.csv",
        "hpms_fs_transition_*.csv", "hpms_*_v11.csv", "hpms_xwalk_geo_v5.csv", "hpms_gain_check_2022_2024.csv",
        "hpms_aadt_default_flags.csv", "sat_collocated.csv.gz", "harmony_capabilities_*.json",
        "aqs_chatham_*_2008_2025.csv", "epa_*_2026.csv", "airnow_monthly_savannah.csv", "airnow_pull.csv",
        "airgeorgia_aqi_snapshot.csv", "gdot_aadt_*.csv", "gdot_corridors_long.csv", "report_aadt_extract.csv",
        "mpc_hits.csv", "tmas_ga_interstate.csv", "savannah_ksav_2008_2017.csv", "savannah_weather_paginated_2026.csv"]
DIRS = ["airq", "ga511", "sat_tempo", "sat_tropomi"]
SKIP_IN_DIRS = re.compile(r"(?i)[\\/]raw[\\/]")
SECRET = [("hex32_key", re.compile(rb"(?<![0-9a-fA-F])[0-9a-f]{32}(?![0-9a-fA-F])")),
          ("uuid_key", re.compile(rb"[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}")),
          ("jwt", re.compile(rb"eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}")),
          ("key_assign", re.compile(rb"(?i)(api_?key|token|password|passwd|secret)\s*[=:]\s*['\"][^'\"\s]{6,}"))]
for n in ("AQS_KEY", "AIRNOW_KEY", "GA511_KEY", "EARTHDATA_TOKEN"):  # the actual key values, if set, by exact match
    v = os.environ.get(n)
    if v:
        SECRET.append((f"{n}_value", re.compile(re.escape(v.encode()))))
# public identifiers that look like keys (BTS dataset item ids, Harmony/CMR ids) - allowed
ALLOW = {b"5e6a977c2d7c4ec1bdc82e684d3384f2", b"c199f2799b724ffbacf4cafe3ee03e55"}

if os.path.exists(REPO) and "--fresh" in sys.argv:
    shutil.rmtree(REPO)
os.makedirs(REPO, exist_ok=True)
staged, skipped = [], []
for pat in CODE + DATA:
    for f in glob.glob(os.path.join(HOME, pat)):
        staged.append((f, os.path.join(REPO, os.path.basename(f))))
for d in DIRS:
    for r, _, fs in os.walk(os.path.join(HOME, d)):
        for f in fs:
            p = os.path.join(r, f)
            if SKIP_IN_DIRS.search(p):
                continue
            staged.append((p, os.path.join(REPO, os.path.relpath(p, HOME))))
for name in ("README.md", ".gitignore"):
    src = os.path.join(HOME, name)
    if os.path.exists(src):
        staged.append((src, os.path.join(REPO, name)))

hits = []
for src, dst in staged:
    mb = os.path.getsize(src) / 2**20
    if mb > MAX_MB:
        skipped.append((src, f"{mb:.1f} MB > {MAX_MB} MB"))
        continue
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    if dst.endswith("inventory.py"):  # its secret-pattern list contained a literal key fragment; make it generic
        t = open(dst, encoding="utf-8").read()
        t = re.sub(r'\(\"aqs_key_literal\", re\.compile\(rb\"[^\"]*\"\)\)',
                   '("aqs_key_value", re.compile(re.escape(os.environ.get("AQS_KEY", "__unset__").encode())))', t)
        open(dst, "w", encoding="utf-8").write(t)
    if dst.endswith((".py", ".csv", ".json", ".md", ".txt", ".log", ".gitignore")):
        raw = open(dst, "rb").read()
        for n, rx in SECRET:
            for m in rx.finditer(raw):
                if m.group(0) not in ALLOW:
                    hits.append((os.path.relpath(dst, REPO), n))
                    break

tot = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(REPO) for f in fs) / 2**20
print(f"staged {len(staged) - len(skipped)} files into {REPO} ({tot:.1f} MB)")
for s in skipped:
    print(" skipped:", *s)
if hits:
    print("\nSECRET-LIKE STRINGS FOUND - do NOT push until fixed:")
    for h in sorted(set(hits)):
        print(f"  {h[0]}: {h[1]}")
    sys.exit(1)
print("\nsecret scan clean. Next:\n"
      f"  cd {REPO}\n  git init -b main\n  git add .\n  git commit -m \"Initial import: HPMS panel v11, AQS, satellite, 511GA\"\n"
      "  git remote add origin https://github.com/yeungty73-byte/cear_8903.git\n  git push -u origin main")
