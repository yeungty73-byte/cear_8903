r"""patch_wordaudit_v031.py -- 2026-10-14 CEAR v1.0.20: hh_tex_wordaudit.py v0.3 -> v0.3.1 ('clos' family).
TL's run (00:41 CDT): the four flags were mathematics ("closed form" x3) and distance ("closest pair"), and the one ticket verb in the body --
"That deficit closes by the summer of 2026." (L1092) -- was KEPT because a file name on the same line contains "station". Two edits:
a mathematics/distance rule first, and a ticket-subject rule that outranks the site/facility rules. Anchored once each; refuses v0.3.1.
"""
P = "hh_tex_wordaudit.py"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
assert "v0.3 --" in s and "v0.3.1" not in s, "input is not v0.3"
A = '            elif wl in ("close", "closer", "closest") and re.search(r"(^|\\s)(to|by|enough|together|the)\\b", after) and not re.search(r"\\b(to close|close (the|a|an|out|it))\\b", low): verdict, prop = "KEEP", "distance / proximity"\n'
B = ('            elif re.search(r"closed[- ]form|closest pair|close to|closer to|closest to|close agreement", low): verdict, prop = "KEEP", "mathematics / distance"   # v0.3.1: before the site/facility rules\n'
     '            elif re.search(r"(deficit|gap|item|question|request|statement|row|ratio|hedge|case|loop|window|issue)\\w*\\s*(that\\s+)?$", before): verdict, prop = "VERB?", "is gone by / returns to unity by / is settled by / is answered by"   # v0.3.1: a ticket subject outranks a nearby file name\n') + A
assert s.count(A) == 1, "distance rule anchor not found once"
s = s.replace(A, B).replace("hh_tex_wordaudit.py v0.3 --", "hh_tex_wordaudit.py v0.3.1 --", 1)
open(P, "w", encoding="utf-8", newline="\n").write(s); print("hh_tex_wordaudit.py -> v0.3.1 (mathematics/distance first; ticket subject outranks file names)")
