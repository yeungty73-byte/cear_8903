@echo off
setlocal DisableDelayedExpansion
if not exist .git exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
if not exist met\hm60_calendar mkdir met\hm60_calendar
python hm60_calendar.py --selftest > met\hm60_calendar\selftest_local.txt 2>&1
if errorlevel 1 exit /b 1
python hh_reading_graph.py "text_lit\repo\literature\2021 Development and application of a United States-wide correction for PurpleAir PM2.5 data.txt" --root text_lit --tag HM60_sampling --seed "dataset;meteorological;concentration;distributions" --maxdf 1.0 --klocal 30 > met\hm60_calendar\graph_stdout.txt 2>&1
if errorlevel 1 exit /b 1
python hh_reading_radius.py "text_lit\repo\literature\2021 Development and application of a United States-wide correction for PurpleAir PM2.5 data.txt" --root text_lit --tag HM60_sampling --seed "dataset;meteorological;concentration;distributions" --cover 1.0 --maxpar 12 > met\hm60_calendar\radius_stdout.txt 2>&1
if errorlevel 1 exit /b 1
python hm60_calendar.py --apply --build > met\hm60_calendar\run.txt 2>&1
if errorlevel 1 (
 type met\hm60_calendar\run.txt
 exit /b 1
)
type met\hm60_calendar\run.txt
python -c "from pathlib import Path; import subprocess; g=sorted(str(p) for p in Path('text_lit/graph').glob('2021_Development_and_application_of_a_United_States_wide_cor__HM60_sampling_*')); assert len(g)>=5,'Missing graph products'; f=['hm60_calendar.py','run_HM60.cmd','met/hm60_calendar','literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md','hh_preliminary_analysis.tex','hh_preliminary_analysis.pdf','hh_preliminary_analysis.log']+g; subprocess.run(['git','add','-f','--',*f],check=True); r=subprocess.run(['git','diff','--cached','--quiet','--',*f]).returncode; assert r in [0,1]; subprocess.run(['git','commit','--only','-m','HM60 calendar-target and shared seasonal sensitivity; manuscript milestone; rendered review and Dropbox publication pending','--',*f],check=True) if r else print('No new scoped changes'); subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True); subprocess.run(['git','push','origin','main'],check=True)"
if errorlevel 1 exit /b 1
echo PDF checkpoint built. Dropbox replacement awaits rendered review.
endlocal
