#!/usr/bin/env python
r"""patch_parity_v02.py -- hh_screen_parity v0.1 -> v0.2 (2026-10-17, CEAR v1.0.28)
Faults in TL's run, all mine: (1) PM2.5 daily: the value detector matched 'count' inside 'County Code' and screened
the county code (constant) -> zero variances -> ZeroDivisionError in kappa; (2) kappa for daily heavy counts is a ratio of
near-zero covariances at lags past L* (2-4 d), producing |kappa - 1| up to 10^3: R3 as written is ill-posed there;
(3) pandas-4 warning on sum(1).
v0.2 (rules appended in METHOD_NOTES DV, never edited in DU):
  R5 (amends R3): kappa_{ss'}(u) is evaluated only at lags u with rho_s(u) >= 0.2 AND rho_s'(u) >= 0.2; n_lags_valid
     is reported; no valid lag => R3 n/a.
  R6: share of non-positive values > 0.15 => censored-likelihood flag (Tobit / left-censored at the MDL), Gaussian
     and log-scale methods inadmissible for that series.
Idempotent; every anchor must occur exactly once."""
P = "hh_screen_parity.py"
E = [
 ('    value = value or pick([r"so2|pm2|pm25|volume|count|aadt|^value$|arithmetic mean|sample measurement|^conc"])',
  '    value = value or pick([r"^arithmetic mean$|^sample[ _]measurement$", r"^value$|^so2|^pm2|^pm25|^conc", r"volume|\\bcounts?\\b|aadt"])'),
 ('            r0 = c0 / math.sqrt(cxx0 * czz0) if c0 else np.nan\n            both = np.abs(np.r_[ks, kr] - 1); dev = np.nanmax(both) if np.isfinite(both).any() and abs(r0) >= 0.2 else np.nan',
  '            ok0 = bool(np.isfinite(cxx0) and np.isfinite(czz0) and cxx0 > 0 and czz0 > 0)\n            r0 = c0 / math.sqrt(cxx0 * czz0) if ok0 and c0 else np.nan\n            okl = [bool(ok0 and cc(u, x, x) / cxx0 >= 0.2 and cc(u, z, z) / czz0 >= 0.2) for u in range(1, U + 1)]\n            both = (np.abs(np.r_[[k for k, o in zip(ks, okl) if o], [k for k, o in zip(kr, okl) if o]] - 1) if any(okl) else np.array([np.nan]))\n            dev = np.nanmax(both) if np.isfinite(both).any() and np.isfinite(r0) and abs(r0) >= 0.2 else np.nan'),
 ('max_dev=dev, R3_nonsep=(bool(dev > 0.10) if np.isfinite(dev) else "n/a: |rho0|<0.2")))',
  'n_lags_valid=int(sum(okl)), max_dev=dev, R3_nonsep=(bool(dev > 0.10) if np.isfinite(dev) else "n/a (R5: |rho0|<0.2 or no lag with own rho>=0.2)")))'),
 ('                R1_log=bool(', '                R6_censored=bool(np.mean(y[np.isfinite(y)] <= 0) > 0.15), R1_log=bool('),
 ('.apply(pd.to_numeric, errors="coerce").sum(1)', '.apply(pd.to_numeric, errors="coerce").sum(axis=1)'),
 ('r"""hh_screen_parity.py v0.1', 'r"""hh_screen_parity.py v0.2 (patch_parity_v02: value detector, kappa guards R5, censor flag R6) -- v0.1'),
]
def apply(t):
    if "v0.2 (patch_parity_v02" in t: return t, "already v0.2"
    for a, b in E:
        n = t.count(a)
        if n != 1: raise SystemExit(f"anchor count {n} != 1: {a[:70]!r}")
        t = t.replace(a, b)
    return t, f"{len(E)} edits"
if __name__ == "__main__":
    raw = open(P, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, msg = apply(t); compile(t2, P, "exec")
    open(P, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8")); print(P, "->", msg)
