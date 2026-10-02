import os, re, time, hashlib, datetime as dt
import pandas as pd

# READ-ONLY inventory of C:\Users\TimothyLeung for the migrate/purge decision. Nothing is moved or deleted.
HOME = r"C:\Users\TimothyLeung"
OUT = os.path.join(HOME, "inventory")
os.makedirs(OUT, exist_ok=True)
PROJECT_DIR = re.compile(r"^(airq|ga511|sat_|hpms|cear|gdot|aqs|tempo|tropomi|purple|ksav|met|mpc|cs8903|cs6999|greenbench|crocs)",
                         re.I)
SKIP = {"AppData", "anaconda3", "miniconda3", ".conda", ".cache", ".vscode", ".ipython", ".matplotlib", "inventory"}
# Windows profile/system files: locked by the OS, never project data
SYSFILE = re.compile(r"(?i)^(ntuser\.|usrclass\.|desktop\.ini$|thumbs\.db$|.*\.(blf|regtrans-ms)$)")
TEXT_EXT = {".py", ".txt", ".md", ".json", ".bat", ".r", ".rmd", ".ipynb", ".log", ".html", ".csv"}
PROJ_EXT = TEXT_EXT | {".gz", ".gpkg", ".nc", ".nc4", ".zip", ".parquet", ".shp", ".dbf", ".shx", ".prj", ".cpg",
                       ".xlsx", ".pdf"}
SECRET = [("hex32_key", re.compile(rb"(?<![0-9a-fA-F])[0-9a-f]{32}(?![0-9a-fA-F])")),
          ("uuid_key", re.compile(rb"[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}")),
          ("jwt", re.compile(rb"eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}")),
          ("key_assign", re.compile(rb"(?i)(api_?key|token|password|passwd|secret)\s*[=:]\s*['\"][^'\"\s]{6,}")),
          ("aqs_key_value", re.compile(re.escape(os.environ.get("AQS_KEY", "__unset__").encode())))]
FNAME = re.compile(r"[\w\-./\\]+\.(?:csv(?:\.gz)?|gpkg|nc4?|json|zip|gdb|py|xlsx|parquet|txt|shp)", re.I)


def folder_size(p, budget=60):
    t0, tot, n = time.time(), 0, 0
    for r, ds, fs in os.walk(p):
        for f in fs:
            try:
                tot += os.path.getsize(os.path.join(r, f))
                n += 1
            except OSError:
                pass
        if time.time() - t0 > budget:
            return tot, n, True
    return tot, n, False


def sha1(p, size, cap=200 * 2**20):
    if size > cap:
        return ""
    try:
        h = hashlib.sha1()
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                h.update(b)
        return h.hexdigest()[:12]
    except OSError:
        return ""


def describe(p, ext, size):
    info = {"columns": "", "refs": "", "secrets": "", "lines": ""}
    if ext not in TEXT_EXT:
        return info
    try:
        with open(p, "rb") as f:
            raw = f.read(4 * 2**20)
    except OSError as e:
        info["refs"] = f"UNREADABLE {e.__class__.__name__}"
        return info
    info["secrets"] = ";".join(n for n, rx in SECRET if rx.search(raw))
    txt = raw.decode("utf-8", "ignore")
    if ext == ".csv":
        info["columns"] = txt.splitlines()[0][:300] if txt else ""
        info["lines"] = txt.count("\n") if size < 4 * 2**20 else ">4MB"
    elif ext in (".py", ".r", ".rmd", ".ipynb", ".bat"):
        info["refs"] = ";".join(sorted({os.path.basename(m.replace("\\", "/")) for m in FNAME.findall(txt)}))[:600]
        info["lines"] = txt.count("\n")
    return info


rows, tops, skipped = [], [], []
with os.scandir(HOME) as it:
    entries = list(it)
for e in entries:
    try:
        if e.is_dir(follow_symlinks=False):
            size, n, cut = folder_size(e.path)
            tops.append({"folder": e.name, "gb": round(size / 2**30, 3), "files": n, "truncated": cut,
                         "walk_files": bool(PROJECT_DIR.match(e.name)) and e.name not in SKIP})
    except OSError:
        skipped.append(e.name)

for e in entries:
    paths = []
    try:
        if e.is_file(follow_symlinks=False):
            paths = [e.path]
        elif e.is_dir(follow_symlinks=False) and PROJECT_DIR.match(e.name) and e.name not in SKIP:
            for r, ds, fs in os.walk(e.path):
                for g in [d for d in ds if d.lower().endswith(".gdb")]:
                    s, n, _ = folder_size(os.path.join(r, g))
                    rows.append({"path": os.path.relpath(os.path.join(r, g), HOME), "ext": ".gdb",
                                 "mb": round(s / 2**20, 2), "modified": "", "sha1": "",
                                 "columns": f"{n} internal files", "refs": "", "secrets": "", "lines": ""})
                ds[:] = [d for d in ds if not d.lower().endswith(".gdb")]
                paths += [os.path.join(r, f) for f in fs]
    except OSError:
        skipped.append(e.name)
        continue
    for p in paths:
        b = os.path.basename(p)
        if SYSFILE.match(b):
            skipped.append(b)
            continue
        try:
            st = os.stat(p)
        except OSError:
            skipped.append(b)
            continue
        ext = ".csv.gz" if p.lower().endswith(".csv.gz") else os.path.splitext(p)[1].lower()
        d = describe(p, ".csv" if ext == ".csv" else ext, st.st_size)
        rows.append({"path": os.path.relpath(p, HOME), "ext": ext, "mb": round(st.st_size / 2**20, 3),
                     "modified": dt.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M"),
                     "sha1": sha1(p, st.st_size), **d})

print(f"skipped {len(skipped)} Windows system / locked items (e.g. {', '.join(skipped[:4])})")
F = pd.DataFrame(rows)
T = pd.DataFrame(tops).sort_values("gb", ascending=False)
F["folder"] = F.path.str.split(r"[\\/]").str[0].where(F.path.str.contains(r"[\\/]"), "(home)")
first = F[F.sha1 != ""].groupby("sha1").path.transform("first")
F["dup_of"] = ""
F.loc[first.index, "dup_of"] = first.where(first != F.loc[first.index, "path"], "")
F.to_csv(os.path.join(OUT, "inventory_files.csv"), index=False)
T.to_csv(os.path.join(OUT, "inventory_folders.csv"), index=False)

print(f"\ntop-level folders by size (GB):\n{T.head(25).to_string(index=False)}")
print(f"\nwalked files: {len(F)} | total {F.mb.sum() / 1024:.2f} GB")
print(F.groupby("folder").agg(files=("path", "size"), gb=("mb", lambda s: round(s.sum() / 1024, 3)))
      .sort_values("gb", ascending=False).to_string())
print("\nby extension:\n", F.groupby("ext").agg(files=("path", "size"), gb=("mb", lambda s: round(s.sum() / 1024, 3)))
      .sort_values("gb", ascending=False).head(20).to_string())
print(f"\nexact duplicates: {int((F.dup_of != '').sum())} files")
s = F[F.secrets.fillna("") != ""]
print(f"\nfiles with secret-like strings (values NOT printed): {len(s)}")
print(s[["path", "secrets"]].to_string(index=False) if len(s) else " none")
print(f"\nwrote {OUT}\\inventory_files.csv and inventory_folders.csv - attach both")
