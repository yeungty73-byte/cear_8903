#!/usr/bin/env python
r"""hh_dropbox.py v0.1 (2026-10-17, CEAR v1.0.28) -- Dropbox bridge, credentials kept local.
Credentials: dropbox_creds.txt in the repo root (added to .gitignore by this script; never staged), three lines:
    line 1  App key
    line 2  App secret
    line 3  refresh token (written by `auth`)  -- or a generated access token (starts 'sl.'; short-lived) for a quick test
App console settings: scoped app; permissions files.metadata.read, files.content.read, files.content.write;
  'Allow public clients (Implicit Grant & PKCE)' = Disallow (this client holds its secret; no browser redirect is used).
Commands:
  python hh_dropbox.py auth                         print the authorize URL, paste the code back -> refresh token on line 3
  python hh_dropbox.py whoami                       check the token
  python hh_dropbox.py ls "/Tim L's audio-textbooks!/Meteorological physics"   [--recursive]
  python hh_dropbox.py get "<dropbox path>" <local path>
  python hh_dropbox.py put <local path> "<dropbox path>"          (overwrite; <= 150 MB)
  python hh_dropbox.py bridge                       the route by which the assistant reaches Dropbox:
      dbx_bridge/requests.txt  (pushed by the assistant): one Dropbox path per line; folders are listed, files fetched;
                               PDFs are converted to text with '=== p.N ===' markers (pymupdf), text files copied;
                               results land in dbx_bridge/inbox/, listings in dbx_bridge/inbox/_listing_v1.tsv
      dbx_bridge/outbox/manifest.tsv (pushed by the assistant): local_rel_path <TAB> dropbox_path -> uploaded (edit path)
      then: python hh_stage.py --push -m "... dropbox bridge ..." dbx_bridge
  python hh_dropbox.py --selftest                   offline checks (no network)
"""
import base64, json, os, re, sys, urllib.parse, urllib.request
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
CRED = "dropbox_creds.txt"; API = "https://api.dropboxapi.com"; CONTENT = "https://content.dropboxapi.com"
MAXB = 150 * 2 ** 20; TEXT_EXT = (".txt", ".md", ".csv", ".tex", ".json", ".py", ".bib", ".tsv")
def ensure_ignored():
    gi = ".gitignore"; s = open(gi, encoding="utf-8").read() if os.path.exists(gi) else ""
    if CRED not in s.split():
        open(gi, "a", encoding="utf-8").write(("\n" if s and not s.endswith("\n") else "") + CRED + "\n"); print(f"{CRED} added to .gitignore")
def creds():
    if not os.path.exists(CRED): sys.exit(f"{CRED} missing: put App key, App secret (and later the refresh token) on three lines")
    L = [l.strip() for l in open(CRED, encoding="utf-8").read().splitlines() if l.strip()]
    if len(L) < 2: sys.exit(f"{CRED}: need at least App key and App secret")
    return L[0], L[1], (L[2] if len(L) > 2 else "")
def http(url, data=None, headers=None, raw=False):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=300) as r: b = r.read(); return b if raw else json.loads(b or b"{}")
    except urllib.error.HTTPError as e: sys.exit(f"HTTP {e.code} {url}: {e.read()[:400]!r}")
def basic(k, s): return "Basic " + base64.b64encode(f"{k}:{s}".encode()).decode()
def auth_url(k): return "https://www.dropbox.com/oauth2/authorize?" + urllib.parse.urlencode(dict(client_id=k, response_type="code", token_access_type="offline"))
def access_token():
    k, s, t = creds()
    if not t: sys.exit("no token on line 3: run  python hh_dropbox.py auth")
    if t.startswith("sl."): return t
    r = http(API + "/oauth2/token", urllib.parse.urlencode(dict(grant_type="refresh_token", refresh_token=t)).encode(),
             {"Authorization": basic(k, s), "Content-Type": "application/x-www-form-urlencoded"}); return r["access_token"]
def arg(d): return json.dumps(d, ensure_ascii=True)
def rpc(tok, ep, body): return http(API + "/2/" + ep, json.dumps(body).encode(), {"Authorization": "Bearer " + tok, "Content-Type": "application/json"})
def listing(tok, path, recursive=False):
    r = rpc(tok, "files/list_folder", dict(path=path, recursive=recursive, limit=2000)); E = r["entries"]
    while r.get("has_more"): r = rpc(tok, "files/list_folder/continue", dict(cursor=r["cursor"])); E += r["entries"]
    return E
def get(tok, path, out):
    b = http(CONTENT + "/2/files/download", b"", {"Authorization": "Bearer " + tok, "Dropbox-API-Arg": arg(dict(path=path))}, raw=True)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True); open(out, "wb").write(b); return len(b)
def put(tok, local, path):
    b = open(local, "rb").read()
    if len(b) > MAXB: sys.exit(f"{local}: {len(b)} bytes > 150 MB single-upload limit")
    return http(CONTENT + "/2/files/upload", b, {"Authorization": "Bearer " + tok, "Content-Type": "application/octet-stream",
                                                 "Dropbox-API-Arg": arg(dict(path=path, mode="overwrite", mute=True))})
