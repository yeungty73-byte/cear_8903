r"""patch_inventory_v023.py -- 2026-10-20 CEAR v1.0.32. hh_inventory3 v0.2.2 -> v0.2.3: two E: roots (ais_tmp, e_cear) and the SKIPDIR
entries MACHINE_ROOTS v1 asked for. Missing roots are already tolerated (printed as MISSING). Positional override now takes up to five paths.
Run: python patch_inventory_v023.py && python hh_inventory3.py
"""
p = "hh_inventory3.py"; s = open(p, encoding="utf-8").read()
old_roots = '''    "dbx_met":  r"C:\\Users\\TimothyLeung\\Dropbox\\Tim L's audio-textbooks!\\Meteorological physics",
}'''
new_roots = '''    "dbx_met":  r"C:\\Users\\TimothyLeung\\Dropbox\\Tim L's audio-textbooks!\\Meteorological physics",
    "ais_tmp":  r"E:\\ais_tmp",
    "e_cear":   r"E:\\cear_8903",
}'''
old_skip = 'SKIPDIR = {".git", "__pycache__", ".ipynb_checkpoints", "node_modules"}'
new_skip = 'SKIPDIR = {".git", "__pycache__", ".ipynb_checkpoints", "node_modules", "OpenCourseWare_MIT", "OpenShiftProject-main", "sensorreadingwebbackend-main", "sensorreadingwebfrontend-main"}'
old_main = '''    a = sys.argv[1:4]
    main(dict(zip(["repo", "dbx_cear", "dbx_met"], a)) if len(a) == 3 else ROOTS)'''
new_main = '''    a = sys.argv[1:6]
    main(dict(zip(["repo", "dbx_cear", "dbx_met", "ais_tmp", "e_cear"], a)) if len(a) >= 3 else ROOTS)'''
for o, n in [(old_roots, new_roots), (old_skip, new_skip), (old_main, new_main)]:
    assert o in s, "anchor not found: " + o[:60]
    s = s.replace(o, n)
s = s.replace("hh_inventory3.py v0.2.2", "hh_inventory3.py v0.2.3 (five roots: + E:\\ais_tmp, E:\\cear_8903; SKIPDIR + OCW and the two code dumps) -- v0.2.2", 1)
open(p, "w", encoding="utf-8").write(s); print("patched -> hh_inventory3 v0.2.3")
