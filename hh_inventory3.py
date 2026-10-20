r"""hh_inventory3.py v0.2.3 (five roots: + E:\ais_tmp, E:\cear_8903; SKIPDIR + OCW and the two code dumps) -- v0.2.2 -- 2026-10-13 CEAR v1.0.20 (v0.2.2: UTF-8 stdout; v0.2.1: conflict markers removed, dbx_cear = COMP\data science\research\CS8903_CEAR, Drakewell locator; v0.2 -- 2026-10-12 CEAR v1.0.19, supersedes v0.1 of v1.0.16)
Read-only inventory of the three working roots. Nothing is moved or deleted.
Changes from v0.1:
  * dbx_cear root corrected: the Drakewell daily layer, the decompressed Storm Events details files and the other
    >50 MB CSVs live under ...\Dropbox\Tim L's audio-textbooks!\science\8903\CEAR (v0.1 pointed at ...\COMP\...\cear_8903,
    which did not exist, so the 2026-10-12 inventory carried only repo + dbx_met).
  * JSON / JSON.GZ / JSONL profiled: top-level type, record count, first 12 keys, byte size, UTF-8 ok. Written to
    inventory/json_profile_v1.csv so the connector side knows the shape of every crawl file before asking for one.
  * CSV / CSV.GZ above 25 MB (connector cannot carry them) profiled by streaming: exact row count, header, first and last
    value of the first column that parses as a date, and the station/site id columns if present. Written to
    inventory/bigcsv_profile_v1.csv.  `attachable` = mb <= 25 in the main inventory.
  * sha1 cap raised to 1 GB so the 50 MB+ files get a duplicate link.
Usage: python hh_inventory3.py                      (defaults below)
       python hh_inventory3.py "<repo>" "<dbx_cear>" "<dbx_met>"
"""
import os, sys, gzip, json, hashlib, datetime as dt, io, re
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
import pandas as pd
ROOTS = {
    "repo":     r"C:\Users\TimothyLeung\cear_8903_repo",
    "dbx_cear": r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR",
    "dbx_met":  r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\Meteorological physics",
    "ais_tmp":  r"E:\ais_tmp",
    "e_cear":   r"E:\cear_8903",
}
SKIPDIR = {".git", "__pycache__", ".ipynb_checkpoints", "node_modules", "OpenCourseWare_MIT", "OpenShiftProject-main", "sensorreadingwebbackend-main", "sensorreadingwebfrontend-main"}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inventory")
BIG_MB = 25.0
PROBE = [r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\science\8903\CEAR",
         r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR"]
DRAKE_RE = re.compile(r"^0000\d{8}-")
TEXT_EXT = (".csv", ".txt", ".md", ".py", ".json", ".jsonl", ".bib", ".tex", ".bat")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}")

def ext_of(f):
    fl = f.lower()
    for e in (".csv.gz", ".json.gz", ".jsonl.gz", ".txt.gz"):
        if fl.endswith(e): return e
    return os.path.splitext(fl)[1]

def opener(p, ext):
    return gzip.open(p, "rb") if ext.endswith(".gz") else open(p, "rb")

def sha1(p, size, cap=1024 * 2**20):
    if size > cap: return ""
    h = hashlib.sha1()
    try:
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
        return h.hexdigest()[:12]
    except OSError:
        return ""

def head(p, ext, size):
    base = ext.replace(".gz", "")
    if base not in TEXT_EXT: return "", ""
    try:
        with opener(p, ext) as f: raw = f.read(2 * 2**20)
    except OSError:
        return "UNREADABLE", ""
    txt = raw.decode("utf-8", "ignore")
    first = txt.splitlines()[0][:200] if txt else ""
    n = txt.count("\n") if size <= 2 * 2**20 and not ext.endswith(".gz") else ">2MB"
    return first, n

def profile_json(p, ext, tag, rel):
    row = {"root": tag, "relpath": rel, "ext": ext, "mb": round(os.path.getsize(p) / 2**20, 3)}
    try:
        with opener(p, ext) as f: raw = f.read()
        txt = raw.decode("utf-8")
        row["utf8_ok"] = True
    except UnicodeDecodeError:
        row.update(utf8_ok=False, top="undecodable"); return row
    except OSError:
        row.update(utf8_ok=False, top="unreadable"); return row
    if ext.startswith(".jsonl"):
        lines = [l for l in txt.splitlines() if l.strip()]
        row.update(top="jsonl", n_records=len(lines))
        try:
            o = json.loads(lines[0]) if lines else {}
            row["keys"] = ";".join(list(o)[:12]) if isinstance(o, dict) else type(o).__name__
        except json.JSONDecodeError:
            row["keys"] = "line0 not json"
        return row
    try:
        o = json.loads(txt)
    except json.JSONDecodeError as e:
        row.update(top="invalid json", keys=str(e)[:80]); return row
    if isinstance(o, dict):
        row.update(top="dict", n_records=len(o), keys=";".join(list(o)[:12]))
        for k in ("features", "data", "results", "items", "Data", "records"):
            if k in o and isinstance(o[k], list):
                row["n_records"] = len(o[k]); row["list_key"] = k
                if o[k] and isinstance(o[k][0], dict): row["item_keys"] = ";".join(list(o[k][0])[:12])
                break
    elif isinstance(o, list):
        row.update(top="list", n_records=len(o))
        if o and isinstance(o[0], dict): row["item_keys"] = ";".join(list(o[0])[:12])
    else:
        row.update(top=type(o).__name__)
    return row

