#!/usr/bin/env python
r"""hh_lead_dump.py v0.1 (2026-10-15, CEAR v1.0.24) -- the dialectic pass needs the paragraphs in front of the reader: every line of the TeX that
opens a \lead{...} paragraph (Reading, Posture, Oath, Note, Gauge, Stage, any lead) is written to met/tex_leads_dump_v1.partK.md in parts under
24,000 chars (what the connector returns whole), each with its line number, lead word, sentence count, mean words per sentence, share of
sentences under 12 words (flat), connective count (because/so/since/while/whereas/therefore/given/then), whether the first or last sentence
holds the paragraph's payoff reference (a \ref/\tabref/\stmtref), and the banlist hits (carry/carries/register/ledger/close/matter/say/said
as verbs of exposition, Importantly, notably, a priori, shape). Also met/tex_leads_index_v1.csv with the same metrics, sorted so the
paragraphs most in need of the recomposition come first (flat share high, no payoff at either end, hits > 0). Usage: python hh_lead_dump.py [--tex hh_preliminary_analysis.tex]
"""
import re, os, argparse, pandas as pd
BAN = [r"\bcarr(?:y|ies|ied)\b(?! (?:a day|heavy|one twentieth|traffic|trucks|vehicles|the counts|class))", r"\bregister\b(?!ed|s? of|\s*\\)", r"\bledger\b", r"\bclose(?:s|d)? (?:on|the|out|with)\b", r"\bmatters?\b", r"\b(?:says?|said)\b(?! GDOT| the reader| a hearing)", r"\bImportantly\b", r"\bnotably\b", r"a priori", r"\bshapes?\b(?! test| of)"]
CONN = r"\b(?:because|so that|so |since|while|whereas|therefore|given|then|hence|which is why|and so)\b"
def strip_tex(s):
    s = re.sub(r"\\(?:cite|tabref|secref|stmtref|chkref|eqnref|repofile|ref|label|figref)(?:\[[^\]]*\])?\{[^}]*\}(?:\{[^}]*\})?", " R ", s)
    s = re.sub(r"\$[^$]*\$", " M ", s); s = re.sub(r"\\[A-Za-z]+\*?", " ", s); return re.sub(r"[{}~]", " ", s)
def metrics(line):
    body = re.sub(r"^\s*\\lead\{[^}]*\}\s*", "", line); plain = strip_tex(body)
    sents = [x for x in re.split(r"(?<=[.!?;])\s+(?=[A-Z\\(])", plain) if len(x.split()) >= 3]
    n = max(len(sents), 1); words = [len(x.split()) for x in sents] or [0]
    payoff_first = bool(re.search(r"\\(?:tabref|stmtref|ref|chkref)\{", body.split(". ")[0])); payoff_last = bool(re.search(r"\\(?:tabref|stmtref|ref|chkref)\{", body.rsplit(". ", 1)[-1]))
    hits = [p for p in BAN if re.search(p, body)]
    return dict(n_sent=len(sents), mean_words=round(sum(words) / n, 1), flat_share=round(sum(1 for w in words if w < 12) / n, 2), connectives=len(re.findall(CONN, plain, re.I)),
                payoff_first=payoff_first, payoff_last=payoff_last, ban_hits=len(hits), ban_terms=";".join(re.sub(r"\\b|\(\?.*?\)", "", p)[:12] for p in hits))
def main(a):
    L = open(a.tex, encoding="utf-8").read().replace("\r\n", "\n").split("\n"); rows = []; blobs = []
    for k, l in enumerate(L):
        m = re.match(r"\s*\\lead\{([^}]*)\}", l)
        if not m: continue
        r = dict(line=k + 1, lead=m.group(1), **metrics(l), chars=len(l)); rows.append(r)
        blobs.append(f"## L{k + 1} {m.group(1)} [sent {r['n_sent']}, {r['mean_words']} w/s, flat {r['flat_share']}, conn {r['connectives']}, payoff first/last {int(r['payoff_first'])}/{int(r['payoff_last'])}, ban {r['ban_terms'] or '-'}]\n\n{l.strip()}\n")
    os.makedirs("met", exist_ok=True); I = pd.DataFrame(rows)
    I["need"] = I.flat_share * 2 + (~I.payoff_first & ~I.payoff_last).astype(int) + I.ban_hits + (I.connectives == 0).astype(int)
    I.sort_values(["need", "line"], ascending=[False, True]).to_csv("met/tex_leads_index_v1.csv", index=False)
    text = "# \\lead paragraphs, " + a.tex + " (hh_lead_dump.py v0.1)\n\n" + "\n".join(blobs); parts = []
    cur = ""
    for b in text.split("\n## "):
        piece = ("\n## " if cur else "") + b
        if len(cur) + len(piece) > 23500 and cur: parts.append(cur); cur = "## " + b
        else: cur += piece
    parts.append(cur)
    for i, p in enumerate(parts, 1): open(f"met/tex_leads_dump_v1.part{i}.md", "w", encoding="utf-8", newline="\n").write(p)
    print(f"{len(rows)} lead paragraphs -> {len(parts)} part(s); leads: {I.lead.value_counts().to_dict()}")
    print(I.sort_values(["need", "line"], ascending=[False, True]).head(20)[["line", "lead", "n_sent", "mean_words", "flat_share", "connectives", "payoff_first", "payoff_last", "ban_terms", "need"]].to_string(index=False))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--tex", default="hh_preliminary_analysis.tex"); main(ap.parse_args())
