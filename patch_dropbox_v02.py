#!/usr/bin/env python
r"""patch_dropbox_v02.py -- hh_dropbox v0.1 -> v0.2 (2026-10-17, CEAR v1.0.28): whole-Dropbox text mirror.
New commands:
  python hh_dropbox.py mirror-local "%USERPROFILE%\Dropbox\Tim L's audio-textbooks!" [--max-mb 60] [--out dbx_mirror]
      no credentials needed: walks the synced Dropbox folder on disk.
  python hh_dropbox.py mirror "/Tim L's audio-textbooks!" [--max-mb 60] [--out dbx_mirror]
      same through the API (refresh token on line 3 of dropbox_creds.txt), for a machine without the desktop client.
Both write, for every .pdf/.txt/.md/.tex/.csv/.json/.bib up to --max-mb (default 60), a UTF-8 text copy with '=== p.N ==='
page markers (PDFs via pymupdf, else pypdf) to <out>/<relative path>.txt, plus 90 kB parts (<name>.partK.txt) when larger,
so each part fits one GitHub file request. Skipped: node_modules, .git, __pycache__, files unchanged since the last run (size
and mtime, or content_hash, in <out>/_index_v1.tsv). Then: python hh_stage.py --push -m "... dropbox mirror ..." dbx_mirror
Idempotent patch."""
P = "hh_dropbox.py"
FUNCS = r"""
MIRROR_EXT = (".pdf", ".txt", ".md", ".tex", ".csv", ".json", ".bib")
SKIP_DIRS = ("node_modules", ".git", "__pycache__", ".ipynb_checkpoints")
def _write_text(text, dst, part=90000):
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True); open(dst, "w", encoding="utf-8").write(text); n = 1
    if len(text.encode("utf-8")) > part + 5000:
        chunks, cur = [], ""
        for blk in re.split(r"(?=\n=== p\.\d+ ===\n)", text):
            while len(blk.encode("utf-8")) > part:
                if cur: chunks.append(cur); cur = ""
                chunks.append(blk[:part]); blk = blk[part:]
            if len((cur + blk).encode("utf-8")) > part and cur: chunks.append(cur); cur = blk
            else: cur += blk
        if cur: chunks.append(cur)
        for k, c in enumerate(chunks, 1): open(dst[:-4] + f".part{k}.txt", "w", encoding="utf-8").write(c)
        n = len(chunks)
    return n
def _to_text(src):
    if src.lower().endswith(".pdf"):
        try:
            try: import pymupdf as fitz
            except ImportError: import fitz
            with fitz.open(src) as d: return "".join(f"\n=== p.{k} ===\n{p.get_text()}" for k, p in enumerate(d, 1))
        except ImportError:
            from pypdf import PdfReader
            return "".join(f"\n=== p.{k} ===\n{p.extract_text() or ''}" for k, p in enumerate(PdfReader(src).pages, 1))
    return open(src, "rb").read().decode("utf-8", "replace")
def _index(out):
    fp = os.path.join(out, "_index_v1.tsv"); I = {}
    if os.path.exists(fp):
        for l in open(fp, encoding="utf-8").read().splitlines()[1:]:
            p = l.split("\t")
            if len(p) >= 3: I[p[0]] = p[1:]
    return I, fp
def _save_index(I, fp):
    os.makedirs(os.path.dirname(fp) or ".", exist_ok=True)
    open(fp, "w", encoding="utf-8").write("rel\tsize\tstamp\tparts\tchars\n" + "".join(f"{k}\t" + "\t".join(map(str, v)) + "\n" for k, v in sorted(I.items())))
def mirror_local(root, out="dbx_mirror", max_mb=60):
    I, fp = _index(out); done = skipped = 0
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            src = os.path.join(d, f)
            if not f.lower().endswith(MIRROR_EXT): continue
            st = os.stat(src)
            if st.st_size > max_mb * 2 ** 20: continue
            rel = os.path.relpath(src, root).replace("\\", "/"); stamp = str(int(st.st_mtime))
            if rel in I and I[rel][0] == str(st.st_size) and I[rel][1] == stamp: skipped += 1; continue
            try: txt = _to_text(src)
            except Exception as e: print("SKIP", rel, type(e).__name__); continue
            n = _write_text(txt, os.path.join(out, rel + ".txt")); I[rel] = [st.st_size, stamp, n, len(txt)]; done += 1
            if done % 25 == 0: print(f"{done} mirrored ...", flush=True); _save_index(I, fp)
    _save_index(I, fp); print(f"mirror-local: {done} written, {skipped} unchanged, index {fp}")
def mirror_api(root, out="dbx_mirror", max_mb=60):
    import tempfile
    tok = access_token(); I, fp = _index(out); done = skipped = 0
    for e in listing(tok, root, recursive=True):
        if e.get(".tag") != "file" or not e["name"].lower().endswith(MIRROR_EXT) or e.get("size", 0) > max_mb * 2 ** 20: continue
        if any(s in e["path_display"].split("/") for s in SKIP_DIRS): continue
        rel = e["path_display"][len(root):].lstrip("/"); stamp = e.get("content_hash", "")
        if rel in I and I[rel][1] == stamp: skipped += 1; continue
        tmp = os.path.join(tempfile.gettempdir(), "hhdbx_" + safe(e["name"])); get(tok, e["path_lower"], tmp)
        try: txt = _to_text(tmp)
        except Exception as ex: print("SKIP", rel, type(ex).__name__); continue
        finally:
            if os.path.exists(tmp): os.remove(tmp)
        n = _write_text(txt, os.path.join(out, rel + ".txt")); I[rel] = [e.get("size", 0), stamp, n, len(txt)]; done += 1
        if done % 25 == 0: print(f"{done} mirrored ...", flush=True); _save_index(I, fp)
    _save_index(I, fp); print(f"mirror: {done} written, {skipped} unchanged, index {fp}")
def _opt(a, k, d):
    return type(d)(a[a.index(k) + 1]) if k in a else d
"""
DISPATCH = """    elif cmd == "mirror-local": mirror_local(a[1], _opt(a, "--out", "dbx_mirror"), _opt(a, "--max-mb", 60))
    elif cmd == "mirror": mirror_api(a[1], _opt(a, "--out", "dbx_mirror"), _opt(a, "--max-mb", 60))
    elif cmd == "bridge": bridge()"""
if __name__ == "__main__":
    raw = open(P, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    if "def mirror_local(" in t: print(P, "already v0.2")
    else:
        A1, A2 = "def selftest():\n    import tempfile", '    elif cmd == "bridge": bridge()'
        if t.count(A1) != 1 or t.count(A2) != 1: raise SystemExit("anchors not found once")
        t = t.replace(A1, FUNCS.lstrip("\n") + A1).replace(A2, DISPATCH).replace('r"""hh_dropbox.py v0.1 ', 'r"""hh_dropbox.py v0.2 (mirror-local, mirror) -- v0.1 ', 1)
        compile(t, P, "exec"); open(P, "wb").write((t.replace("\n", "\r\n") if crlf else t).encode("utf-8")); print(P, "-> v0.2 (mirror-local, mirror)")
