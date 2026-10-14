r"""patch_v7100i.py -- 2026-10-13 CEAR v1.0.20: hh_preliminary_analysis.tex v7.100h rev 7 -> v7.100i. References only.
Two sources read tonight (READING_NOTES U, W) are new to the TeX and get bibitems before any sentence cites them:
  stull2015    -- the edition on the shelf is Practical Meteorology (2015), not the 1988 boundary-layer text the key stull1988 names.
  mensink2021  -- Air Pollution Modeling and its Application XXVII (2021); the chapters read are cited by their authors and chapter DOIs.
Each is inserted on the line after an existing \bibitem (stull1988, mensink2022), located by line start, so the entries sit beside their
kin. Content anchors only; refuses a file that already has either key. One changelog line under the last v7.100h line.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert "\\bibitem{stull2015}" not in t and "\\bibitem{mensink2021}" not in t, "keys already present"
L = t.split("\n")
NEW = {
 "\\bibitem{stull1988}": "\\bibitem{stull2015} R. Stull, \\emph{Practical Meteorology: An Algebra-based Survey of Atmospheric Science}. Vancouver: Univ. of British Columbia, 2015 (CC BY-NC-SA 4.0); ch.~18 boundary layer (surface-layer profiles, $\\sigma_v$, $\\sigma_w$), ch.~19 pollutant dispersion (Taylor spread, plume rise eqs.~19.16 and 19.19, Gaussian footprint for PG classes C--F, convective scaling for A--B).",
 "\\bibitem{mensink2022}": "\\bibitem{mensink2021} C. Mensink and V. Matthias, Eds., \\emph{Air Pollution Modeling and its Application XXVII}. Berlin: Springer, 2021. Chapters cited: D. Toscano, B. Mele, and F. Murena, ``A CFD model to assess the impact of cruise ship emissions in the Port of Naples,'' doi:10.1007/978-3-662-63760-9\\_44; B. Heinold et al., ``High-resolution air-quality modeling in urban areas,'' doi:10.1007/978-3-662-63760-9\\_39; R. Cesari et al., ``Influence of biogenic emissions on ozone in a Mediterranean city,'' doi:10.1007/978-3-662-63760-9\\_43; M. Haeger-Eugensson et al., three dispersion models on one input for four urban densities, doi:10.1007/978-3-662-63760-9\\_37.",
}
for key, line in NEW.items():
    idx = [i for i, l in enumerate(L) if l.startswith(key)]
    assert len(idx) == 1, f"{key} found {len(idx)} times"
    L.insert(idx[0] + 1, line)
k = max(j for j, l in enumerate(L) if l.lstrip().startswith("% v7.100h"))
L.insert(k + 1, "% v7.100i: bibitems stull2015 and mensink2021 (chapter authors and DOIs) added beside stull1988 and mensink2022; no body change.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"{h0} -> v7.100i {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; 2 bibitems, 1 changelog line")
