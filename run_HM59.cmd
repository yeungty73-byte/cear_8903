@echo off
setlocal DisableDelayedExpansion
if not exist .git exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
if not exist met\hm59_fixed_support mkdir met\hm59_fixed_support
python hm59_fixed_support.py --selftest > met\hm59_fixed_support\selftest_local.txt 2>&1
if errorlevel 1 exit /b 1
python hh_reading_graph.py "text_lit\repo\literature\2021 Development and application of a United States-wide correction for PurpleAir PM2.5 data.txt" --root text_lit --tag HM59_full --seed "collocation;reference;error;averaged" --maxdf 1.0 --klocal 30 > met\hm59_fixed_support\graph_stdout.txt 2>&1
if errorlevel 1 exit /b 1
python hh_reading_radius.py "text_lit\repo\literature\2021 Development and application of a United States-wide correction for PurpleAir PM2.5 data.txt" --root text_lit --tag HM59_full --seed "collocation;reference;error;averaged" --cover 1.0 --maxpar 12 > met\hm59_fixed_support\radius_stdout.txt 2>&1
if errorlevel 1 exit /b 1
python hm59_fixed_support.py --mirror > met\hm59_fixed_support\run.txt 2>&1
if errorlevel 1 exit /b 1
type met\hm59_fixed_support\run.txt
python -c "from pathlib import Path; import subprocess; g=sorted(str(p) for p in Path('text_lit/graph').glob('2021_Development_and_application_of_a_United_States_wide_cor__HM59_full_*')); assert len(g)>=5,'Missing graph products'; f=['hm59_fixed_support.py','run_HM59.cmd','met/hm59_fixed_support','literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']+g; subprocess.run(['git','add','-f','--',*f],check=True); r=subprocess.run(['git','diff','--cached','--quiet','--',*f]).returncode; assert r in [0,1]; subprocess.run(['git','commit','--only','-m','HM59 fixed hours seasonal and direct receptor diagnostics; calibration offset sensitivity; notes and export check','--',*f],check=True) if r else print('No new scoped changes'); subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True); subprocess.run(['git','push','origin','main'],check=True)"
if errorlevel 1 exit /b 1
endlocal
