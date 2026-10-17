#!/usr/bin/env python
r'''patch_dropbox_v03.py -- hh_dropbox v0.2 -> v0.3 (2026-10-17, CEAR v1.0.28): index before mirroring; credentials as labelled.
Faults:
 (1) creds(): TL's dropbox_creds.txt holds six labelled lines (App key / value / App secret / value / access token / value), and
     Notepad may save it as dropbox_creds.txt.txt; v0.1 wanted three bare lines and one exact file -> 'missing'.
     v0.3 accepts bare or labelled lines ('App key', 'App secret', 'access token', 'refresh token', with or without ':'),
     finds dropbox_creds.txt.txt and says so, and treats a value starting 'sl.' as a short-lived access token.
 (2) mirror-local walked all of a 3 TB Dropbox and opened files, which makes the desktop client download online-only files
     ('Python is downloading from Dropbox'). v0.3 adds, in this order:
       index ROOT [--out dbx_index]   metadata only (scandir; no file opened, nothing downloaded): path, size, mtime, extension,
                                       online_only flag (Windows RECALL_ON_DATA_ACCESS, RECALL_ON_OPEN, OFFLINE attributes);
                                       writes dbx_index/_full_v1.tsv.gz (local) and dbx_index/by_folder_v1.csv, by_ext_v1.csv
       plan [--max-mb 60] [--pattern REGEX] [--local-only]   text-bearing files under the cap in folders matching the project
                                       pattern -> dbx_index/plan_v1.tsv; prints count, MB and the online-only count
                                       (= downloads a hydrating mirror would cause)
       mirror-plan ROOT [--hydrate]    mirrors only the plan; online-only files held back unless --hydrate
     and mirror-local now skips online-only files unless --hydrate.
Idempotent; anchors must occur exactly once.'''
P = "hh_dropbox.py"
OLD = '''def creds():
    if not os.path.exists(CRED): sys.exit(f"{CRED} missing: put App key, App secret (and later the refresh token) on three lines")
    L = [l.strip() for l in open(CRED, encoding="utf-8").read().splitlines() if l.strip()]
    if len(L) < 2: sys.exit(f"{CRED}: need at least App key and App secret")
    return L[0], L[1], (L[2] if len(L) > 2 else "")'''
NEW = r'''LABEL = re.compile(r"^\s*(app\s*key|app\s*secret|(?:generated\s+)?access\s*token|refresh\s*token)\s*:?\s*(.*)$", re.I)
def creds():
    fp = CRED if os.path.exists(CRED) else (CRED + ".txt" if os.path.exists(CRED + ".txt") else None)
    if fp is None: sys.exit(f"{CRED} missing in {os.getcwd()}: App key, App secret, token (bare or labelled lines)")
    if fp != CRED: print(f"note: using {fp} (Notepad added .txt); rename it to {CRED}")
    vals, want = {}, None
    for l in open(fp, encoding="utf-8-sig").read().splitlines():
        l = l.strip()
        if not l: continue
        m = LABEL.match(l)
        if m:
            key = m.group(1).lower().replace(" ", ""); key = "token" if "token" in key else key
            if m.group(2).strip(): vals[key] = m.group(2).strip(); want = None
            else: want = key
        elif want: vals[want] = l; want = None
        else:
            for k in ("appkey", "appsecret", "token"):
                if k not in vals: vals[k] = l; break
    if "appkey" not in vals or "appsecret" not in vals: sys.exit(f"{fp}: App key and App secret not found")
    return vals["appkey"], vals["appsecret"], vals.get("token", "")'''
