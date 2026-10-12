"""build_v779.py -- derive hh_preliminary_analysis.tex v7.79 from v7.78 (307,049 B) by the asserted edit set in build_v779_edits.json."""
import json, sys, hashlib
p = sys.argv[1] if len(sys.argv) > 1 else 'hh_preliminary_analysis.tex'
t = open(p, encoding='utf-8').read(); n0 = len(t)
assert 'prelim v7.78' in t, 'input is not v7.78'
for e in json.load(open('build_v779_edits.json', encoding='utf-8')):
    assert t.count(e['anchor']) == 1, e['anchor'][:60]
    t = t.replace(e['anchor'], e['replacement'])
open(p, 'w', encoding='utf-8').write(t)
print(f"v7.78 {n0} -> v7.79 {len(t)} chars sha1 {hashlib.sha1(t.encode()).hexdigest()[:12]}")
