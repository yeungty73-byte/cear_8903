# tada_raw audit, 2026-10-08 (CEAR v1.0.7)

Source: Fall OMSCS Space files `tada_raw/` (collector `hh_tada_collect.py` v0.4 + `hh_tada_auto.py` v0.3, all runs 2026-10-07 UTC). Nothing under `tada_raw/` was in `cear_8903` before this commit (last prior commit 138f3b9, 2026-10-06 23:58Z).

| time (UTC) | station | event | note |
|---|---|---|---|
| 16:55-16:57 | 1030159, 510107, 510700 | station_failed | "Date field is readonly" (pre-v0.3 adapter) |
| 17:08-17:11 | 1030159 | date_range_verified 10-01..10-05; 5 downloads | tfdaysreport.xls 52,943 B; tfdayreport.xls 15,456 B; tfreport.xls (class) 74,214 B; tfreport_multiday.xls (class) 174,009 B; tfweekspeed.xls 48,178 B; downloads.htm 2,992,963 B |
| 17:19 | 1030159 | export_failed dimtype=7 (weight) | ERR_INVALID_RESPONSE; then ElementNotInteractable stop |
| 17:35-17:38 | 1030159 | report pages captured (4,4,4,7 tables); three Excel exports timed out | tfdayreport.xls re-downloaded, container=html_table |
| 19:30, 19:33 | 1030159 | **stopped: reCAPTCHA Enterprise verification page** | widget_diagnostics.json lists google.com/recaptcha/enterprise frames |
| 22:30 | 1030159 | date_range_verified again; html_capture | post-block run |
| — | 290103 | pages/report_* tables saved (3 report pages) | only station with parsed tables in the Space copy |
| — | 519828, 510509 | deferred; no date inputs found | |
| — | 1790018 | traversed | |

Reading. (1) The collector works mechanically and produced one five-day sample for one ring station; no core station reached. (2) The 19:30Z reCAPTCHA is the auto-block OTD described in Exh. E. (3) `.xls` files are HTML tables with an Excel extension; `hh_tada_ingest.py` must read HTML. (4) `downloads/` folders are not in the Space copy.

Decision. Collector retired 2026-10-08. Drakewell (R. Oakley) has an internal and a GDOT request open since 10-07 (Exh. H); a renewed block would contradict Exhibits E–H. Saved data retained and hashed in `tada_raw/manifest.jsonl`. The ask is specified in `tada_request_spec_v1.csv`.
