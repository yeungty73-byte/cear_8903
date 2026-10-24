@echo off
git pull --rebase origin main
if errorlevel 1 exit /b 1
python hh_weekly_pair_audit_hm35.py --selftest > weekly_pair_hm35_selftest_local.txt 2>&1
if errorlevel 1 exit /b 1
python hh_weekly_pair_audit_hm35.py --hourly hh_hourly_v2.csv --out met --B 2000 > weekly_pair_hm35_run.txt 2>&1
if errorlevel 1 exit /b 1
python hh_append_notes_hm35.py
if errorlevel 1 exit /b 1
python hh_reading_graph.py "text_lit\repo\literature\Street Science_ Community Knowledge and Environmental Health (2005) Jason Corburn.txt" --root text_lit --tag corHM35whole --maxdf 1.0 --seed "co-produced;local knowledge;deficit model;scale up;place" --klocal 30 > graph_corHM35whole_stdout.txt 2>&1
if errorlevel 1 exit /b 1
python hh_reading_radius.py "text_lit\repo\literature\Street Science_ Community Knowledge and Environmental Health (2005) Jason Corburn.txt" --root text_lit --tag corHM35whole --seed "co-produced;local knowledge;deficit model;scale up;place" --cover 1.0 --maxpar 15 > radius_corHM35whole_stdout.txt 2>&1
if errorlevel 1 exit /b 1
python hh_tex_audit.py --selftest > tex_audit_HM35_selftest.txt 2>&1
if errorlevel 1 exit /b 1
python hh_tex_audit.py > tex_audit_HM35_stdout.txt 2>&1
if errorlevel 1 exit /b 1
type weekly_pair_hm35_run.txt
type radius_corHM35whole_stdout.txt
type tex_audit_HM35_stdout.txt
REM No compile, export overwrite, or git push: manuscript revision needs the full-current-source audit first.
