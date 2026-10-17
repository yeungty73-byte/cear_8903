#!/usr/bin/env python
"""patch_weight_v021.py (2026-10-16, CEAR v1.0.27): hh_linesource_weight.py v0.2 -> v0.2.1. Adds --sigthfile: when the hourly table has no
sigma_theta column, the KSAV one-minute summary met/ksav_1min_hourly_v1.csv (hour, n_valid, ws_scalar, ws_vector, sigma_theta; hh_figures_v3
fig_sigma reads the same file) is joined on the hour, so sigma_v = U * sigma_theta replaces the 0.5 m/s floor wherever n_valid >= 30.
Hours without a value keep the floor and are counted in the stdout line. Idempotent."""
F = "hh_linesource_weight.py"
raw = open(F, "rb").read(); crlf = b"\r\n" in raw; s = raw.replace(b"\r\n", b"\n").decode("utf-8"); s0 = s
if "--sigthfile" not in s:
    s = s.replace('    sth = pd.to_numeric(h[a.sigthcol], errors="coerce") if a.sigthcol and a.sigthcol in h else pd.Series(np.nan, index=h.index)\n',
                  '    sth = pd.to_numeric(h[a.sigthcol], errors="coerce") if a.sigthcol and a.sigthcol in h else pd.Series(np.nan, index=h.index)\n'
                  '    if sth.isna().all() and a.sigthfile and os.path.exists(a.sigthfile) and tcol:\n'
                  '        k = pd.read_csv(a.sigthfile); k["hour"] = pd.to_datetime(k["hour"], utc=True); k = k[pd.to_numeric(k.get("n_valid", 60), errors="coerce").fillna(0) >= 30]\n'
                  '        sth = pd.Series(pd.to_datetime(h[tcol], utc=True).map(k.set_index("hour")["sigma_theta"]).values, index=h.index); print("sigma_theta joined from", a.sigthfile, ": %d of %d hours" % (int(sth.notna().sum()), len(sth)), flush=True)\n')
    s = s.replace('"sigma_theta column:", a.sigthcol if a.sigthcol in h else "none (sigma_v floor 0.5)"', '"sigma_theta:", (a.sigthcol if a.sigthcol in h else ("joined from " + a.sigthfile if sth.notna().any() else "none (sigma_v floor 0.5)"))')
    s = s.replace('ap.add_argument("--sigthcol", default="sigma_theta");', 'ap.add_argument("--sigthcol", default="sigma_theta"); ap.add_argument("--sigthfile", default="met/ksav_1min_hourly_v1.csv");')
    s = s.replace("hh_linesource_weight.py v0.2 (", "hh_linesource_weight.py v0.2.1 (--sigthfile; ")
    ok = all(k in s for k in ("--sigthfile", "sigma_theta joined from", "v0.2.1"))
    open(F, "wb").write((s.replace("\n", "\r\n") if crlf else s).encode("utf-8")); print("hh_linesource_weight.py -> v0.2.1", "complete" if ok else "INCOMPLETE")
else: print("already v0.2.1")
