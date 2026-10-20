## READING_NOTES GG -- 2026-10-20 (CEAR v1.0.32, turn 9) -- Kait's three resources, and what each can and cannot supply

Public Environmental Data Partners mirror of EJScreen (pedp-ejscreen.azurewebsites.net). The page states it is an unofficial copy hosted after
the federal site; it serves the EJScreen indicators (environmental burden and demographic percentiles) with the usual map tool [fetched 2026-10-20].
Use: block-group percentiles for diesel PM, traffic proximity and PM2.5 for Chatham County as the --indicator input of hh_holc_routes.py; the
caveat is that the mirror's vintage (2024 release) must be printed with the result.
EPA 19 January 2021 snapshot, Download EJSCREEN Data: "Expert/advanced users can download raw data files that include the full EJSCREEN
dataset as a geodatabase or comma separated values (CSV)"; documentation and files at ftp://newftp.epa.gov/EJSCREEN/ [fetched 2026-10-20]. The
FTP host is the 2021 snapshot's pointer and may not resolve; the mirror is the live source, the snapshot is the provenance record.
Mapping Inequality (dsl.richmond.edu/panorama/redlining). The data page did not fetch from here (site blocked the agent); the Savannah 1937
HOLC polygons with grades A-D are downloadable from the site's data section as GeoJSON or shapefile; TL downloads it into met\ and records
the path in the inventory before hh_holc_routes.py reads it (index before mirroring).

Reading that frames the test (already in literature/): Mohai & Saha 2015, 'Which came first, people or pollution' -- the HOLC grade is fixed
in 1937, the terminal and the connector roads came after, so grade -> route proximity is a disparate-siting test; Lane et al. 2022 (have)
is the national result that D-graded tracts show higher present-day NO2 and PM2.5; Rowangould 2013 (wish list) gives the 300 m near-road band.

The graph and radius could not run on the new PDFs this turn either: hh_pdf2txt crashed on a cp1252 console (U+2011 in a filename) before
reaching literature\; patch_pdf2txt_utf8 fixes the console encoding and the cmd block reruns it on the four files only.
