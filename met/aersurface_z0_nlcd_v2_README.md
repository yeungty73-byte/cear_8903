# aersurface_z0_nlcd_v2.csv — provenance (2026-10-08, supersedes v1)

v1 derived the four Developed classes by the Guide's §2.4.1.3 mixture rule because Table 6-6 had not come through the PDF text layer. The OCR'd copy of EPA-454/B-20-008 supplied Table 6-6 (pp. 6-11–6-12) directly; v2 carries those values verbatim, including the airport / non-airport split that the Guide applies to Developed, Pasture/Hay and Cultivated Crops.

Why the split matters here: KSAV is an airport tower, so the sector roughness that drives u* and L in hh_dispersion.py's met bridge takes the *airport* rows for Developed cells within 1 km of the anemometer (the Guide's FREQ_SECT ... AP / VARYAP logic), whereas the receptor-side z0 for the nine SAGIS polygons takes the *non-airport* rows. v1 overstated Developed roughness by factors of 1.1 (High Intensity) to 2.2 (Low Intensity) against Table 6-6; nothing downstream was run with v1, so no result changes.

Columns: nlcd_class (NLCD 2001–2016 = Annual NLCD codes), name, sector_type ∈ {any, airport, non-airport}, seasonal z0 in metres for the five AERSURFACE seasons (1 late autumn / winter no snow; 2 winter with snow; 3 spring; 4 midsummer; 5 autumn; Savannah uses 1, 3, 4, 5), source. Arid variants omitted (non-arid climate). ZORAD aggregation (inverse-distance-weighted geometric mean within 1 km by 30° sector) is unchanged.
