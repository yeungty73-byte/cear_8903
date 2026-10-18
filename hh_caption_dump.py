#!/usr/bin/env python
"""hh_caption_dump.py v0.1 (2026-10-18, CEAR v1.0.30): write the \\caption text of chosen labels to tex_staged/captions_worst10_v1.md so the
caption pass (Object -> Premise or Comparison -> Rule -> judgement -> back-link) can be drafted from the text without the 500 kB TeX.
Usage: python hh_caption_dump.py [label ...]   (default: the ten worst of met/fig_story_audit_v1.csv)"""
import re, sys, os, pandas as pd
TEX = "hh_preliminary_analysis.tex"; OUT = "tex_staged/captions_worst10_v1.md"
def captions(T):
    out = {}
    for m in re.finditer(r"\\caption\{", T):
        i = m.end(); d = 1
        while d and i < len(T): d += {"{": 1, "}": -1}.get(T[i], 0); i += 1
        cap = T[m.end():i - 1]; lab = re.search(r"\\label\{([^}]+)\}", T[i:i + 400])
        if lab: out[lab.group(1)] = cap
    return out
if __name__ == "__main__":
    labels = sys.argv[1:]
    if not labels and os.path.exists("met/fig_story_audit_v1.csv"):
        A = pd.read_csv("met/fig_story_audit_v1.csv"); labels = list(A.sort_values("score").label.head(10))
    C = captions(open(TEX, encoding="utf-8").read()); os.makedirs("tex_staged", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        for l in labels: f.write(f"### {l}\n{C.get(l, 'NOT FOUND')}\n\n")
    print("wrote", OUT, len(labels), "captions;", sum(l not in C for l in labels), "not found")
