r"""patch_inventory_v021.py -- 2026-10-13 CEAR v1.0.20: hh_inventory3.py v0.2 -> v0.2.1.
Why: the copy on main (commit 7fab078) begins with unresolved git conflict markers (<<<<<<< Updated upstream / ======= /
>>>>>>> Stashed changes) around its first docstring line, so `python hh_inventory3.py` is a SyntaxError before it reads a root.
Edits, each anchored once:
 1. Conflict block collapsed to one docstring line; version stamped v0.2.1.
 2. dbx_cear root set to the folder TL named 2026-10-13 21:48 CDT:
    C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR
    The old science\8903\CEAR path is kept as a probe: the run prints which of the two exists.
 3. Drakewell locator: after the walk, every file whose name matches 0000<8 digits>- is listed root:relpath, so the folder the
    22 daily CSVs actually live in is printed, not guessed. Also written to inventory/drakewell_locator_v1.csv.
Refuses a file that is already v0.2.1.
"""
P = "hh_inventory3.py"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
assert "v0.2.1" not in s, "already v0.2.1"
E = [
('<<<<<<< Updated upstream\nr"""hh_inventory3.py v0.2 -- 2026-10-12 CEAR v1.0.19 (supersedes v0.1 of v1.0.16)\n=======\n"""hh_inventory3.py v0.2 -- 2026-10-12 CEAR v1.0.19 (supersedes v0.1 of v1.0.16)\n>>>>>>> Stashed changes\n',
 'r"""hh_inventory3.py v0.2.1 -- 2026-10-13 CEAR v1.0.20 (v0.2.1: conflict markers removed, dbx_cear = COMP\\data science\\research\\CS8903_CEAR, Drakewell locator; v0.2 -- 2026-10-12 CEAR v1.0.19, supersedes v0.1 of v1.0.16)\n'),
('    "dbx_cear": r"C:\\Users\\TimothyLeung\\Dropbox\\Tim L\'s audio-textbooks!\\science\\8903\\CEAR",',
 '    "dbx_cear": r"C:\\Users\\TimothyLeung\\Dropbox\\Tim L\'s audio-textbooks!\\COMP\\data science\\research\\CS8903_CEAR",'),
('BIG_MB = 25.0\n',
 'BIG_MB = 25.0\nPROBE = [r"C:\\Users\\TimothyLeung\\Dropbox\\Tim L\'s audio-textbooks!\\science\\8903\\CEAR",\n         r"C:\\Users\\TimothyLeung\\Dropbox\\Tim L\'s audio-textbooks!\\COMP\\data science\\research\\CS8903_CEAR"]\nDRAKE_RE = re.compile(r"^0000\\d{8}-")\n'),
('    print(f"exact duplicates across/within roots: {int((F.dup_of != \'\').sum())}")\n',
 '    print(f"exact duplicates across/within roots: {int((F.dup_of != \'\').sum())}")\n'
 '    for q in PROBE: print(("exists  " if os.path.isdir(q) else "absent  ") + q)\n'
 '    D = F[F.relpath.map(lambda r: bool(DRAKE_RE.match(os.path.basename(r))))]\n'
 '    D.to_csv(os.path.join(OUT, "drakewell_locator_v1.csv"), index=False)\n'
 '    print(f"Drakewell daily files found: {len(D)}"); print(D[["root", "relpath", "mb", "modified"]].to_string(index=False) if len(D) else "  none under the three roots -- run: dir /s /b \\"%USERPROFILE%\\\\Dropbox\\\\000000510649*.csv\\"")\n'),
]
for a, b in E:
    c = s.count(a); assert c == 1, f"anchor count {c}: {a[:70]!r}"
    s = s.replace(a, b)
open(P, "w", encoding="utf-8", newline="\n").write(s); print("hh_inventory3.py -> v0.2.1 (conflict markers removed, dbx_cear root, Drakewell locator)")
