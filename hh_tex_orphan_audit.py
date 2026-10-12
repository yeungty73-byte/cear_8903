"""hh_tex_orphan_audit.py v0.1 -- CEAR v1.0.17. Audits the report's figure/table linkage before a new panel or table is admitted.
Reads hh_preliminary_analysis.tex; reports all figure/table labels, label line, caption prefix, references (Fig.~\\ref, Figure~\\ref, \\tabref,
Table~\\ref), and tabback/return links. A label is orphaned when it has no in-body reference outside its own environment; a reference is dangling
when it names no label. The report's style requires both: every figure/table has an analytic use and a [return to ...] link. Output:
met/tex_orphan_audit_v1.csv and stdout grouped into orphaned, no-return, dangling. This is a structural audit, not a claim that an item is useful.
Usage: python hh_tex_orphan_audit.py [tex path]
"""
import os, re, sys, pandas as pd
P = sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read()
ENV = re.compile(r"\\begin\{(figure\*?|table\*?)\}(.*?)\\end\{\1\}", re.S)
LAB = re.compile(r"\\label\{([^}]+)\}")
REF = re.compile(r"\\(?:tabref|figref)\{([^}]+)\}|(?:Fig(?:ure)?|Table)~?\\ref\{([^}]+)\}")
BACK = re.compile(r"\\tabback\{([^}]+)\}")
rows=[]; labels=set(); envs=[]
for m in ENV.finditer(t):
    kind, body = m.group(1), m.group(2); ls=LAB.findall(body)
    cap=re.search(r"\\caption\{(.{0,240})", body, re.S)
    for lab in ls:
        labels.add(lab); envs.append((lab, kind, m.start(), (cap.group(1) if cap else "").replace("\n"," "))
refs=[]
for m in REF.finditer(t):
    lab=m.group(1) or m.group(2)
    refs.append((lab,m.start()))
for lab,kind,start,cap in envs:
    nref=sum(1 for x,p in refs if x==lab and not (start <= p <= start+8000))
    block=t[start:start+12000]
    rows.append(dict(label=lab, kind=kind, line=t[:start].count("\n")+1, n_body_refs=nref, has_tabback=bool(BACK.search(block)),
                     caption_prefix=cap[:180], status="ok" if nref and BACK.search(block) else ("orphan" if not nref else "no_return")))
dang=sorted(set(x for x,_ in refs)-labels)
for lab in dang: rows.append(dict(label=lab,kind="reference",line="",n_body_refs=0,has_tabback=False,caption_prefix="",status="dangling_reference"))
out=pd.DataFrame(rows).sort_values(["status","kind","label"]); os.makedirs("met",exist_ok=True); out.to_csv("met/tex_orphan_audit_v1.csv",index=False)
for s,g in out.groupby("status",sort=False): print("==",s); print(g[["kind","label","line","n_body_refs","has_tabback"]].to_string(index=False))
print("wrote met/tex_orphan_audit_v1.csv; labels",len(labels),"references",len(refs))
