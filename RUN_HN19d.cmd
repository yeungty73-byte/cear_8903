@echo off
REM RUN_HN19d.cmd -- replaces RUN_HN19c.cmd (HN-M54). Logs live under met\HN_physics_joint_v1\ (not .gitignored). Clear the stuck rebase first: see HN-M56.
setlocal
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
set D=met\HN_physics_joint_v1
if not exist %D% mkdir %D%
set LOG=%D%\run_stdout_full.txt
set SMOKE=%D%\run_stdout_smoke.txt
git -c core.pager=cat pull --rebase --autostash origin main || goto :fail
python -W ignore hh_physics_joint_v1.py --selftest || goto :fail
if not exist "met\hh_linesource_weight_hourly_v2.csv" (
  echo weight file absent -- regenerating with hh_linesource_weight.py v0.2
  python -W ignore hh_linesource_weight.py --hourly hh_hourly_v2.csv --roads met\route_lines_by_station_v2.jsonl --receptors met\receptor_polygon_geometry_v1.csv > %D%\weight_regen_stdout.txt 2>&1
  type %D%\weight_regen_stdout.txt
)
if not exist "met\hh_linesource_weight_hourly_v2.csv" (
  echo STOPPED -- weight file still absent after regeneration
  goto :eof
)
echo SMOKE fit: 20 draws x 2 chains
python -W ignore hh_physics_joint_v1.py --panel hh_hourly_v2.csv --weights met\hh_linesource_weight_hourly_v2.csv --stations 510107,510129 --draws 20 --chains 2 > %SMOKE% 2>&1
if errorlevel 1 (
  echo SMOKE FAILED -- log follows
  type %SMOKE%
  git add %SMOKE%
  git commit -m "HN-M54: smoke fit failure log"
  git push origin main
  goto :eof
)
type %SMOKE%
echo FULL fit: 1500 draws x 4 chains, two models ^(expect 10-20 minutes^)
python -W ignore hh_physics_joint_v1.py --panel hh_hourly_v2.csv --weights met\hh_linesource_weight_hourly_v2.csv --stations 510107,510129 --draws 1500 --chains 4 > %LOG% 2>&1
if errorlevel 1 (
  echo FULL FIT FAILED -- log follows
  type %LOG%
  git add %LOG% %SMOKE%
  git commit -m "HN-M54: full fit failure log"
  git push origin main
  goto :eof
)
type %LOG%
python hh_fig_hn_contrast_ladder.py > met\HN_tensor_topology_v1\fig_contrast_ladder_stdout.txt 2>&1
type met\HN_tensor_topology_v1\fig_contrast_ladder_stdout.txt
git add %D%\summary.json %D%\residuals.csv %LOG% %SMOKE% fig_hn_contrast_ladder.pdf fig_hn_contrast_ladder.png met\HN_tensor_topology_v1\contrast_ladder_table.csv met\HN_tensor_topology_v1\fig_contrast_ladder_stdout.txt
if exist %D%\weight_regen_stdout.txt git add %D%\weight_regen_stdout.txt met\hh_linesource_weight_summary_v2.csv
git commit -m "HN-M46/M52: physics-informed joint model M1/M2 empirical fit; contrast-ladder figure" || goto :fail
git push origin main || goto :fail
git rev-parse HEAD
echo DONE
goto :eof
:fail
echo STOPPED -- inspect the last message; nothing force-pushed.
if exist %SMOKE% type %SMOKE%
if exist %LOG% type %LOG%
