# tools/build_v747.py -- scripted rebuild of hh_preliminary_analysis.tex from v7.46 to v7.47 (CEAR, 2026-10-08).
# Every edit is an exact-once string replacement, asserted; the script refuses to write if any anchor is absent or
# duplicated. Usage: python tools/build_v747.py hh_preliminary_analysis.tex   (writes the same path, keeps a .v746.bak)
import sys, re, shutil
src = sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex"
t = open(src, encoding="utf-8").read(); orig = t
def rep(old, new, label):
    global t
    n = t.count(old); assert n == 1, f"{label}: anchor found {n} times"
    t = t.replace(old, new)
# 1 version, commit, change log
rep("data cut 2026-10-01 \\(\\cdot\\) prelim v7.46", "data cut 2026-10-01 \\(\\cdot\\) prelim v7.47", "title version")
rep("\\gitcommit{917f6fc8d2c466bef7b4800e57a7c22b48c3b933}", "\\gitcommit{2ece33899d65674b759f4806e58f082e4aaceca5}", "commit")
rep("% v7.46: derivation title bar", "% v7.47: traffic layer now carries the RLINE-form kernel tools/hh_dispersion.py v0.1 and polygon receptors; tab:pending gains the Drakewell vendor path (Exh. H) and the collector retirement; L&A located inside the Woodville polygon; weekday/weekend and L&A sector baseline cited from met/. Build: python tools/build_v747.py hh_preliminary_analysis.tex\n% v7.46: derivation title bar", "changelog")
# 2 traffic layer paragraph
rep("Inputs are the \\secref{sec:next}{\\S9} requests; code will be inserted into \\repofile{hh_model.py} as \\texttt{traffic\\_layer()} when they do.\\par}",
    "The source--receptor coefficient is no longer only the empirical lookup: \\repofile{tools/hh_dispersion.py} (v0.1) implements the RLINE line-source form \\cite{snyder2013}, a numerical sum of ground-level Gaussian point sources with the near-surface $\\sigma_z,\\sigma_y$ curves and meander weighting of that model, driven by KSAV through a Golder class-to-$L$ bridge until an AERMET surface file exists; it reproduces Calder's infinite-line limit to within 1\\% and holds back the Horst--Venkatram closed form \\cite{venkatram2006}, whose error grows for the near-parallel winds common on the I-516 and SR~21 axes. Receptors are the nine SAGIS neighbourhood polygons rather than three points (\\repofile{met/receptor_polygon_geometry_v1.csv}; all nine lie within a 32$^\\circ$ arc of the terminal at 3.6--8.3~km), and surface roughness enters by 30$^\\circ$ upwind sector from \\repofile{met/aersurface_z0_nlcd_v1.csv}, the AERSURFACE lookup \\cite{aersurface2020}. Inputs are the \\secref{sec:next}{\\S9} requests; the kernel is wired into \\repofile{hh_model.py} as \\texttt{traffic\\_layer()} when $H_{r,t}$ arrives.\\par}", "traffic layer")
# 3 state of the GDOT request
rep("(\\repofile{DATA_REQUESTS.md}, Exhibit~E). The consequences for the traffic layer follow.",
    "(\\repofile{DATA_REQUESTS.md}, Exhibit~E). On 2026-10-07 OTD confirmed in writing that no API or alternative access exists (Exhibit~F), and the TADA vendor, Drakewell (R.~Oakley), opened an internal and a GDOT request for a bulk extract of the 18 live stations in \\repofile{tada_request_spec_v1.csv} (about 431{,}000 station-hours from 2024-01-01; Exhibit~H). A bounded export collector was run on 2026-10-07, met a reCAPTCHA block on one station, and was retired the next day (\\repofile{tada_raw_audit_v1.md}); no automated pull is made while the vendor path is open. The consequences for the traffic layer follow.", "state of GDOT")
# 4 pending table
rep("\\takeaway{Five requests; two still on the three-business-day clock (R002587, GA EPD, due 2026-10-07), GDOT answered in substance and GPA R002588 on a dated timeline; \\stmtref{S4} and \\stmtref{S6} hinge on the first two.}",
    "\\takeaway{Six requests; two still on the three-business-day clock (R002587, GA EPD, due 2026-10-07), GDOT answered in substance, the TADA vendor pursuing a bulk extract, and GPA R002588 on a dated timeline; \\stmtref{S4} and \\stmtref{S6} hinge on the first two.}", "pending takeaway")
