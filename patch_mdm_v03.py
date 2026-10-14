r"""patch_mdm_v03.py -- 2026-10-13 CEAR v1.0.20: hh_network_mdm_multiprocess.py v0.2 -> v0.3.
Why: the v0.2 run died with KeyError '510129' because the default glob tada_raw/drakewell/0000*.csv names a folder the repo does
not have, so H was empty and the first key lookup failed. The 22 Drakewell dailies live in the Dropbox CEAR folder. Three edits:
 1. --triple: the (downstream I, upstream B, exogenous G) stations become arguments, so the Figure 9 target series
    (Brampton 510107 -> Louisville 510649 | Grange 511113) can be scored with the same machinery as the I-516 triple.
 2. Fail-fast: an empty glob or a missing station prints which files/stations were found and stops; no pandas traceback.
 3. TAU2 guard: if the common-coverage series ends before TAU2 (510129 has 13 post-window days), the closure windows are
    reported as 'no data' instead of raising IndexError.
Usage: python hh_network_mdm_multiprocess.py "<folder>\0000*.csv" met 2026-08-21 510129 510107 511113
       python hh_network_mdm_multiprocess.py "<folder>\0000*.csv" met 2026-08-21 510649 510107 511113
Output name carries the triple: met/hh_network_mdm_multiprocess_v3_<I>_<B>_<G>.csv. Refuses a file that is already v0.3.
"""
P = "hh_network_mdm_multiprocess.py"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
assert "v0.3" not in s, "already v0.3"
E = [
('"""hh_network_mdm_multiprocess.py v0.2 -- CEAR v1.0.20, 2026-10-13',
 '"""hh_network_mdm_multiprocess.py v0.3 -- CEAR v1.0.20, 2026-10-13 (v0.3: station triple as arguments, fail-fast on empty glob, TAU2 guard; v0.2 -- CEAR v1.0.20, 2026-10-13'),
("TAU2 = '2026-08-21'   # v0.2: FRA 734163M closure of the Main St--Burnsed approach",
 "TAU2 = '2026-08-21'   # v0.2: FRA 734163M closure of the Main St--Burnsed approach\nTRIPLE = ['510129', '510107', '511113']   # v0.3: (I downstream, B upstream, G exogenous)"),
("        if g is not None and len(g): H[os.path.basename(f)[6:12]] = g\n    df = pd.concat({s: H[s] for s in ['510129', '510107', '511113']}, axis=1).dropna(); df = df[(df > 0).all(axis=1)]\n    one = np.ones(len(df)); I = df['510129'].values; B = df['510107'].values; G = df['511113'].values",
 "        if g is not None and len(g): H[os.path.basename(f)[6:12]] = g\n"
 "    if not H: raise SystemExit(f'no Drakewell daily files match {src_glob!r} -- pass the folder that holds the 22 0000*.csv files')\n"
 "    missing = [s for s in TRIPLE if s not in H]\n"
 "    if missing: raise SystemExit(f'stations {missing} not among the files found: {sorted(H)}')\n"
 "    cov = {s: (H[s].index.min().date(), H[s].index.max().date(), int((H[s].index >= TAU).sum())) for s in TRIPLE}\n"
 "    print('coverage (first, last, weekdays >= tau):', cov)\n"
 "    df = pd.concat({s: H[s] for s in TRIPLE}, axis=1).dropna(); df = df[(df > 0).all(axis=1)]\n"
 "    one = np.ones(len(df)); I = df[TRIPLE[0]].values; B = df[TRIPLE[1]].values; G = df[TRIPLE[2]].values"),
("    idx = np.arange(len(df)); tau = int(np.where(df.index >= TAU)[0][0]); tau2 = int(np.where(df.index >= TAU2)[0][0])",
 "    idx = np.arange(len(df)); tau = int(np.where(df.index >= TAU)[0][0])\n"
 "    has2 = bool((df.index >= TAU2).any()); tau2 = int(np.where(df.index >= TAU2)[0][0]) if has2 else len(df)"),
("    out = pd.DataFrame(rows); out.to_csv(os.path.join(out_dir, 'hh_network_mdm_multiprocess_v2.csv'), index=False)",
 "    out = pd.DataFrame(rows); out.to_csv(os.path.join(out_dir, f'hh_network_mdm_multiprocess_v3_{\"_\".join(TRIPLE)}.csv'), index=False)"),
("    print('tau =', df.index[tau].date(), 'tau2 =', df.index[tau2].date(), 'n =', len(df)); print(out.to_string(index=False))",
 "    print('triple I,B,G =', TRIPLE, 'tau =', df.index[tau].date(), 'tau2 =', df.index[tau2].date() if has2 else f'no data on/after {TAU2}', 'n =', len(df)); print(out.to_string(index=False))"),
("    if len(sys.argv) > 3: TAU2 = sys.argv[3]",
 "    if len(sys.argv) > 3: TAU2 = sys.argv[3]\n    if len(sys.argv) > 6: TRIPLE = sys.argv[4:7]"),
]
for a, b in E:
    c = s.count(a); assert c == 1, f"anchor count {c}: {a[:70]}"
    s = s.replace(a, b)
open(P, "w", encoding="utf-8", newline="\n").write(s); print("hh_network_mdm_multiprocess.py -> v0.3 (triple args, fail-fast, TAU2 guard)")
