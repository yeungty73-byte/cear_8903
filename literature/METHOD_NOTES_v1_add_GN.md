## METHOD_NOTES GN -- 2026-10-21 (CEAR v1.0.33, turn 17 close-out, re-issued in turn 18) -- rule D14 and the AQS interface

D14 (appended, not edited): no source-apportionment, causal, equivalence or instrument claim is inferred from a coefficient's sign, interval or
bootstrap probability alone; such a claim needs a stated identification argument (A-list) and a check that fails when it is false.
AQS: hh_aqs_pull.py sample --years 2023 --params 88101 42401 queries Chatham County and writes open_data\aqs\sample_<param>_<year>.json;
the reduce subcommand rebuilds every product from all stored JSON and is not run until the 2023 raw files are inspected (sizes, site/POC/duration).
