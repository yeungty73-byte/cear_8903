r"""patch_v7100q.py -- 2026-10-14 CEAR v1.0.22: hh_preliminary_analysis.tex v7.100p -> v7.100q. The p.24 sentence that still said the kernel
waits on H_{r,t} is updated to the state of record: the counted-road half arrived 2026-10-09 (Drakewell, 22 stations, tab:tadawin) and the layer was
driven on it (tab:bridge, tab:refit; counted roads <= 0.07 ug/m3 of a 0.17-0.81 delta); only the connector-side half H_{conn,t} waits (GPA
R002587, NPMRDS). One anchored replacement; refuses v7.100q.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert "% v7.100p" in t and "% v7.100q" not in t, f"input is not v7.100p ({len(t)} chars)"
OLD = 'Inputs are the \\secref{sec:next}{\\S9 Pending Data} requests; the kernel is wired into \\repofile{hh_model.py} as \\texttt{traffic\\_layer()} when $H_{r,t}$ arrives.'
NEW = 'The counted-road half of $H_{r,t}$ has arrived: the Drakewell extract of 2026-10-09 supplies 22 stations from 2024-01-01 (\\tabref{tab:tadawin}), and the layer has been driven once on it---\\tabref{tab:bridge} is $\\delta_s$ regressed on the kernel dose, \\tabref{tab:refit} its coefficient sensitivity---with the result that the counted roads account for $\\lesssim0.07\\,\\mu$g\\,m$^{-3}$ of a $\\delta_s$ of $0.17$--$0.81$ and the surface-layer inputs $(u_*,L)$, not the coefficients, carry the misfit. What \\texttt{traffic\\_layer()} in \\repofile{hh_model.py} still waits on is the connector-side half, $H_{\\mathrm{conn},t}$, which no counter observes (\\secref{sec:next}{\\S9 Pending Data}: GPA R002587 gate counts, NPMRDS truck speeds); until it arrives the layer is fitted on the counted roads and \\stmtref{S4} is open on identification, not on data.'
assert t.count(OLD) == 1, f"p.24 sentence not found once ({t.count(OLD)})"
for lab in ("\\label{tab:tadawin}", "\\label{tab:bridge}", "\\label{tab:refit}"): assert lab in t, f"missing {lab}"
t = t.replace(OLD, NEW, 1)
L = t.split("\n"); k = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100p"))
L.insert(k + 1, "% v7.100q (2026-10-14, chat v1.0.22): p.24 traffic-layer sentence updated -- counted-road half of H arrived (Drakewell 10-09) and driven (tab:bridge, tab:refit); connector-side half H_conn still pending; S4 open on identification.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100p {h0} -> v7.100q {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; p.24 sentence replaced")
