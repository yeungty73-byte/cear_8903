#!/usr/bin/env python
r"""hh_cloudconvert_ocr.py v0.1 (2026-10-15, CEAR v1.0.24) -- OCR and compress the old scanned PDFs that are too large to attach (Liss & Slinn 1983
first), through CloudConvert's v2 API, so hh_pdf2txt.py can read them into text_lit/. Key from the environment only (set CLOUDCONVERT_API_KEY=...).
Pipeline per file: import/upload -> convert pdf->pdf with an OCR engine (engine and option names are read from the API's own format listing,
not assumed) -> optimize (profile archive by default; --profile web for smaller) -> export/url -> download to --out. Prints every task status;
exits 1 on any failed task; never overwrites an existing output. Usage:
  python hh_cloudconvert_ocr.py "C:\Users\...\Downloads\Air-Sea*.pdf" [more globs] [--out text_lit\ocr] [--profile archive] [--lang eng] [--no-optimize] [--dry-run]
"""
import os, sys, glob, time, json, argparse, urllib.request, urllib.error, mimetypes, uuid
API = "https://api.cloudconvert.com/v2"
def req(method, url, key, data=None, raw=None, ctype="application/json"):
    body = raw if raw is not None else (json.dumps(data).encode() if data is not None else None)
    r = urllib.request.Request(url, data=body, method=method, headers={"Authorization": "Bearer " + key, "Content-Type": ctype} if body is not None else {"Authorization": "Bearer " + key})
    try:
        with urllib.request.urlopen(r, timeout=120) as resp: return json.loads(resp.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        msg = e.read().decode(errors="replace"); raise SystemExit(f"HTTP {e.code} on {method} {url}: {msg[:800]}")
def ocr_engine(key):
    """Ask the API which pdf->pdf engines exist and which exposes OCR options; return (engine, options_dict)."""
    j = req("GET", API + "/convert/formats?filter[input_format]=pdf&filter[output_format]=pdf&include=options", key)
    cands = j.get("data", [])
    for c in cands:
        eng = c.get("engine", ""); opts = {o.get("name"): o for o in (c.get("options") or [])}
        if "ocr" in eng.lower() or any("ocr" in (n or "").lower() for n in opts): return eng, opts
    print("pdf->pdf engines seen:", [c.get("engine") for c in cands]); raise SystemExit("no OCR-capable pdf->pdf engine listed for this account -- paste the list above")
def build_tasks(eng, opts, lang, profile, optimize):
    conv = {"operation": "convert", "input": "import-1", "input_format": "pdf", "output_format": "pdf", "engine": eng}
    for n in opts:
        if n and "lang" in n.lower(): conv[n] = [lang] if (opts[n].get("type") or "").startswith("array") or "[]" in str(opts[n].get("type")) else lang
        if n and n.lower() in ("ocr", "ocr_enabled"): conv[n] = True
    tasks = {"import-1": {"operation": "import/upload"}, "ocr": conv}; last = "ocr"
    if optimize: tasks["opt"] = {"operation": "optimize", "input": "ocr", "input_format": "pdf", "profile": profile}; last = "opt"
    tasks["export-1"] = {"operation": "export/url", "input": last, "inline": False, "archive_multiple_files": False}
    return tasks
def upload(form, path):
    boundary = uuid.uuid4().hex; parts = []
    for k, v in form["parameters"].items(): parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode())
    parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{os.path.basename(path)}\"\r\nContent-Type: application/pdf\r\n\r\n".encode() + open(path, "rb").read() + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode()); body = b"".join(parts)
    r = urllib.request.Request(form["url"], data=body, method="POST", headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(r, timeout=1800) as resp: return resp.status
def run_one(path, key, eng, opts, a):
    out = os.path.join(a.out, os.path.splitext(os.path.basename(path))[0] + ".ocr.pdf")
    if os.path.exists(out): print("exists, skipped:", out); return True
    tasks = build_tasks(eng, opts, a.lang, a.profile, not a.no_optimize)
    if a.dry_run: print(json.dumps(tasks, indent=1)); return True
    job = req("POST", API + "/jobs", key, {"tasks": tasks, "tag": "cear_8903"})["data"]; jid = job["id"]
    up = next(t for t in job["tasks"] if t["name"] == "import-1"); print(f"{os.path.basename(path)}: job {jid}; uploading {os.path.getsize(path) / 1e6:.1f} MB"); upload(up["result"]["form"], path)
    while True:
        time.sleep(8); j = req("GET", API + f"/jobs/{jid}", key)["data"]; st = {t["name"]: t["status"] for t in j["tasks"]}; print("  ", st)
        if j["status"] in ("finished", "error"): break
    if j["status"] != "finished":
        for t in j["tasks"]:
            if t["status"] == "error": print("  task", t["name"], "error:", t.get("code"), t.get("message"))
        return False
    ex = next(t for t in j["tasks"] if t["name"] == "export-1"); url = ex["result"]["files"][0]["url"]; os.makedirs(a.out, exist_ok=True)
    urllib.request.urlretrieve(url, out); print(f"  -> {out} ({os.path.getsize(out) / 1e6:.1f} MB)"); return True
def main(a):
    key = os.environ.get("CLOUDCONVERT_API_KEY"); assert key, "set CLOUDCONVERT_API_KEY in the environment (never in a file that is committed)"
    me = req("GET", API + "/users/me", key)["data"]; print("account:", me.get("email", me.get("username")), "| credits:", me.get("credits"))
    eng, opts = ocr_engine(key); print("OCR engine:", eng, "| options:", sorted(o for o in opts if o)[:12])
    files = sorted(set(sum([glob.glob(p) for p in a.paths], []))); assert files, "no files match"
    ok = all(run_one(f, key, eng, opts, a) for f in files); sys.exit(0 if ok else 1)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("paths", nargs="+"); ap.add_argument("--out", default="text_lit/ocr"); ap.add_argument("--profile", default="archive"); ap.add_argument("--lang", default="eng")
    ap.add_argument("--no-optimize", action="store_true"); ap.add_argument("--dry-run", action="store_true"); main(ap.parse_args())
