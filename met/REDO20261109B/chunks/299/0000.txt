## READING_NOTES add EU -- 2026-10-19 10:40 CDT (11:40 EDT) (CEAR v1.0.30, second session)  [private]
### NOAA documentation read in full (TL: 'make sure we are not digging into deprecated vessel and smoke datasets')
Sources: Marine Cadastre AIS FAQ, May 2026 (coast.noaa.gov/data/marinecadastre/ais/faq.pdf); Marine Cadastre Hub, Vessel Traffic page,
last updated 30 Sep 2026, point-data summary 18 Sep 2026; OSPO HMS page (format change notice of 19 July 2022); Liu et al. (2024),
'Is the smoke aloft? Caveats regarding the use of the Hazard Mapping System smoke product', Int. J. Wildland Fire 33(10); the
ocm-marinecadastre GitHub readme for 2024 tracks. Graph doc86a on the FAQ (seeds 'sentinel; AVIS; Class B; lag'): avis--digit 2.22,
antennas--land-based 2.62; the FAQ is a short text and the radial windows below are its substance.
### AIS -- not deprecated, but we are on the legacy packaging
Q-EU1 (Hub) "The data available in the table contains broadcast point data for U.S. coastal waters for calendar years 2009 through 2026";
"Data since 2015 are stored and distributed in comma-separated value (CSV) format, filtered to one minute, and formatted in Zstd-compressed,
daily files"; summary table: 2024 366 daily CSV.zst files, 2025 365, 2026 181 (January 1 to June 30), updated 18 September 2026.
Q-EU2 (Hub) "newly cleaned and analysis-ready 2024 AIS broadcast point data in GeoParquet format" on Azure, via the GitHub page; the
tracks readme: monthly GeoParquet, ZSTD, UTC, down-sampled to the minute, up to 1.78 GB per file, licence CC0.
Q-EU3 (FAQ p. 6) "Speed Over Ground sentinel value 102.3 indicates that SOG data are not available"; "Course Over Ground sentinel value
360.0 ... should be ignored".
Q-EU4 (FAQ p. 5) "above 999 are 4-digit AVIS service types"; "From 2015 through 2017, 4-digit AVIS codes were used directly"; "From 2018
through 2023 these codes were mapped to the best fit NMEA vessel type"; from 2024 AVID replaces AVIS and corrects 10 to 15 per cent of records.
Q-EU5 (FAQ p. 3) "Class B data are included, and the class designation is provided for each record after 2017"; "Many smaller vessels are
exempt from AIS carriage requirements"; anomalous propagation places signals beyond antenna range.
Q-EU6 (FAQ p. 7) delivery lag "approximately 145 to 165 days"; new data every 90 days; transit-count grids at 100 m; the Vessel Track
product's end time near a destination is the arrival estimate.
### HMS smoke -- one format change we were about to fall into
Q-EU7 (OSPO) upgrades "will take effect on 19 July 2022 ... changes to filename convention and data content"; smoke shapefile name
unchanged, "Density ... From: [5, 16, 21] ... To: [light, medium, heavy]"; historical records "will be regenerated"; the HMS2 test path
replaced the HMS path on that date.
Q-EU8 (Liu et al. 2024) "Starting from 2008, HMS smoke plumes are categorically labelled as 5, 16 and 27, which approximately correspond to
PM2.5 equivalents ... 5 [0-10] (light), 16 [10-21] (medium) and 27 [21-32] (heavy)"; "an update ... in 2022 removed this connection ...
opting for the text labels"; "large overestimates in HMS-derived smoke days and trends if we include light smoke plumes"; density
information lost for almost all 2009 polygons.
### Consequences (METHOD_NOTES FI)
AIS: switch the puller to the daily CSV.zst files once their URL is found (probe), extend to 2026-06-30, drop SOG 102.3 and COG 360, admit
the AVIS 4-digit cargo and tanker codes for 2015-2017, and take the cleaned 2024 GeoParquet when a Parquet reader is in the environment.
HMS: map numeric densities (patch_smokedays_v011), keep the Medium-or-Heavy rule, which Liu et al. support, and expect pre-2022 files from
mirrors to carry numbers.