FUNCS = r'''
ONLINE_BITS = 0x400000 | 0x40000 | 0x1000
def _online(st): return bool(getattr(st, "st_file_attributes", 0) & ONLINE_BITS)
def index_local(root, out="dbx_index"):
    import gzip, collections
    os.makedirs(out, exist_ok=True); fz = gzip.open(os.path.join(out, "_full_v1.tsv.gz"), "wt", encoding="utf-8"); fz.write("rel\tsize\tmtime\text\tonline\n")
    byf, bye, n, stack = collections.defaultdict(lambda: [0, 0, 0, 0, 0]), collections.defaultdict(lambda: [0, 0, 0]), 0, [root]
    while stack:
        d = stack.pop()
        try: it = list(os.scandir(d))
        except OSError: continue
        for e in it:
            if e.is_dir(follow_symlinks=False):
                if e.name not in SKIP_DIRS: stack.append(e.path)
                continue
            try: st = e.stat(follow_symlinks=False)
            except OSError: continue
            rel = os.path.relpath(e.path, root).replace("\\", "/"); ext = os.path.splitext(e.name)[1].lower(); on = _online(st)
            fz.write(f"{rel}\t{st.st_size}\t{int(st.st_mtime)}\t{ext}\t{int(on)}\n"); n += 1
            parts = rel.split("/"); k = "/".join(parts[:min(3, len(parts) - 1)]) or "."
            b = byf[k]; mir = ext in MIRROR_EXT and st.st_size <= 60 * 2 ** 20
            b[0] += 1; b[1] += st.st_size; b[2] += on; b[3] += mir; b[4] += st.st_size if mir else 0
            x = bye[ext]; x[0] += 1; x[1] += st.st_size; x[2] += on
            if n % 50000 == 0: print(f"{n} entries indexed ...", flush=True)
    fz.close()
    F = sorted(byf.items(), key=lambda kv: -kv[1][1]); E = sorted(bye.items(), key=lambda kv: -kv[1][1])
    open(os.path.join(out, "by_folder_v1.csv"), "w", encoding="utf-8").write("folder,files,gb,online_only,mirrorable,mirrorable_mb\n" + "".join(
        f'"{k}",{v[0]},{v[1] / 2 ** 30:.3f},{v[2]},{v[3]},{v[4] / 2 ** 20:.1f}\n' for k, v in F))
    open(os.path.join(out, "by_ext_v1.csv"), "w", encoding="utf-8").write("ext,files,gb,online_only\n" + "".join(f"{k or '(none)'},{v[0]},{v[1] / 2 ** 30:.3f},{v[2]}\n" for k, v in E))
    tot = sum(v[1] for v in byf.values()); on = sum(v[2] for v in byf.values())
    print(f"index: {n} files, {tot / 2 ** 40:.3f} TB, {on} online-only; top folders:")
    for k, v in F[:25]: print(f"  {v[1] / 2 ** 30:9.2f} GB  {v[0]:8d} files  {v[2]:8d} online  {v[4] / 2 ** 20:9.1f} MB mirrorable  {k}")
PATTERN = r"CS8903|CEAR|literature|Meteorolog|research|data science|freight|truck|port|air|pollut|Savannah|Georgia|justice|urban|transport|statistic|bayes"
def plan(out="dbx_index", max_mb=60, pattern=PATTERN, local_only=False):
    import gzip
    rows, mb, on = [], 0.0, 0; rx = re.compile(pattern, re.I)
    with gzip.open(os.path.join(out, "_full_v1.tsv.gz"), "rt", encoding="utf-8") as f:
        next(f)
        for l in f:
            rel, size, mt, ext, onl = l.rstrip("\n").split("\t")
            if ext not in MIRROR_EXT or int(size) > max_mb * 2 ** 20 or not rx.search(rel): continue
            if local_only and onl == "1": continue
            rows.append((rel, size, onl)); mb += int(size) / 2 ** 20; on += onl == "1"
    rows.sort(key=lambda r: (r[2], r[0]))
    open(os.path.join(out, "plan_v1.tsv"), "w", encoding="utf-8").write("rel\tsize\tonline\n" + "".join("\t".join(r) + "\n" for r in rows))
    print(f"plan: {len(rows)} files, {mb:.0f} MB; {on} online-only (each would be downloaded by mirror-plan --hydrate); {out}/plan_v1.tsv")
def mirror_plan(root, out="dbx_mirror", plan_fp="dbx_index/plan_v1.tsv", hydrate=False):
    I, fp = _index(out); done = skipped = held = 0
    for l in open(plan_fp, encoding="utf-8").read().splitlines()[1:]:
        rel, size, onl = l.split("\t")
        if onl == "1" and not hydrate: held += 1; continue
        src = os.path.join(root, rel.replace("/", os.sep)); st = os.stat(src); stamp = str(int(st.st_mtime))
        if rel in I and I[rel][0] == str(st.st_size) and I[rel][1] == stamp: skipped += 1; continue
        try: txt = _to_text(src)
        except Exception as e: print("SKIP", rel, type(e).__name__); continue
        n = _write_text(txt, os.path.join(out, rel + ".txt")); I[rel] = [st.st_size, stamp, n, len(txt)]; done += 1
        if done % 25 == 0: print(f"{done} mirrored ...", flush=True); _save_index(I, fp)
    _save_index(I, fp); print(f"mirror-plan: {done} written, {skipped} unchanged, {held} online-only held back (use --hydrate)")
'''
GUARD_A = "            st = os.stat(src)\n            if st.st_size > max_mb * 2 ** 20: continue"
GUARD_B = GUARD_A + '\n            if _online(st) and "--hydrate" not in sys.argv: continue'
DISP_A = '    elif cmd == "bridge": bridge()'
DISP_B = ('    elif cmd == "index": index_local(a[1], _opt(a, "--out", "dbx_index"))\n'
          '    elif cmd == "plan": plan(_opt(a, "--out", "dbx_index"), _opt(a, "--max-mb", 60), _opt(a, "--pattern", PATTERN), "--local-only" in a)\n'
          '    elif cmd == "mirror-plan": mirror_plan(a[1], _opt(a, "--out", "dbx_mirror"), _opt(a, "--plan", "dbx_index/plan_v1.tsv"), "--hydrate" in a)\n'
          + DISP_A)
SELF = "def selftest():\n    import tempfile"
def apply(t):
    if "def index_local(" in t: return t, "already v0.3"
    if "def mirror_local(" not in t: raise SystemExit("run patch_dropbox_v02.py first")
    for a in (OLD, GUARD_A, DISP_A, SELF):
        if t.count(a) != 1: raise SystemExit(f"anchor count {t.count(a)}: {a[:60]!r}")
    t = t.replace(OLD, NEW).replace(GUARD_A, GUARD_B).replace(DISP_A, DISP_B).replace(SELF, FUNCS.lstrip("\n") + SELF, 1)
    t = t.replace('r\"\"\"hh_dropbox.py v0.2 ', 'r\"\"\"hh_dropbox.py v0.3 (labelled creds, index, plan, mirror-plan; online-only held back) -- v0.2 ', 1)
    return t, "-> v0.3"
if __name__ == "__main__":
    raw = open(P, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, msg = apply(t)
    if t2 != t: compile(t2, P, "exec"); open(P, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
    print(P, msg)
