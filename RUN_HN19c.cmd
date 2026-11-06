@echo off
REM RUN_HN19c.cmd -- replaces RUN_HN19b.cmd (HN-M51). Every failure branch types the captured log; a 20-draw smoke fit runs before the full fit.
setlocal
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
set LOG=met\HN_physics_joint_v1_run_stdout.txt
set SMOKE=met\HN_physics_joint_v1_smoke_stdout.txt
git -c core.pager=cat pull --rebase --autostash origin main || goto :fail
python -W ignore hh_physics_joint_v1.py --selftest || goto :fail
if not exist "met\hh_linesource_weight_hourly_v2.csv" (
  echo weight file absent -- regenerating with hh_linesource_weight.py v0.2
  python -W ignore hh_linesource_weight.py --hourly hh_hourly_v2.csv --roads met\route_lines_by_station_v2.jsonl --receptors met\receptor_polygon_geometry_v1.csv > met\hh_linesource_weight_regen_stdout.txt 2>&1
  type met\hh_linesource_weight_regen_stdout.txt
)
if not exist "met\hh_linesource_weight_hourly_v2.csv" (
  echo STOPPED -- weight file still absent after regeneration
  goto :eof
)
echo SMOKE fit: 20 draws x 2 chains ^(surfaces any data-path error in under a minute^)
python -W ignore hh_physics_joint_v1.py --panel hh_hourly_v2.csv --weights met\hh_linesource_weight_hourly_v2.csv --stations 510107,510129 --draws 20 --chains 2 > %SMOKE% 2>&1
if errorlevel 1 (
  echo SMOKE FAILED -- log follows
  type %SMOKE%
  git add %SMOKE%
  git commit -m "HN-M51: smoke fit failure log" 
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
  git commit -m "HN-M51: full fit failure log"
  git push origin main
  goto :eof
)
type %LOG%
python hh_fig_hn_contrast_ladder.py > met\HN_tensor_topology_v1\fig_contrast_ladder_stdout.txt 2>&1
type met\HN_tensor_topology_v1\fig_contrast_ladder_stdout.txt
git add met\HN_physics_joint_v1\summary.json met\HN_physics_joint_v1\residuals.csv %LOG% %SMOKE% fig_hn_contrast_ladder.pdf fig_hn_contrast_ladder.png met\HN_tensor_topology_v1\contrast_ladder_table.csv met\HN_tensor_topology_v1\fig_contrast_ladder_stdout.txt
if exist met\hh_linesource_weight_regen_stdout.txt git add met\hh_linesource_weight_regen_stdout.txt met\hh_linesource_weight_summary_v2.csv
git commit -m "HN-M46/M52: physics-informed joint model M1/M2 empirical fit; contrast-ladder figure" || goto :fail
git push origin main || goto :fail
git rev-parse HEAD
echo DONE
goto :eof
:fail
echo STOPPED -- inspect the last message; nothing force-pushed.
if exist %SMOKE% type %SMOKE%
if exist %LOG% type %LOG%