def pdf_to_text(src, dst):
    try: import pymupdf as fitz
    except ImportError: import fitz
    with fitz.open(src) as d: open(dst, "w", encoding="utf-8").write("".join(f"\n=== p.{k} ===\n{p.get_text()}" for k, p in enumerate(d, 1)))
def safe(p): return re.sub(r"[^A-Za-z0-9._-]+", "_", p.strip("/"))[-150:]
def read_requests(fp="dbx_bridge/requests.txt"):
    return [l.strip() for l in open(fp, encoding="utf-8").read().splitlines() if l.strip() and not l.startswith("#")] if os.path.exists(fp) else []
def read_manifest(fp="dbx_bridge/outbox/manifest.tsv"):
    if not os.path.exists(fp): return []
    return [tuple(l.split("\t", 1)) for l in open(fp, encoding="utf-8").read().splitlines() if "\t" in l and not l.startswith("#")]
def bridge():
    tok = access_token(); os.makedirs("dbx_bridge/inbox", exist_ok=True); log = []; rows = ["path\tsize\tmodified"]
    for p in read_requests():
        md = rpc(tok, "files/get_metadata", dict(path=p))
        if md.get(".tag") == "folder":
            for e in listing(tok, p, recursive=True):
                rows.append(f"{e['path_display']}\t{e.get('size', '')}\t{e.get('server_modified', '')}")
            log.append(f"listed {p}"); continue
        out = os.path.join("dbx_bridge", "inbox", safe(p)); n = get(tok, p, out)
        if out.lower().endswith(".pdf"):
            pdf_to_text(out, out[:-4] + ".txt"); os.remove(out); log.append(f"fetched {p} -> {out[:-4]}.txt (text, page markers)")
        elif not out.lower().endswith(TEXT_EXT):
            os.remove(out); log.append(f"fetched {p}: {n} bytes, binary not kept")
        else: log.append(f"fetched {p} -> {out}")
    open("dbx_bridge/inbox/_listing_v1.tsv", "w", encoding="utf-8").write("\n".join(rows) + "\n")
    for lp, dp in read_manifest():
        put(tok, os.path.join("dbx_bridge", "outbox", lp), dp); log.append(f"uploaded {lp} -> {dp}")
    open("dbx_bridge/bridge_log_v1.txt", "a", encoding="utf-8").write("\n".join(log) + "\n"); print("\n".join(log) or "nothing requested")
def selftest():
    import tempfile; d = tempfile.mkdtemp(); cwd = os.getcwd(); os.chdir(d)
    try:
        open(CRED, "w").write("KEY\nSECRET\n"); ensure_ignored(); assert CRED in open(".gitignore").read()
        k, s, t = creds(); assert (k, s, t) == ("KEY", "SECRET", "")
        u = auth_url(k); assert "token_access_type=offline" in u and "response_type=code" in u
        h = arg(dict(path="/Tim L's audio-textbooks!/Meteorology Today\u00e9.pdf")); h.encode("ascii")
        os.makedirs("dbx_bridge/outbox"); open("dbx_bridge/requests.txt", "w").write("# c\n/a/b.pdf\n\n/folder\n")
        open("dbx_bridge/outbox/manifest.tsv", "w").write("x.md\t/CS8903_CEAR/x.md\n")
        assert read_requests() == ["/a/b.pdf", "/folder"] and read_manifest() == [("x.md", "/CS8903_CEAR/x.md")]
        assert basic("a", "b") == "Basic YTpi" and safe("/Tim L's audio-textbooks!/x y.pdf").endswith("x_y.pdf")
    finally: os.chdir(cwd)
    print("selftest ok: creds parsed, .gitignore guarded, offline authorize URL, ASCII-safe API header, bridge files parsed")
if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "--selftest": selftest(); sys.exit()
    ensure_ignored(); cmd = a[0]
    if cmd == "auth":
        k, s, _ = creds(); print("open:", auth_url(k)); code = input("paste the code: ").strip()
        r = http(API + "/oauth2/token", urllib.parse.urlencode(dict(code=code, grant_type="authorization_code")).encode(),
                 {"Authorization": basic(k, s), "Content-Type": "application/x-www-form-urlencoded"})
        open(CRED, "w", encoding="utf-8").write(f"{k}\n{s}\n{r['refresh_token']}\n"); print("refresh token stored on line 3 of", CRED)
    elif cmd == "whoami": print(rpc(access_token(), "users/get_current_account", None).get("email"))
    elif cmd == "ls":
        for e in listing(access_token(), a[1], "--recursive" in a): print(e[".tag"][0], e.get("size", ""), e["path_display"])
    elif cmd == "get": print(get(access_token(), a[1], a[2]), "bytes")
    elif cmd == "put": print(put(access_token(), a[1], a[2]).get("path_display"))
    elif cmd == "bridge": bridge()
    else: sys.exit(__doc__)
