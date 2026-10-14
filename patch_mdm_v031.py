r"""patch_mdm_v031.py -- 2026-10-13 CEAR v1.0.20: hh_network_mdm_multiprocess.py v0.3 -> v0.3.1.
Why, from the two v0.3 runs on the 27 Drakewell dailies:
 1. The whole-series log BF (3.48 for the I-516 triple) is made in January: max |daily log BF| 5.4 falls before 04-27, when
    the normal-gamma DLM is still on its diffuse prior (C = 1e6 I, n = 1). The cumulative-BF 'first day >= 2' therefore fires
    on 2026-01-07, which is burn-in, not evidence. v0.3.1 reports the cumulative from the first dated window (04-27) and
    adds a 'burn-in 01-05..04-26' row so the January mass is visible and separate.
 2. For a triple with gaps, tau2 printed as the first COMMON day on/after TAU2 (2026-09-04 for I-516), so the 'closure' windows
    were mislabeled. v0.3.1 prints both the requested TAU2 and the first common day, and labels the windows with the latter.
 3. Two pandas 4.0 deprecation warnings silenced at source (sum(axis=1); concat(sort=True)); 27 warning lines per run were
    hiding the coverage line. Optional argv[1] = file path.
"""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "hh_network_mdm_multiprocess.py"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
assert "v0.3 --" in s and "v0.3.1" not in s, "input is not v0.3"
E = [
('"""hh_network_mdm_multiprocess.py v0.3 -- CEAR v1.0.20, 2026-10-13 (v0.3:',
 '"""hh_network_mdm_multiprocess.py v0.3.1 -- CEAR v1.0.20, 2026-10-13 (v0.3.1: burn-in row, cumulative BF from 04-27, tau2 first-common-day label, pandas warnings; v0.3:'),
("    d['heavy'] = d[[f'F{i}' for i in range(8, 14)]].sum(1)",
 "    d['heavy'] = d[[f'F{i}' for i in range(8, 14)]].sum(axis=1)"),
("    df = pd.concat({s: H[s] for s in TRIPLE}, axis=1).dropna(); df = df[(df > 0).all(axis=1)]",
 "    df = pd.concat({s: H[s] for s in TRIPLE}, axis=1, sort=True).dropna(); df = df[(df > 0).all(axis=1)]"),
("    wins = [('pre26 04-27..07-14', np.asarray((df.index >= '2026-04-27') & (df.index < TAU))),",
 "    wins = [('burn-in 01-05..04-26 (diffuse prior)', np.asarray(df.index < '2026-04-27')),\n            ('pre26 04-27..07-14', np.asarray((df.index >= '2026-04-27') & (df.index < TAU))),"),
("    cum = pd.Series(np.cumsum(lb), index=df.index); first = cum[cum.abs() >= 2.0]",
 "    lb_dated = np.where(np.asarray(df.index >= '2026-04-27'), lb, 0.0)\n    cum = pd.Series(np.cumsum(lb_dated), index=df.index); first = cum[cum.abs() >= 2.0]"),
("    print('triple I,B,G =', TRIPLE, 'tau =', df.index[tau].date(), 'tau2 =', df.index[tau2].date() if has2 else f'no data on/after {TAU2}', 'n =', len(df)); print(out.to_string(index=False))",
 "    print('triple I,B,G =', TRIPLE, 'tau =', df.index[tau].date(), 'TAU2 requested =', TAU2, 'first common day >= TAU2 =', df.index[tau2].date() if has2 else f'none', 'n =', len(df)); print(out.to_string(index=False))"),
("    print('first day |cumulative log BF| >= 2 (delta 0.95):', first.index[0].date() if len(first) else 'never')",
 "    print('first day |cumulative log BF from 04-27| >= 2 (delta 0.95):', first.index[0].date() if len(first) else 'never')"),
]
for a, b in E:
    c = s.count(a); assert c == 1, f"anchor count {c}: {a[:60]!r}"
    s = s.replace(a, b)
open(P, "w", encoding="utf-8", newline="\n").write(s); print("hh_network_mdm_multiprocess.py -> v0.3.1")
