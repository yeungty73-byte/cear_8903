## METHOD_NOTES add FM -- 2026-10-19 14:50 CDT (15:50 EDT) (CEAR v1.0.30, second session)  [private]
### AccessAIS screenshot, read (VQA)
The AOI dialog asks for Top left (Lon, Lat) and Bottom right (Lon, Lat). TL entered Top left -81.25, 31.85 and Bottom right -80.55, 32.25.
On a map 'top left' is the north-west corner, so its latitude must be the larger one: Top left should be (-81.25, 32.25) and Bottom right
(-80.55, 31.85). With the latitudes swapped the rectangle has negative height, which is what the tool refuses; the two orange outlines on
the longitude boxes are its invalid-extent marks, and CREATE stays inert until the extent is well formed. The time slider runs 1/1/2020 to
12/31/2025: AccessAIS hosts the last five years (FAQ, EU), so 2026 is absent from the tool even though the bulk daily files reach 30 June
2026. The format is longitude then latitude, as TL wrote.
### Greedy hoarding 2020-2025: yes, by year
The box is about 0.4 x 0.7 degrees; January 2023 held 7,159 vessel-days of cargo and tanker alone, so a six-year clip of all vessel types
will exceed the 2 GB request limit. Plan (directive 21): six requests, one per calendar year 2020-2025, same AOI, all vessel types (the
tool's type filter, if present, is applied as cargo plus tanker only if the yearly file would otherwise exceed 2 GB); files saved as
open_data\ais\accessais_savannah_YYYY.zip. 2020-2022 give three pre-years for the TADA-era analyses and the 2022 JDP extension window;
2024-2025 give the receptor period; 2026 H1 comes from the bulk daily CSV.zst once its file-list link is in hand. hh_ais_pull v0.3 --local
reads each clip through reduce() with the sentinel and type rules A5-A7.
### Control pull succeeded (TL 14:10 CDT)
112,768 daily rows from Glynn, Duval and Charleston 2021-2024. Overlap with 1002's 24-HR BLK AVG days: Duval 12-031-0108 1313, Duval
12-031-0098 1274, Glynn 13-127-0006 1118, Charleston 45-019-0020 991. By the rule, the control is Duval 0108 (Jacksonville); Glynn 0006 is
the nearer site (Brunswick, about 110 km south) and runs as the second control. Both are reported; the verdict needs both to agree.
### valid filter miss
'--filter valid=True' matched 0 rows: the column is stored in another form (1/0, 'TRUE', 'Y', or empty). The run block prints its value
counts; the W6 per-POC runs repeat with the matching value.
### Run order now
W6 per POC on d_1999_2026_88101.csv (POC 3 spans the windows; POC 1 from 2023-03; POC 23 to 2023-07) -> W5 with Duval 0108, then Glynn 0006
-> W4 smoke days out. Verdict stands only through all three.
