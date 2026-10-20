r"""hh_ref_verify.py v0.1 -- 2026-10-20 CEAR v1.0.32 (turn 7). Verify every entry of a REFERENCES_TO_GET*.md against Crossref before anyone
spends time retrieving it. Why: the 2026-10-20 addendum carried DOIs typed from memory; a wish list is a request for other people's hours, so
each line is checked by machine, not asserted. Rule W1: for each reference line (author-year pattern), query api.crossref.org/works with the
title words; accept the top hit if its title token-Jaccard with the listed title is >= 0.6; print listed DOI, found DOI, match flag; write
<file>_verify_v1.csv. Lines with no DOI get the Crossref DOI proposed. Nothing is edited in the list; the CSV is the record and the next
addendum is corrected from it. Usage: python hh_ref_verify.py REFERENCES_TO_GET_addendum_2026-10-20.md [--mailto you@x]   |  --selftest (offline)
"""
import re, sys, json, csv, urllib.request, urllib.parse, time, os
RX = re.compile(r"^(?P<auth>[A-Z][^()]{2,200}?)\s\((?P<year>\d{4}|n\.d\.)[a-z]?(?:,[^)]*)?\)\.\s(?P<title>.+?)[.?]\s", re.U)
def toks(s): return set(re.findall(r"[a-z0-9]{3,}", s.lower()))
def jac(a, b): return len(a & b) / max(len(a | b), 1)
def parse(md):
    out = []
    for ln in md.splitlines():
        ln = ln.strip()
        if ln.startswith("(have)"): ln = ln[6:].strip()
        m = RX.match(ln)
        if not m: continue
        doi = re.search(r"10\.\d{4,9}/\S+", ln); out.append(dict(line=ln, year=m.group("year"), title=m.group("title").strip("* "), doi_listed=doi.group(0).rstrip(".)]") if doi else ""))
    return out
def crossref(title, mailto=None):
    q = {"query.bibliographic": title, "rows": 3, "select": "DOI,title,issued"}; q.update({"mailto": mailto} if mailto else {})
    with urllib.request.urlopen("https://api.crossref.org/works?" + urllib.parse.urlencode(q), timeout=30) as r: return json.load(r)["message"]["items"]
def verify(refs, fetch=crossref):
    rows = []
    for r in refs:
        try: items = fetch(r["title"])
        except Exception as e: items = []; r["error"] = str(e)[:80]
        best = max(items, key=lambda it: jac(toks(" ".join(it.get("title", []))), toks(r["title"])), default=None)
        sim = jac(toks(" ".join(best.get("title", []))), toks(r["title"])) if best else 0.0
        found = best.get("DOI", "") if best else ""; yr = str((best.get("issued", {}).get("date-parts") or [[""]])[0][0]) if best else ""
        rows.append(dict(title=r["title"], year_listed=r["year"], doi_listed=r["doi_listed"], doi_found=found, year_found=yr, title_sim=round(sim, 2),
                         verdict="MATCH" if sim >= 0.6 and (not r["doi_listed"] or r["doi_listed"].lower() == found.lower()) else ("DOI_DIFFERS" if sim >= 0.6 else "NOT_FOUND")))
        time.sleep(0.2)
    return rows
def selftest():
    md = "A. Train, K. E. (2009). *Discrete choice methods with simulation* (2nd ed.). Cambridge University Press.\nTessum, C. W., & others. (2021). PM2.5 polluters disproportionately and systemically affect people of color in the United States. *Science Advances, 7*(18). https://doi.org/10.1126/sciadv.abf4491\n(have) Lane, H. M. (2022). Historical redlining is associated with present-day air pollution disparities in U.S. cities. *ES&T Letters*.\nnot a reference line\n"
    refs = parse(md); assert len(refs) == 3 and refs[1]["doi_listed"] == "10.1126/sciadv.abf4491", refs
    fake = {"Discrete choice methods with simulation": [dict(title=["Discrete Choice Methods with Simulation"], DOI="10.1017/cbo9780511805271", issued={"date-parts": [[2009]]})],
            "PM2.5 polluters disproportionately and systemically affect people of color in the United States": [dict(title=["PM 2.5 polluters disproportionately and systemically affect people of color in the United States"], DOI="10.1126/sciadv.abf4491", issued={"date-parts": [[2021]]})],
            "Historical redlining is associated with present-day air pollution disparities in U.S. cities": [dict(title=["Unrelated paper about fish"], DOI="10.1000/x", issued={"date-parts": [[2022]]})]}
    rows = verify(refs, fetch=lambda t: fake.get(t, [])); v = [r["verdict"] for r in rows]
    assert v == ["MATCH", "MATCH", "NOT_FOUND"], v
    print("selftest ok: parser (3 of 4 lines), DOI extraction, Jaccard match, DOI comparison, not-found path")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    fp = sys.argv[1]; mailto = sys.argv[sys.argv.index("--mailto") + 1] if "--mailto" in sys.argv else None
    rows = verify(parse(open(fp, encoding="utf-8").read()), fetch=lambda t: crossref(t, mailto)); out = os.path.splitext(fp)[0] + "_verify_v1.csv"
    with open(out, "w", newline="", encoding="utf-8") as fh: w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for r in rows: print(f"{r['verdict']:12s} sim {r['title_sim']:.2f} listed {r['doi_listed'] or '-':40s} found {r['doi_found'] or '-'}  | {r['title'][:70]}")
    print(f"{sum(r['verdict']=='MATCH' for r in rows)} MATCH, {sum(r['verdict']=='DOI_DIFFERS' for r in rows)} DOI_DIFFERS, {sum(r['verdict']=='NOT_FOUND' for r in rows)} NOT_FOUND -> {out}")
