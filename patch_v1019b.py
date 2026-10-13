r"""patch_v1019b.py -- 2026-10-12 CEAR v1.0.19. hh_figures_v3.py v0.4 as written by the FIRST copy of patch_v1019a (sha1 288b7b353d11,
long legend labels in fig_so2cp) -> the v0.4 of record (f42c7ad6c01e): four legend labels shortened so the last one stays on the canvas
at the 7.0 in width under hh_style v0.2's font metrics. Hashes are taken on LF-normalised text, so a CRLF working copy hashes the same.
Usage: python patch_v1019b.py
"""
import hashlib
P = "hh_figures_v3.py"; raw = open(P, "rb").read(); s = raw.replace(b"\r\n", b"\n").decode("utf-8")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]
if h0 == "f42c7ad6c01e": raise SystemExit(f"{P} is already the v0.4 of record (f42c7ad6c01e); nothing to do")
assert h0 == "288b7b353d11", f"input is not the 288b7b353d11 build ({h0}); re-run patch_v1019a on the v0.3.2 file instead"
for old, new in [('"1002, receptor of record, 1.6 km"', '"1002, record, 1.6 km"'), ('"8-K staged shutdown 2025-08-20 to 09-30"', '"8-K shutdown 2025-08-20..09-30"'),
                 ('"modal break, p99 statistic"', '"modal break, p99"'), (r'r"share$\geq$MDL mode at 1002: the re-zero"', r'r"share$\geq$MDL mode: the re-zero"')]:
    assert s.count(old) == 1, old; s = s.replace(old, new)
h1 = hashlib.sha1(s.encode()).hexdigest()[:12]; assert h1 == "f42c7ad6c01e", h1
open(P, "w", encoding="utf-8", newline="\n").write(s); print(f"{P}: {h0} -> {h1}  (v0.4 of record)")
