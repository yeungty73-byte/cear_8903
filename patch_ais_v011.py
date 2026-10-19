r"""patch_ais_v011.py -- hh_ais_bulk v0.1 -> v0.1.1: the yearly listing is served as <year>/index.html (2024, 2025), so a bare
<year>/ GET can 404; fall back to index.html. A missing total-size line (2020) stays NaN. Idempotent; selftest checks the anchor."""
import sys
P = "hh_ais_bulk.py"; s = open(P, encoding="utf-8").read()
OLD = 'html = urllib.request.urlopen(BASE.format(y=y), timeout=60).read().decode("utf-8", "ignore")'
NEW = "html = fetch_listing(BASE.format(y=y))"
FN = ("def fetch_listing(url):\n"
      "    last = None\n"
      "    for u in (url, url + \"index.html\"):\n"
      "        try: return urllib.request.urlopen(u, timeout=60).read().decode(\"utf-8\", \"ignore\")\n"
      "        except Exception as e: last = e\n"
      "    raise last\n")
if "selftest" in sys.argv:
    assert OLD in s or NEW in s, "anchor missing"; print("selftest ok: anchor present"); sys.exit()
if NEW in s: print("already v0.1.1"); sys.exit()
s = s.replace(OLD, NEW).replace("def cmd_index(a):", FN + "def cmd_index(a):", 1).replace("hh_ais_bulk.py v0.1 --", "hh_ais_bulk.py v0.1.1 --", 1)
open(P, "w", encoding="utf-8").write(s); print("applied: fetch_listing fallback to index.html; v0.1.1")
