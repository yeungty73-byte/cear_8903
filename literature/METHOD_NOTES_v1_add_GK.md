## METHOD_NOTES GK -- 2026-10-20 (CEAR v1.0.32, turn 14) -- Z4 between-point speed filter, B1 static-MMSI exclusion, reading pipeline for addendum b

Z4 (hh_ais_bulk_v02 v0.2.2, queued): drop a position whose Euclidean speed from the previous position of the same MMSI exceeds 54 kn;
print the removed share per file (expect < 0.1 per cent; a file above 1 per cent is flagged like a G1 day).
B1 addition: an MMSI whose lat/lon sd over the year is below 10 m is a fixed station or aid to navigation and leaves the hotel count; the
list goes to the QA file. Z3 check: mean and sd of SOG by zone printed in the zone pass; terminal low on both.
Reading pipeline for the sixteen addendum-b PDFs: pdf2txt writes text_lit\repo\literature\<slug>.txt (hyphens -> spaces), graph and radius
on each with seeds from READING GJ; the text and radius files are pushed, the binaries are not. hh_cloudconvert_ocr.py (local) is the
default OCR route; the CloudConvert connector is the fallback for a file the local OCR cannot open.
Event script hh_ais_event_dc.py (turn 13) awaits the hourly PM file name.
