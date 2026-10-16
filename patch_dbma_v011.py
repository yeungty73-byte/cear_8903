#!/usr/bin/env python
"""patch_dbma_v011.py -- hh_dbma_exposure.py v0.1 -> v0.1.1: the q grid gains q = 0 (a fixed traffic coefficient is a candidate, so the
random-walk penalty no longer favours M0 by construction) and --p0 sets the prior variance of the coefficients (default 10; the Ockham
penalty of a vague prior is the Lindley effect, so the run is repeated at --p0 1 as the contrast). Outputs carry _p0{P0}. Idempotent."""
P = "hh_dbma_exposure.py"; s = open(P, encoding="utf-8").read()
E = [("hh_dbma_exposure.py v0.1 (2026-10-16", "hh_dbma_exposure.py v0.1.1 (2026-10-16"),
     ("import sys, glob, os, argparse, numpy as np, pandas as pd", "import sys, glob, os, argparse, numpy as np, pandas as pd\nP0 = 10.0"),
     ("P = np.eye(p) * 10.0", "P = np.eye(p) * P0"),
     ("grid_q=(1e-5, 1e-4, 1e-3, 1e-2)", "grid_q=(0.0, 1e-5, 1e-4, 1e-3, 1e-2)"),
     ('pd.DataFrame(P, columns=list(CANDS), index=d.index).to_csv(f"met/hh_dbma_probs_{tag}_v1.csv")', 'pd.DataFrame(P, columns=list(CANDS), index=d.index).to_csv(f"met/hh_dbma_probs_{tag}_p0{P0:g}_v1.csv")'),
     ('V.to_csv("met/hh_dbma_exposure_v1.csv", index=False)', 'V.to_csv(f"met/hh_dbma_exposure_p0{P0:g}_v1.csv", index=False); print("prior variance P0:", P0)'),
     ('ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()', 'ap.add_argument("--selftest", action="store_true"); ap.add_argument("--p0", type=float, default=10.0); a = ap.parse_args(); P0 = a.p0')]
if "v0.1.1 (2026-10-16" in s: print("already v0.1.1")
else:
    for o, n in E:
        c = s.count(o)
        if c != 1: raise SystemExit("anchor %r found %d times -- nothing written" % (o[:60], c))
        s = s.replace(o, n)
    open(P, "w", encoding="utf-8").write(s); print("hh_dbma_exposure.py -> v0.1.1 (7 edits)")
