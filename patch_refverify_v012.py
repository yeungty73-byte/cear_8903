# patch_refverify_v012.py -- 2026-10-20 CEAR v1.0.32 (turn 9). hh_ref_verify v0.1.1 -> v0.1.2: the 23 QUERY_FAILED were HTTP 400 from Crossref
# because the parameter was spelled query_bibliographic; the API's field query is query.bibliographic (dot). W4: correct parameter; also pass
# select=DOI,title,issued so the payload is small. Run: python patch_refverify_v012.py && python hh_ref_verify.py --selftest
p = "hh_ref_verify.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "query.bibliographic" in s: raise SystemExit("already at v0.1.2; nothing to do")
a = '    q = dict(query_bibliographic=title, rows=3); q.update({"mailto": mailto} if mailto else {})'
b = '    q = {"query.bibliographic": title, "rows": 3, "select": "DOI,title,issued"}; q.update({"mailto": mailto} if mailto else {})'
if a not in s: raise SystemExit("anchor not found")
s = s.replace(a, b, 1).replace("hh_ref_verify.py v0.1.1", "hh_ref_verify.py v0.1.2 (W4 query.bibliographic) -- v0.1.1", 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_ref_verify v0.1.2")
