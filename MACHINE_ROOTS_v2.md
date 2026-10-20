# MACHINE_ROOTS_v2.md -- five working roots and the storage policy (2026-10-20, CEAR v1.0.32; v1 of 2026-10-13 kept beside)

Premise (TL, 2026-10-20 08:39 CDT): C:\ is the system drive (Win32, about 43 GB free) and must keep a reserve; E:\ has about 21 GB free;
Dropbox is the scarcest. Rule: the heavier the byte stream, the farther from C:\ and from Dropbox it lands.

| tag | path | holds | size class | inventory |
|---|---|---|---|---|
| repo | `C:\Users\TimothyLeung\cear_8903_repo` | the tracked tree on github.com/yeungty73-byte/cear_8903; scripts, notes, TeX, figures, CSV and JSON up to the tens or low hundreds of MB | medium-light: nothing of GB order | hh_inventory3 (repo) |
| ais_tmp | `E:\ais_tmp` | scratch for one NOAA daily AIS file at a time (zst, ~230 MB) while hh_ais_bulk_v02 streams it; emptied by the TemporaryDirectory on exit | scratch, never committed | hh_inventory3 (ais_tmp), expected empty between runs |
| e_cear | `E:\cear_8903` | GB-order products that are not pushed: raw AIS extracts if ever kept, satellite granules, big GeoPackages, decompressed Storm Events; anything above ~200 MB | bulk, git-ignored | hh_inventory3 (e_cear) |
| dbx_cear | `C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR` | project reports only: prelim PDF, TeX, fig_*.pdf (the hh_pushdoc share set); the Drakewell daily layer and the .eml set stay where they are until moved by a reviewed plan | lean | hh_inventory3 (dbx_cear) |
| dbx_met | `C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\Meteorological physics` | textbook PDFs only; text layers live in repo `text_lit\dbx_met\` | books only | hh_inventory3 (dbx_met) |

Routing rules (METHOD_NOTES FZ, S1-S5).
S1 hh_ais_bulk_v02 writes its temporary file through tempfile.TemporaryDirectory(), which honours TMP and TEMP; the cmd block sets both to E:\ais_tmp before the run. The per-hour output (met\ais_vh_hourly_<year>_v2.csv, a few MB) stays in repo.
S2 Any product above 200 MB is written under E:\cear_8903 and recorded in the inventory, never under repo or Dropbox.
S3 hh_pushdoc's Dropbox mirror stays limited to the share set (prelim PDF, TeX, fig_*.pdf).
S4 hh_inventory3 v0.2.3 walks all five roots and skips OpenCourseWare_MIT, OpenShiftProject-main, sensorreadingwebbackend-main, sensorreadingwebfrontend-main (3 GB of someone else's code, as v1 requested).
S5 Free-space check before any long stream: `fsutil volume diskfree C:` and `E:` are printed into the autopush log so a crash can be dated against the disk.

Environment unchanged: Anaconda base `C:\ProgramData\anaconda3`; env `geo` (Python 3.12). Retired paths as in v1.
