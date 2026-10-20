# patch_refverify_v011.py -- 2026-10-20 CEAR v1.0.32 (turn 8). hh_ref_verify v0.1 -> v0.1.1 after the first real run returned 23 NOT_FOUND
# with sim 0.00 on every line including 'Environmental justice' (which cannot fail a title match): the Crossref calls were failing, and v0.1
# swallowed the exception into r["error"] without printing it. Two fixes. W2: send a User-Agent with the mailto (Crossref's polite pool;
# the default Python-urllib agent is refused by their edge) and print the first error verbatim so a network failure is never reported as
# NOT_FOUND. W3: the verdict for a line whose query raised is 'QUERY_FAILED', distinct from NOT_FOUND.
# Run: python patch_refverify_v011.py && python hh_ref_verify.py --selftest
p = "hh_ref_verify.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "QUERY_FAILED" in s: raise SystemExit("already at v0.1.1; nothing to do")
a1 = '    with urllib.request.urlopen("https://api.crossref.org/works?" + urllib.parse.urlencode(q), timeout=30) as r: return json.load(r)["message"]["items"]'
b1 = ('    req = urllib.request.Request("https://api.crossref.org/works?" + urllib.parse.urlencode(q), headers={"User-Agent": f"hh_ref_verify/0.1.1 (CEAR CS8903; mailto:{mailto or \'tleung37@gatech.edu\'})"})\n'
      '    with urllib.request.urlopen(req, timeout=30) as r: return json.load(r)["message"]["items"]')
a2 = '        except Exception as e: items = []; r["error"] = str(e)[:80]'
b2 = '        except Exception as e: items = []; r["error"] = str(e)[:160]; print("query failed:", r["title"][:50], "->", r["error"])'
a3 = '                         verdict="MATCH" if sim >= 0.6 and (not r["doi_listed"] or r["doi_listed"].lower() == found.lower()) else ("DOI_DIFFERS" if sim >= 0.6 else "NOT_FOUND")))'
b3 = '                         verdict="QUERY_FAILED" if r.get("error") else ("MATCH" if sim >= 0.6 and (not r["doi_listed"] or r["doi_listed"].lower() == found.lower()) else ("DOI_DIFFERS" if sim >= 0.6 else "NOT_FOUND"))))'
for a in (a1, a2, a3):
    if a not in s: raise SystemExit("anchor not found: " + a[:60])
s = s.replace(a1, b1, 1).replace(a2, b2, 1).replace(a3, b3, 1).replace("hh_ref_verify.py v0.1 --", "hh_ref_verify.py v0.1.1 (W2 polite User-Agent, W3 QUERY_FAILED) -- v0.1 --", 1)
s = s.replace('print(f"{sum(r[\'verdict\']==\'MATCH\' for r in rows)} MATCH,', 'print(f"{sum(r[\'verdict\']==\'QUERY_FAILED\' for r in rows)} QUERY_FAILED, {sum(r[\'verdict\']==\'MATCH\' for r in rows)} MATCH,')
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_ref_verify v0.1.1")
