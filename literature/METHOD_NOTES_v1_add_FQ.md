## METHOD_NOTES add FQ -- 2026-10-19 17:30 CDT (18:30 EDT) (CEAR v1.0.31)  [private]
### Disk: C 32 GB with Windows, E 22 GB -- is R-B feasible locally, or only natively, or only as online learning?
The clip is already an online algorithm. One daily national file is about 230 MB compressed (83.7 GB over 366 days for 2024; the Hub
summary of 2026-09-18 gives 326 GB uncompressed for 2025, i.e. 0.9 GB per day raw); zstd is decoded as a stream into pandas chunks, so
the raw day never touches the disk, only the 230 MB .zst does, and it is deleted when the day's hour x class rows are appended. Peak disk
is therefore one compressed day plus the growing hourly table (a few MB per year). E: with 22 GB is the right drive (--tmp E:\ais_tmp,
v0.1.2), and rule I3 stops the run cleanly if free space falls under 3 GB. The sandbox cannot do it: it has no outbound network, so
'natively' means the index, the parsers and the selftests here, and the bytes on TL's machine through hh_autopush. Wall time is the
download, not the disk: about 22 hours per year at 50 Mbit/s, which is why the run is per year, 2024 first, 2025 second.
### 2025 listing
Both coast.noaa.gov/htdata/CMSP/AISDataHandler/2025/ and .../2025/index.html returned 404 on 2026-10-19, while 2020-2024 list normally;
the Hub table of the same date shows 2025 as 365 CSV.zst files, 81.5 GB, so the files exist and only the directory page is absent or
moved. Rule I1: synthesise the 365 names from the fixed pattern AIS_2025_MM_DD.csv.zst, mark them listed=False, HEAD-check each before
download, and record misses in met\ais_bulk_missing_v1.csv rather than fail. If every HEAD misses, the 2025 path has moved and the Hub
'See File List' link is read by hand next turn.
### Transit-count frames 2020-2025 (VQA of the six clipped rasters, log-stretched)
Every year shows the same skeleton: the ship channel as one continuous bright line from the Garden City terminals down the Savannah
River, past the Fort Pulaski bend, to the Tybee Roads entrance, where it opens into a fan of offshore approach tracks toward the
south-east; a hot spot near the lower right where the approach tracks converge (the pilot boarding and anchorage ground off the sea buoy);
faint curved streaks across the whole right third from coastwise traffic that never enters the river; and thin western tracks that are
the Intracoastal Waterway and the Wilmington and Ogeechee reaches. The straight edge at upper right in 2021-2025 is the frame boundary
cutting a traffic lane, not a feature of the traffic. Year-to-year: the annual sums fall from 17.2 M transits (2021) to 14.4 M (2024),
the river line is unchanged in width, and the offshore fan thins; the loss is in the coastwise and approach traffic, not in the channel,
which is consistent with fewer but larger calls. These are descriptive statements about an annual raster (tab:aggaudit forbids more).
Rule T1 for the TeX figure: six panels, one shared log scale, river line and fan given the two complementary hues of hh_style, frame
edge drawn so that the cut lane is not read as a shipping lane; caption Object = the frame transit count, Comparison = 2021 against 2024,
Rule = annual rasters are placement covariates only, Status = descriptive, back-link to tab:aggaudit and fig:ladder.
### EPD files: location
The ingest failed twice on path, not on content; the two spreadsheets are not under CEAR_DBX\open_data\. Run block locates them with
dir /s /b before the ingest so the third attempt cannot miss.