rep("so the connector-side dose must come from GPA gate counts or NPMRDS & answered 10-06; export running\\\\",
    "so the connector-side dose must come from GPA gate counts or NPMRDS & answered 10-06; no API (Exh.~F, 10-07); vendor path below\\\\\nDrakewell (R.~Oakley, TADA vendor) & bulk extract or read-only API for the 18 live stations, 2024-01-01--present, with station coordinates (\\repofile{tada_request_spec_v1.csv}) & \\stmtref{S4}; traffic layer; WIM weight at 5 sites & vendor goodwill; opened 10-07 (Exh.~H), reply expected 10-08\\\\", "pending rows")
# 5 reader table meteorologist cell
rep("land-cover roughness deferred for want of NLCD tiles; AERMOD once $H_{r,t}$ exists \\cite{cimorelli2005}",
    "land-cover roughness by sector from the AERSURFACE lookup \\cite{aersurface2020} once the NLCD clip is in; the RLINE-form kernel \\repofile{tools/hh_dispersion.py} runs once $H_{r,t}$ exists \\cite{snyder2013,cimorelli2005}", "reader table")
# 6 codes table L&A row
rep("L\\&A & Savannah L\\&A & the EPA AQS reference monitor (Lathrop \\& Augusta) used for calibration\\\\",
    "L\\&A & Savannah L\\&A & the EPA AQS reference monitor (Lathrop \\& Augusta, 32.090779, $-$81.130222) used for calibration; it sits inside the Woodville polygon, 0.8~km west of the Hudson Hill sensor\\\\", "codes L&A")
# 7 pending-data prose: weekday/weekend and L&A sector baseline
rep("Land-cover roughness as a covariate in $f_s$ needs NLCD tiles that are not in the repository and is deferred \\cite{stull1988,arya1999}.",
    "Land-cover roughness as a covariate in $f_s$ needs NLCD tiles that are not in the repository and is deferred \\cite{stull1988,arya1999}. Two reference-side descriptives were added on 2026-10-08 and change no status: the TEMPO NO$_2$ column over Hudson Hill and Woodville is 28\\% lower on weekends than weekdays (Ogeecheeton 20\\%, Tybee 7\\%) while PM$_{2.5}$ moves by under 1~$\\mu$g\\,m$^{-3}$ (\\repofile{met/hh_weekday_weekend_v1.csv}), the weekly traffic cycle a near-road framing predicts \\cite{karner2010}; and at L\\&A, a FRM/FEM monitor inside the cluster, the daily PM$_{2.5}$ anomaly in the summers of 2022--2025 rises by $3.3\\pm0.9$~$\\mu$g\\,m$^{-3}$ per unit share of hours with wind from the terminal sector (\\repofile{met/la_sector_increment_by_summer_v1.csv}); the post-opening contrast at L\\&A is unidentified on the 17 reference days in hand and is what the GA EPD request would supply.", "pending prose")
# 8 bibliography
rep("\\bibitem{karner2010}",
    "\\bibitem{snyder2013} M. G. Snyder, A. Venkatram, D. K. Heist, S. G. Perry, W. B. Petersen, and V. Isakov, ``RLINE: a line source dispersion model for near-surface releases,'' \\emph{Atmos. Environ.}, vol.~77, pp.~748--756, 2013.\n\\bibitem{venkatram2006} A. Venkatram and T. W. Horst, ``Approximating dispersion from a finite line source,'' \\emph{Atmos. Environ.}, vol.~40, no.~13, pp.~2401--2408, 2006.\n\\bibitem{aersurface2020} U.S. Environmental Protection Agency, \\emph{User's Guide for AERSURFACE Tool}, EPA-454/B-20-008, Office of Air Quality Planning and Standards, Research Triangle Park, NC, Feb.\\ 2020.\n\\bibitem{karner2010}", "bib")
# checks
assert t.count("{") == t.count("}"), "brace imbalance"
for env in ("table*", "table", "tabular", "derivation", "measurebox", "tcolorbox"):
    assert t.count("\\begin{"+env+"}") == t.count("\\end{"+env+"}"), env
keys = set(re.findall(r"\\bibitem\{([^}]+)\}", t)); cites = set(k.strip() for c in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", t) for k in c.split(","))
assert cites <= keys, f"uncited keys missing: {cites-keys}"
assert len(keys) == len(re.findall(r"\\bibitem\{", t)), "duplicate bibitem"
shutil.copy(src, src.replace(".tex", ".v746.bak.tex")); open(src, "w", encoding="utf-8").write(t)
print(f"v7.47 written: {len(orig)} -> {len(t)} chars; bibitems {len(keys)}; cites resolved {len(cites)}")
