## METHOD_NOTES add FT -- 2026-10-19 19:05 CDT (20:05 EDT) (CEAR v1.0.31)  [private]
### EPD outputs pushed from the attached spreadsheets
where /r over the whole profile found no Savannah-L-A*.xls*, so the two files are not on the machine under those names (a Dropbox
selective-sync placeholder or a rename). The three derived tables were therefore built here from the copies attached to the chat and are
pushed as met\epd_1002_poc3_daily_flags_v1.csv (243 rows, qualifier counts per day), met\epd_1002_poc1_frm_daily_v1.csv (181 rows) and
met\epd_1002_poc3_daily_2026_v1.csv (292 rows: 243 valid=Y plus 49 valid=R from the raw report). hh_epd_ingest.py stays the method of
record for when the files are on disk; nothing in the tables depends on the path.
### AIS 2024 clip: the listing is stale
met\ais_bulk_index_v1.csv (231 KB) carries 2024 rows with relative hrefs AIS_2024_01_01.zip under /2024/, and that URL is 404 on HEAD, so
the 2024 index page lists files the server no longer serves at that path. Another session's clip of January 2023 (ais_savannah_hourly_v1,
ais_savannah_vesselday_v1: 734 hours, 7,159 vessel-days, zones GCT, MID, LOWER, ANCH, hotelling as 'still') shows the 2023 path works.
Rule: clip 2023 and 2025 first (2025 by HEAD-checked synthesis per v0.1.2); 2024 waits for the Hub's GeoParquet path, which is the
documented 2024-2025 product. No blind retry.
### Flickr
hh_flickr_pull.py v0.1: API-keyed, licence-filtered (CC and public domain only), index before pull (directive 21), credits written per
file. Five fixed query sets: festivals, film (Forrest Gump bench, Chippewa Square), haunted (Bonaventure, Sorrel-Weed), Westside
(Hudson Hill, West Savannah, Woodville, Garden City terminal), truckers (truck stops, drayage, Jimmy DeLoach). The crawl runs on TL's
machine with FLICKR_KEY set; the sandbox has no outbound fetch. On 'do we glorify the 60s': the frames are indexed by what they hold --
the 1960 Broughton frame is kept as the boycott's street (FS); festival and film frames are indexed for the truckers' and visitors'
palettes, not the residents'. Rule FP1: a frame enters a constituency's palette only with a one-line reason in CREDITS.md.
