@echo off
REM RUN_HN19b.cmd -- replaces RUN_HN19.cmd (HN-M48). Pull, self-test, regenerate the v0.2 line-source weight file if absent, fit M1/M2, push.
REM Stations 510107,510129 are the ones with v0.2 weights (met\hh_linesource_weight_summary_v2.csv); 510649 has none and is excluded here.
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
git -c core.pager=cat pull --rebase --autostash origin main || goto :fail
python -W ignore hh_physics_joint_v1.py --selftest || goto :fail
if not exist "met\hh_linesource_weight_hourly_v2.csv" (
  echo weight file absent -- regenerating with hh_linesource_weight.py v0.2 ^(this can take several minutes^)
  python -W ignore hh_linesource_weight.py --hourly hh_hourly_v2.csv --roads met\route_lines_by_station_v2.jsonl --receptors met\receptor_polygon_geometry_v1.csv > met\hh_linesource_weight_regen_stdout.txt 2>&1 || goto :fail
  type met\hh_linesource_weight_regen_stdout.txt
)
if not exist "met\hh_linesource_weight_hourly_v2.csv" (
  echo STOPPED -- weight file still absent after regeneration; inspect met\hh_linesource_weight_regen_stdout.txt
  goto :eof
)
python -W ignore hh_physics_joint_v1.py --panel hh_hourly_v2.csv --weights met\hh_linesource_weight_hourly_v2.csv --stations 510107,510129 --draws 2000 --chains 4 > met\HN_physics_joint_v1_run_stdout.txt 2>&1 || goto :fail
type met\HN_physics_joint_v1_run_stdout.txt
git add met\HN_physics_joint_v1\summary.json met\HN_physics_joint_v1\residuals.csv met\HN_physics_joint_v1_run_stdout.txt
if exist met\hh_linesource_weight_regen_stdout.txt git add met\hh_linesource_weight_regen_stdout.txt met\hh_linesource_weight_summary_v2.csv
git commit -m "HN-M46: physics-informed joint model M1/M2, empirical fit" || goto :fail
git push origin main || goto :fail
git rev-parse HEAD
echo DONE
goto :eof
:fail
echo STOPPED -- inspect the last message; nothing force-pushed.
