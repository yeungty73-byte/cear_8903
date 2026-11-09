## METHOD_NOTES add FO -- 2026-10-19 16:40 CDT (17:40 EDT) (CEAR v1.0.31)  [private]
### AccessAIS, third screenshot (VQA) -- FN's plan is superseded
Panel: one AOI of 852 sq mi, 1/1/2020-12/31/2025, 15.28 GB, '2GB exceeded', one active order per address; AOI drawn over the Savannah
reach (Savannah NWR to Wassaw Sound, Bloomingdale to Tybee). 15.28 GB / 6 = 2.55 GB per calendar year, so the per-year slider of FN also
exceeds the cap; FN's density guess (2-4 GB for six years) was low by a factor of four to eight -- the reach is a shipping channel, and
the bight average does not apply. AccessAIS help (coast.noaa.gov/data/marinecadastre/ais/accessais-help.pdf): orders cannot exceed 2 GB,
one order per user at a time, 14 days or five downloads per order, 'for larger orders ... our bulk download page'. Note the qa server
(qa.coast.noaa.gov/accessais) advertises 6 GB or 300 million records; the production tool TL is on enforces 2 GB.
### Three routes, indexed before mirrored (directive 21)
R-A AccessAIS by half-year: about 12 sequential orders, each under 2 GB if traffic is even within year (2.55/2 = 1.28 GB); manual, but
    the clip is done server-side. Cost: TL's attention 12 times over 12 x (processing + download) windows.
R-B Bulk daily national files, coast.noaa.gov/htdata/CMSP/AISDataHandler/<year>/ : CSV.zst daily since 2015; 2025 = 365 files, 81.5 GB
    compressed (326 GB raw), 2024 = 366 files, 83.7 GB (335 GB raw); 2026 to June 30 = 181 files, 41.1 GB (hub.marinecadastre.gov/pages/
    vesseltraffic). Six years ~ 500 GB compressed streamed; the frame keeps ~3 per cent (15.28 GB raw by the panel). One file on disk at
    a time, aggregated to hour x vessel class and deleted, so the 5-10 GB budget holds. Wall time is the download: at 50 Mbit/s about
    22 hours per year, so R-B runs through hh_autopush.py (directive 24) per year, 2024 and 2025 first.
R-C Annual transit counts, 100 m cells: ais-transit-count-<year>.tif on the Azure blob (catalog.data.gov AIS Vessel Transit Counts
    2024); windowed read of the frame only, six files, a few MB. Annual by construction -- admissible as a spatial covariate (where the
    traffic is) and inadmissible for the daily link (tab:aggaudit), so it feeds the heavy-dose and vessel-SO2 placement contrasts, not
    the opening-window fits. 2024-2025 GeoParquet daily points and monthly tracks also exist (github.com/ocm-marinecadastre/ais-vessel-
    traffic); Parquet column projection would cut R-B's stream for those two years and is the first upgrade once R-B's index exists.
Decision rule (fixed now): run R-C for 2020-2025 first; then R-B for 2024 and 2025; R-A only if R-B's listing is unreachable from TL's
network. hh_ais_bulk.py v0.1 implements index / transit / clip, prints the plan and byte budget without --go, selftest passes (frame
filter exact on 4,000 synthetic points, 5 classes x 24 hours, listing parser, class map; no network touched).
Assumptions beside the method: A1 the frame is the frame (-81.25, 32.25 to -80.55, 31.85); A2 vessel class from VesselType codes
(cargo 70-79, tanker 80-89, tug/tow 31/32/52, passenger 60-69); A3 'moving' = SOG >= 0.5 kn, hotelling below. Checks: the hourly
point totals per class against the R-C annual cell sums over the same frame (ratio should be stable across years; a jump flags a
receiver outage); vessels per hour against tab:vesselso2's call counts for overlapping days. Action if violated: the day is flagged and
excluded from the opening-window joins, not imputed.
### Opening windows, three runs on POC 3 valid=Y (TL run 16:15-16:17 EDT, autopush open_poc3_w5 / _w5g / _raw)
Window 2023-07-26 at 1002: REFRACTORY under Duval 0108 control (n 565, Pr_c_pos 0.949, Pr_b_neg 0.985), REFRACTORY under Glynn 0006
(n 566, 0.841, 0.952), SPIKE-REFRACTORY raw (n 614, 0.963, 1.000). Verdict on sign is stable across the regional-control choice; the
horizon is not: tau_mode 365 (share 0.88) under Duval and raw, 14 (share 0.46) under Glynn. So the TeX line may state the sign and must
not state the horizon. Window 2022-08-31: unresolved in all three (Pr_c_pos 0.001-0.022). 2016-05-27 and 2026-07-15: TOO-THIN (n 0 after
the POC 3 filter; raw 2026 has n 410 but still TOO-THIN by rule). The W5 join covered 1,314 of 2,989 days with Duval and 1,119 with
Glynn; the fits are on the joined days only, which is a selection the TeX must carry beside the result (same device as tab:model).
### GPA vs Georgia EPD
The reply TL mentions is not among this turn's attachments, so nothing is processed. From the sender names TL quotes, an environmental-
division reply (EPD, air branch) answers the AQS/SO2 line of DATA_REQUESTS.md, not the Ports Authority's R002587/R002588 vessel and gate
items; the two clocks are separate. Action: attach the .eml (or drop it in cs8903_cear\datarequesteml\) and it is logged under its own
line with its own 30-day clock next turn.
### Palettes (open item from the earlier turn)
The memory-totem palette work (VQA-sampled six-colour sets for truckers and for HH for EJ residents) is still queued; no image was
sampled this turn. It needs the source images in the sandbox; the rule from that turn stands: small but significant colours chosen by
VQA, not k-means dominants.
