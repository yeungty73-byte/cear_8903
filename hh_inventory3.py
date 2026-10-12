"""hh_inventory3.py v0.1 -- 2026-10-11 CEAR v1.0.16
Read-only inventory of the three working roots so the connector side can see what exists and ask for files by path.
Nothing is moved or deleted. Walks every file (no project-prefix filter, unlike inventory.py), records relative path, root,
extension, size, modified time, sha1 (first 12 hex; files <= 200 MB), CSV header and line count, and exact-duplicate links
across roots. Writes inventory/inventory_3roots.csv (one row per file) and inventory/inventory_3roots_summary.csv (by root x
extension) inside the repo so both can be committed and read through the GitHub connector.
Usage: python hh_inventory3.py            (defaults below)
       python hh_inventory3.py "<root1>" "<root2>" "<root3>"
"""
import os, sys, hashlib, datetime as dt, pandas as pd
ROOTS = {
    "repo": r"C:\Users\TimothyLeung\cear_8903_repo",
    "dbx_cear": r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\cear_8903",
    "dbx_met": r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\Meteorological physics",
}
SKIPDIR = {".git", "__pycache__", ".ipynb_checkpoints", "node_modules"}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inventory")

def sha1(p, size, cap=200 * 2**20):
    if size > cap: return ""
    h = hashlib.sha1()
    try:
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
        return h.hexdigest()[:12]
    except OSError:
        return ""

def head(p, ext, size):
    if ext not in (".csv", ".txt", ".md", ".py", ".json", ".bib", ".tex"): return "", ""
    try:
        with open(p, "rb") as f: raw = f.read(2 * 2**20)
    except OSError:
        return "UNREADABLE", ""
    txt = raw.decode("utf-8", "ignore")
    first = txt.splitlines()[0][:200] if txt else ""
    n = txt.count("\n") if size <= 2 * 2**20 else ">2MB"
    return first, n

def main(roots):
    rows = []
    for tag, root in roots.items():
        if not os.path.isdir(root):
            print(f"MISSING root {tag}: {root}"); continue
        for r, ds, fs in os.walk(root):
            ds[:] = [d for d in ds if d not in SKIPDIR]
            for f in fs:
                p = os.path.join(r, f)
                try: st = os.stat(p)
                except OSError: continue
                ext = ".csv.gz" if f.lower().endswith(".csv.gz") else os.path.splitext(f)[1].lower()
                h, n = head(p, ext, st.st_size)
                rows.append({"root": tag, "relpath": os.path.relpath(p, root), "ext": ext, "mb": round(st.st_size / 2**20, 3),
                             "modified": dt.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M"),
                             "sha1": sha1(p, st.st_size), "header": h, "lines": n})
    F = pd.DataFrame(rows)
    K = F[F.sha1 != ""].assign(key=lambda d: d.root + ":" + d.relpath)
    first = K.groupby("sha1").key.first()
    F["dup_of"] = F.sha1.map(first).where(F.sha1 != "", "")
    F.loc[F.dup_of == F.root + ":" + F.relpath, "dup_of"] = ""
    os.makedirs(OUT, exist_ok=True)
    F.sort_values(["root", "relpath"]).to_csv(os.path.join(OUT, "inventory_3roots.csv"), index=False)
    S = F.groupby(["root", "ext"]).agg(files=("relpath", "size"), mb=("mb", "sum")).reset_index().sort_values(["root", "mb"], ascending=[True, False])
    S.to_csv(os.path.join(OUT, "inventory_3roots_summary.csv"), index=False)
    pd.set_option("display.width", 200)
    print(F.groupby("root").agg(files=("relpath", "size"), gb=("mb", lambda s: round(s.sum() / 1024, 2))).to_string())
    print(S.head(40).to_string(index=False))
    print(f"exact duplicates across/within roots: {int((F.dup_of != '').sum())}")
    print(f"wrote {OUT}\\inventory_3roots.csv ({len(F)} rows) and inventory_3roots_summary.csv")

if __name__ == "__main__":
    a = sys.argv[1:4]
    main(dict(zip(["repo", "dbx_cear", "dbx_met"], a)) if len(a) == 3 else ROOTS)