def profile_bigcsv(p, ext, tag, rel):
    row = {"root": tag, "relpath": rel, "ext": ext, "mb": round(os.path.getsize(p) / 2**20, 1)}
    n = 0; first = None; last = None; hdr = []
    try:
        with opener(p, ext) as fb:
            f = io.TextIOWrapper(fb, encoding="utf-8", errors="ignore", newline="")
            hdr_line = f.readline().rstrip("\r\n")
            hdr = [h.strip('"') for h in hdr_line.split(",")]
            for line in f:
                if not line.strip(): continue
                n += 1
                if first is None: first = line
                last = line
    except OSError:
        row["note"] = "unreadable"; return row
    row.update(rows=n, n_cols=len(hdr), header=";".join(hdr[:20])[:300])
    def cells(l): return [c.strip('"') for c in l.rstrip("\r\n").split(",")] if l else []
    c0, c1 = cells(first), cells(last)
    for i, h in enumerate(hdr):
        if i < len(c0) and DATE_RE.match(c0[i] or ""):
            row.update(date_col=h, date_first=c0[i][:19], date_last=(c1[i][:19] if i < len(c1) else ""))
            break
    for i, h in enumerate(hdr):
        if h.lower() in ("site", "site_id", "station", "station_id", "sensor_index", "county_code", "state_code", "episode_id"):
            row["id_col"] = h; row["id_first"] = c0[i] if i < len(c0) else ""; break
    return row

def main(roots):
    rows, jrows, brows = [], [], []
    for tag, root in roots.items():
        if not os.path.isdir(root):
            print(f"MISSING root {tag}: {root}"); continue
        for r, ds, fs in os.walk(root):
            ds[:] = [d for d in ds if d not in SKIPDIR]
            for f in fs:
                p = os.path.join(r, f)
                try: st = os.stat(p)
                except OSError: continue
                ext = ext_of(f); rel = os.path.relpath(p, root); mb = st.st_size / 2**20
                h, n = head(p, ext, st.st_size)
                rows.append({"root": tag, "relpath": rel, "ext": ext, "mb": round(mb, 3),
                             "modified": dt.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M"),
                             "sha1": sha1(p, st.st_size), "header": h, "lines": n, "attachable": mb <= BIG_MB})
                if ext in (".json", ".json.gz", ".jsonl", ".jsonl.gz") and mb <= 400:
                    jrows.append(profile_json(p, ext, tag, rel))
                if ext in (".csv", ".csv.gz") and mb > BIG_MB:
                    print(f"  streaming {tag}:{rel} ({mb:.0f} MB)"); brows.append(profile_bigcsv(p, ext, tag, rel))
    F = pd.DataFrame(rows)
    K = F[F.sha1 != ""].assign(key=lambda d: d.root + ":" + d.relpath)
    first = K.groupby("sha1").key.first()
    F["dup_of"] = F.sha1.map(first).where(F.sha1 != "", "")
    F.loc[F.dup_of == F.root + ":" + F.relpath, "dup_of"] = ""
    os.makedirs(OUT, exist_ok=True)
    F.sort_values(["root", "relpath"]).to_csv(os.path.join(OUT, "inventory_3roots.csv"), index=False)
    S = F.groupby(["root", "ext"]).agg(files=("relpath", "size"), mb=("mb", "sum")).reset_index().sort_values(["root", "mb"], ascending=[True, False])
    S.to_csv(os.path.join(OUT, "inventory_3roots_summary.csv"), index=False)
    J = pd.DataFrame(jrows); B = pd.DataFrame(brows)
    J.to_csv(os.path.join(OUT, "json_profile_v1.csv"), index=False)
    B.to_csv(os.path.join(OUT, "bigcsv_profile_v1.csv"), index=False)
    pd.set_option("display.width", 220); pd.set_option("display.max_colwidth", 60)
    print(F.groupby("root").agg(files=("relpath", "size"), gb=("mb", lambda s: round(s.sum() / 1024, 2)),
                                not_attachable=("attachable", lambda s: int((~s).sum()))).to_string())
    print(S.head(40).to_string(index=False))
    if len(J): print("\nJSON files:", len(J)); print(J[[c for c in ("root","relpath","mb","top","n_records","keys","item_keys") if c in J]].to_string(index=False))
    if len(B): print("\nCSV above 25 MB:", len(B)); print(B[[c for c in ("root","relpath","mb","rows","date_col","date_first","date_last","id_col") if c in B]].to_string(index=False))
    print(f"exact duplicates across/within roots: {int((F.dup_of != '').sum())}")
    for q in PROBE: print(("exists  " if os.path.isdir(q) else "absent  ") + q)
    D = F[F.relpath.map(lambda r: bool(DRAKE_RE.match(os.path.basename(r))))]
    D.to_csv(os.path.join(OUT, "drakewell_locator_v1.csv"), index=False)
    print(f"Drakewell daily files found: {len(D)}"); print(D[["root", "relpath", "mb", "modified"]].to_string(index=False) if len(D) else "  none under the three roots -- run: dir /s /b \"%USERPROFILE%\\Dropbox\\000000510649*.csv\"")
    print(f"wrote {OUT}\\inventory_3roots.csv ({len(F)} rows), inventory_3roots_summary.csv, json_profile_v1.csv ({len(J)}), bigcsv_profile_v1.csv ({len(B)})")

if __name__ == "__main__":
    a = sys.argv[1:6]
    main(dict(zip(["repo", "dbx_cear", "dbx_met", "ais_tmp", "e_cear"], a)) if len(a) >= 3 else ROOTS)
