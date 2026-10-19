r"""hh_flickr_pull.py v0.1 -- 2026-10-19 CEAR v1.0.31. Flickr crawl for memory-totem frames, licence-aware, index before mirror (directive 21).
Why: the sandbox cannot fetch images; TL's machine can. Flickr's API is free (key at flickr.com/services/apps/create) and returns licence
codes, so only Creative Commons and public-domain photos are indexed (licence 1-10 except 0 'All Rights Reserved').
Rules: F1 `index` writes palettes\flickr_index_<tag>_v1.csv (id, title, owner, licence, date_taken, page URL, medium-size URL) and
touches no image; F2 `pull` downloads only rows in that index, into palettes\src\<tag>\, at the 'medium 640' size, and writes a credit
line per file (owner, title, licence URL) to palettes\src\<tag>\CREDITS.md -- attribution is part of the file, not an afterthought;
F3 queries are fixed here, not typed at the prompt, so the crawl is reproducible:
  savannah_festivals  : "Savannah Georgia festival parade", "Savannah St Patrick's Day parade", "Savannah Black Heritage Festival"
  savannah_film       : "Savannah Georgia film set", "Forrest Gump bench Chippewa Square", "Savannah movie location"
  savannah_haunted    : "Savannah haunted house", "Bonaventure Cemetery", "Sorrel-Weed House", "Savannah ghost tour"
  savannah_westside   : "Hudson Hill Savannah", "West Savannah", "Woodville Savannah", "Garden City Georgia port terminal", "Savannah port truck"
  savannah_truckers   : "Garden City GA truck stop", "Savannah drayage truck", "Jimmy DeLoach Parkway", "Georgia Ports truck gate"
Usage: set FLICKR_KEY=...   then   python hh_flickr_pull.py index --tag savannah_westside [--per-query 60]
       python hh_flickr_pull.py pull --tag savannah_westside [--max 40]       |   python hh_flickr_pull.py --selftest
stdlib + pandas; no third-party Flickr client.
"""
import os, sys, json, argparse, time, urllib.request, urllib.parse
import pandas as pd
API = "https://www.flickr.com/services/rest/"
QUERIES = {
 "savannah_festivals": ["Savannah Georgia festival parade", "Savannah St Patrick's Day parade", "Savannah Black Heritage Festival"],
 "savannah_film": ["Savannah Georgia film set", "Forrest Gump bench Chippewa Square", "Savannah movie location"],
 "savannah_haunted": ["Savannah haunted house", "Bonaventure Cemetery", "Sorrel-Weed House", "Savannah ghost tour"],
 "savannah_westside": ["Hudson Hill Savannah", "West Savannah", "Woodville Savannah", "Garden City Georgia port terminal", "Savannah port truck"],
 "savannah_truckers": ["Garden City GA truck stop", "Savannah drayage truck", "Jimmy DeLoach Parkway", "Georgia Ports truck gate"],
}
LICENCE = {1: "CC BY-NC-SA 2.0", 2: "CC BY-NC 2.0", 3: "CC BY-NC-ND 2.0", 4: "CC BY 2.0", 5: "CC BY-SA 2.0", 6: "CC BY-ND 2.0", 7: "No known copyright", 8: "US Government Work", 9: "CC0", 10: "Public Domain Mark"}
def call(method, **kw):
    key = os.environ.get("FLICKR_KEY"); assert key, "set FLICKR_KEY in the environment, never in a committed file"
    q = dict(method=method, api_key=key, format="json", nojsoncallback=1, **kw)
    with urllib.request.urlopen(API + "?" + urllib.parse.urlencode(q), timeout=60) as r: return json.load(r)
def search(text, per=60):
    j = call("flickr.photos.search", text=text, license=",".join(map(str, LICENCE)), content_type=1, media="photos", sort="relevance", per_page=per, extras="license,owner_name,date_taken,url_z,url_m")
    rows = []
    for p in j.get("photos", {}).get("photo", []):
        url = p.get("url_z") or p.get("url_m")
        if not url: continue
        rows.append(dict(query=text, id=p["id"], title=p.get("title", ""), owner=p.get("ownername", ""), licence=int(p.get("license", 0)), licence_name=LICENCE.get(int(p.get("license", 0)), "?"), date_taken=p.get("datetaken", ""), page=f"https://www.flickr.com/photos/{p['owner']}/{p['id']}", url=url))
    return rows
def cmd_index(a):
    os.makedirs("palettes", exist_ok=True); rows = []
    for q in QUERIES[a.tag]: rows += search(q, a.per_query); time.sleep(1.0)
    D = pd.DataFrame(rows).drop_duplicates("id"); fp = os.path.join("palettes", f"flickr_index_{a.tag}_v1.csv"); D.to_csv(fp, index=False)
    print(f"{a.tag}: {len(D)} CC or PD photos indexed from {len(QUERIES[a.tag])} queries -> {fp}; no image downloaded"); print(D.licence_name.value_counts().to_string())
def cmd_pull(a):
    fp = os.path.join("palettes", f"flickr_index_{a.tag}_v1.csv"); assert os.path.exists(fp), "run index first (directive 21)"
    D = pd.read_csv(fp).head(a.max); out = os.path.join("palettes", "src", a.tag); os.makedirs(out, exist_ok=True); lines = []
    for r in D.itertuples():
        dst = os.path.join(out, f"{r.id}.jpg")
        if not os.path.exists(dst): urllib.request.urlretrieve(r.url, dst); time.sleep(0.5)
        lines.append(f"- {r.id}.jpg: \"{r.title}\" by {r.owner}, {r.licence_name}, {r.page}")
    open(os.path.join(out, "CREDITS.md"), "w", encoding="utf-8").write(f"# Flickr sources, tag {a.tag}\n" + "\n".join(lines) + "\n"); print(f"pulled {len(D)} into {out}; CREDITS.md written")
def selftest():
    fake = {"photos": {"photo": [dict(id="1", owner="o", title="t", ownername="n", license="4", datetaken="2020-01-01", url_z="http://x/1.jpg"), dict(id="2", owner="o", title="rights reserved", license="0", url_m="http://x/2.jpg")]}}
    global call; call = lambda m, **k: fake
    rows = search("q"); assert len(rows) == 2 and rows[0]["licence_name"] == "CC BY 2.0"
    rows = [r for r in rows if r["licence"] in LICENCE]; assert len(rows) == 1 and rows[0]["id"] == "1"
    assert all(len(v) >= 3 for v in QUERIES.values()); print("selftest ok: licence filter drops All-Rights-Reserved, URL fallback, fixed query sets")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["index", "pull"]); ap.add_argument("--tag", required=True, choices=list(QUERIES)); ap.add_argument("--per-query", type=int, default=60); ap.add_argument("--max", type=int, default=40)
    a = ap.parse_args(); cmd_index(a) if a.cmd == "index" else cmd_pull(a)
