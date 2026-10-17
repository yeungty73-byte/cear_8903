#!/usr/bin/env python
r"""patch_storyaudit_v011.py -- hh_fig_story_audit v0.1 -> v0.1.1 (2026-10-17). TL's run returned 42 private-speech lines, of
which the CR1 and DK3 standard-error labels and TeX comments ('% v7.64: ...') were false positives. v0.1.1 strips unescaped
'%' comments before matching and excludes CR\d and DK\d. Idempotent."""
P = "hh_fig_story_audit.py"
A = 'def private_lines(t):\n    return [(i, l.strip()) for i, l in enumerate(t.splitlines(), 1) if re.search(PRIV, l) and not l.lstrip().startswith("%")]'
B = ('def private_lines(t):\n    out = []\n    for i, l in enumerate(t.splitlines(), 1):\n        c = re.sub(r"(?<!\\\\)%.*$", "", l); c = re.sub(r"\\b(?:CR|DK)\\d\\b", " ", c)\n'
     '        if re.search(PRIV, c): out.append((i, l.strip()))\n    return out')
if __name__ == "__main__":
    raw = open(P, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    if B in t: print(P, "already v0.1.1")
    else:
        if t.count(A) != 1: raise SystemExit("anchor not found once")
        t = t.replace(A, B).replace('r"""hh_fig_story_audit.py v0.1 ', 'r"""hh_fig_story_audit.py v0.1.1 (comments and CR/DK labels excluded) -- v0.1 ', 1)
        compile(t, P, "exec"); open(P, "wb").write((t.replace("\n", "\r\n") if crlf else t).encode("utf-8")); print(P, "-> v0.1.1")
