# patch_inventory3_v03.py -- 2026-10-22 CEAR v1.0.33 (turn 27). hh_inventory3 v0.2.3 -> v0.3, incremental. Every run so far re-hashed every byte under
# five roots (tens of GB) and re-profiled every JSON; the turn-around was the inventory, not the analysis. v0.3 memoises on the file's own change signal:
#   I1  a cache inventory\inventory_cache_v1.csv.gz keyed (root, relpath) holds size, mtime_ns, sha1, header, lines, the JSON profile and the big-CSV
#       profile of the last run; a file whose (size, mtime_ns) match the cache is not reopened -- its cached values are reused (the dynamic-programming step:
#       state = last inventory, transition = the stat() of each file);
#   I2  a file whose signal changed, or which is new, is hashed and profiled as before; a cached file no longer on disk is dropped;
#   I3  --full ignores the cache (the old behaviour); --roots=a,b restricts the walk to the named roots (E: roots are skipped when the drive is not
#       mounted, as before); the duplicate map and the summaries are recomputed from the full table every run (cheap, O(n));
#   I4  stdout opens with one line of accounting: files seen, reused, rehashed, dropped, seconds, so the saving is witnessed.
# Nothing is moved or deleted (unchanged). The main() of v0.2.3 is replaced from 'def main(roots):' to the __main__ guard. Refuses a second run.
import sys
p = "hh_inventory3.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "inventory_cache_v1" in s: raise SystemExit("already at v0.3; nothing to do")
i = s.find("def main(roots):"); j = s.find('if __name__ == "__main__":')
if i < 0 or j < 0 or j < i: raise SystemExit("anchors not found")
new_main = r'''CACHE = os.path.join(OUT, "inventory_cache_v1.csv.gz")
def load_cache():
    if not os.path.exists(CACHE): return {}
    try:
        C = pd.read_csv(CACHE, dtype=str, keep_default_na=False)
    except Exception as e:
        print(f"cache unreadable ({e}); full run"); return {}
    return {(r.root, r.relpath): r._asdict() for r in C.itertuples(index=False)}
def main(roots, full=False):
    import time; t0 = time.time(); cache = {} if full else load_cache(); seen = set()
    rows, jrows, brows, crows = [], [], [], []; n_reuse = n_new = 0
    for tag, root in roots.items():
        if not os.path.isdir(root):
            print(f"MISSING root {tag}: {root}"); continue
        for r, ds, fs in os.walk(root):
            ds[:] = [d for d in ds if d not in SKIPDIR]
            for f in fs:
                p = os.path.join(r, f)
                try: st = os.stat(p)
                except OSError: continue
                ext = ext_of(f); rel = os.path.relpath(p, root); mb = st.st_size / 2**20; key = (tag, rel); seen.add(key)
                c = cache.get(key); sig_same = c is not None and c.get("size") == str(st.st_size) and c.get("mtime_ns") == str(st.st_mtime_ns)
                if sig_same:
                    n_reuse += 1; h, n, sh = c["header"], c["lines"], c["sha1"]
                    jp = json.loads(c["json_profile"]) if c.get("json_profile") else None
                    bp = json.loads(c["bigcsv_profile"]) if c.get("bigcsv_profile") else None
                else:
                    n_new += 1; h, n = head(p, ext, st.st_size); sh = sha1(p, st.st_size); jp = bp = None
                    if ext in (".json", ".json.gz", ".jsonl", ".jsonl.gz") and mb <= 400: jp = profile_json(p, ext, tag, rel)
                    if ext in (".csv", ".csv.gz") and mb > BIG_MB: print(f"  streaming {tag}:{rel} ({mb:.0f} MB)"); bp = profile_bigcsv(p, ext, tag, rel)
                rows.append({"root": tag, "relpath": rel, "ext": ext, "mb": round(mb, 3), "modified": dt.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M"),
                             "sha1": sh, "header": h, "lines": n, "attachable": mb <= BIG_MB})
                if jp: jrows.append(jp)
                if bp: brows.append(bp)
                crows.append({"root": tag, "relpath": rel, "size": str(st.st_size), "mtime_ns": str(st.st_mtime_ns), "sha1": sh, "header": h, "lines": str(n),
                              "json_profile": json.dumps(jp, default=str) if jp else "", "bigcsv_profile": json.dumps(bp, default=str) if bp else ""})
    n_drop = len([k for k in cache if k not in seen])
    print(f"inventory v0.3: {len(rows)} files seen, {n_reuse} reused from cache, {n_new} hashed/profiled, {n_drop} dropped, {time.time() - t0:.1f} s")
    F = pd.DataFrame(rows)
    K = F[F.sha1 != ""].assign(key=lambda d: d.root + ":" + d.relpath)
    first = K.groupby("sha1").key.first()
    F["dup_of"] = F.sha1.map(first).where(F.sha1 != "", "")
    F.loc[F.dup_of == F.root + ":" + F.relpath, "dup_of"] = ""
    os.makedirs(OUT, exist_ok=True)
    pd.DataFrame(crows).to_csv(CACHE, index=False, compression="gzip")
    F.sort_values(["root", "relpath"]).to_csv(os.path.join(OUT, "inventory_3roots.csv"), index=False)
    S = F.groupby(["root", "ext"]).agg(files=("relpath", "size"), mb=("mb", "sum")).reset_index().sort_values(["root", "mb"], ascending=[True, False])
    S.to_csv(os.path.join(OUT, "inventory_3roots_summary.csv"), index=False)
    J = pd.DataFrame(jrows); B = pd.DataFrame(brows)
    J.to_csv(os.path.join(OUT, "json_profile_v1.csv"), index=False); B.to_csv(os.path.join(OUT, "bigcsv_profile_v1.csv"), index=False)
    print(F.groupby("root").agg(files=("relpath", "size"), gb=("mb", lambda s: round(s.sum() / 1024, 2)), not_attachable=("attachable", lambda s: int((~s).sum()))).to_string())
    print(f"exact duplicates across/within roots: {int((F.dup_of != '').sum())}")
    for q in PROBE: print(("exists  " if os.path.isdir(q) else "absent  ") + q)
    D = F[F.relpath.map(lambda r: bool(DRAKE_RE.match(os.path.basename(r))))]
    D.to_csv(os.path.join(OUT, "drakewell_locator_v1.csv"), index=False)
    print(f"wrote {OUT}\\inventory_3roots.csv ({len(F)} rows), inventory_3roots_summary.csv, json_profile_v1.csv ({len(J)}), bigcsv_profile_v1.csv ({len(B)}), cache {os.path.basename(CACHE)} ({len(crows)})")

'''
new_guard = r'''if __name__ == "__main__":
    full = "--full" in sys.argv; args = [x for x in sys.argv[1:] if not x.startswith("--")]
    only = next((x.split("=", 1)[1].split(",") for x in sys.argv[1:] if x.startswith("--roots=")), None)
    roots = dict(zip(["repo", "dbx_cear", "dbx_met", "ais_tmp", "e_cear"], args)) if len(args) >= 3 else ROOTS
    if only: roots = {k: v for k, v in roots.items() if k in only}
    main(roots, full)
'''
s = s[:i] + new_main + new_guard
s = s.replace("hh_inventory3.py v0.2.3 (", "hh_inventory3.py v0.3 (incremental: cache on size+mtime_ns, --full, --roots=) -- v0.2.3 (", 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_inventory3 v0.3 (incremental)")
