@echo off
REM RUN_HN19.cmd -- pull, self-test, fit M1 and M2 of the physics-informed joint model, push. Carte blanche push per standing directive.
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
git -c core.pager=cat pull --rebase --autostash origin main || goto :fail
python -W ignore hh_physics_joint_v1.py --selftest || goto :fail
if not exist met\hh_linesource_weight_hourly_v2.csv echo WEIGHT FILE MISSING: run  python hh_linesource_weight.py --hourly hh_hourly_v2.csv  first & goto :fail
python -W ignore hh_physics_joint_v1.py --panel hh_hourly_v2.csv --weights met\hh_linesource_weight_hourly_v2.csv --stations 510649,510107 --draws 2000 --chains 4 > met\HN_physics_joint_v1_run_stdout.txt 2>&1 || goto :fail
type met\HN_physics_joint_v1_run_stdout.txt
git add met\HN_physics_joint_v1\summary.json met\HN_physics_joint_v1\residuals.csv met\HN_physics_joint_v1_run_stdout.txt
git commit -m "HN-M46: physics-informed joint model M1/M2, empirical fit" || goto :fail
git push origin main || goto :fail
git rev-parse HEAD
echo DONE & goto :eof
:fail
echo STOPPED -- inspect the last message; nothing force-pushed.
