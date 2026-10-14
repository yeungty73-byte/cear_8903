r"""patch_mdm_tau2.py -- 2026-10-13 CEAR v1.0.20: hh_network_mdm_multiprocess.py v0.1 -> v0.2.
Adds a second intervention date, TAU2 = 2026-08-21 (FRA Form 71: crossing 734163M on the Main St--Burnsed approach closed), and scores
the Queen--Albers log BF in windows around it as well as around the opening. The question it answers: did the Brampton->I-516 /
Brampton->Louisville coupling move when the road OPENED (07-15) or when the old approach was CLOSED (08-21)? The OSM graph of
2026-10-13 still routes every vehicle down the old approach, so a stale-map driver meets the closure, not the connector.
TAU2 can be overridden: python hh_network_mdm_multiprocess.py <glob> <outdir> 2026-08-21
Anchored edits, each asserted once; refuses a file that is already v0.2.
"""
P = "hh_network_mdm_multiprocess.py"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
assert "TAU2" not in s, "already v0.2"
E = [
 ("START, END, TAU = '2026-01-05', '2026-10-01', '2026-07-15'",
  "START, END, TAU = '2026-01-05', '2026-10-01', '2026-07-15'\nTAU2 = '2026-08-21'   # v0.2: FRA 734163M closure of the Main St--Burnsed approach"),
 ("    idx = np.arange(len(df)); tau = int(np.where(df.index >= TAU)[0][0])",
  "    idx = np.arange(len(df)); tau = int(np.where(df.index >= TAU)[0][0]); tau2 = int(np.where(df.index >= TAU2)[0][0])"),
 ("            ('whole series', np.ones(len(df), bool))]",
  "            ('tau2-10..tau2-1 (closure)', (idx >= tau2 - 10) & (idx < tau2)), ('tau2..tau2+9 (closure)', (idx >= tau2) & (idx < tau2 + 10)),\n"
  "            ('07-15..08-20 open, approach open', np.asarray((df.index >= TAU) & (df.index < TAU2))),\n"
  "            ('08-21..10-01 approach closed', np.asarray(df.index >= TAU2)),\n"
  "            ('whole series', np.ones(len(df), bool))]"),
 ("    out = pd.DataFrame(rows); out.to_csv(os.path.join(out_dir, 'hh_network_mdm_multiprocess_v1.csv'), index=False)\n    print('tau =', df.index[tau].date(), 'n =', len(df)); print(out.to_string(index=False))",
  "    out = pd.DataFrame(rows); out.to_csv(os.path.join(out_dir, 'hh_network_mdm_multiprocess_v2.csv'), index=False)\n"
  "    cum = pd.Series(np.cumsum(lb), index=df.index); first = cum[cum.abs() >= 2.0]\n"
  "    print('tau =', df.index[tau].date(), 'tau2 =', df.index[tau2].date(), 'n =', len(df)); print(out.to_string(index=False))\n"
  "    print('first day |cumulative log BF| >= 2 (delta 0.95):', first.index[0].date() if len(first) else 'never')"),
 ("    main(sys.argv[1] if len(sys.argv) > 1 else 'tada_raw/drakewell/0000*.csv', sys.argv[2] if len(sys.argv) > 2 else 'met')",
  "    if len(sys.argv) > 3: TAU2 = sys.argv[3]\n    main(sys.argv[1] if len(sys.argv) > 1 else 'tada_raw/drakewell/0000*.csv', sys.argv[2] if len(sys.argv) > 2 else 'met')"),
 ('"""hh_network_mdm_multiprocess.py -- CEAR v1.0.12, 2026-10-10', '"""hh_network_mdm_multiprocess.py v0.2 -- CEAR v1.0.20, 2026-10-13 (v0.1: v1.0.12, 2026-10-10; v0.2 adds TAU2, the 2026-08-21 approach closure)'),
]
for a, b in E:
    c = s.count(a); assert c == 1, f"anchor count {c}: {a[:60]}"
    s = s.replace(a, b)
open(P, "w", encoding="utf-8", newline="\n").write(s); print("hh_network_mdm_multiprocess.py -> v0.2 (TAU2 windows, v2 csv, first-accrual date)")
