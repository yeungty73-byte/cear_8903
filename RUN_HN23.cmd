@echo off
REM RUN_HN23.cmd -- (1) land the stranded local commit 13b9f449 on the remote, (2) fit the UNCONSTRAINED model M0 (tag U -> U1/U2), (3) residual topology, (4) push.
setlocal
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
set D=met\HN_physics_joint_v1
git -c core.pager=cat pull --rebase --autostash origin main || goto :fail
git push origin main || goto :fail
echo local fit commit landed; remote head:
git rev-parse HEAD
python -W ignore hh_physics_joint_v1.py --selftest || goto :fail
echo UNCONSTRAINED fit M0 ^(1500 x 4, two models^)
python -W ignore hh_physics_joint_v1.py --unconstrained --panel hh_hourly_v2.csv --weights met\hh_linesource_weight_hourly_v2.csv --stations 510107,510129 --draws 1500 --chains 4 > %D%\run_stdout_unconstrained.txt 2>&1
if errorlevel 1 (
  echo UNCONSTRAINED FIT FAILED -- log follows
  type %D%\run_stdout_unconstrained.txt
  git add %D%\run_stdout_unconstrained.txt
  git commit -m "HN-M59: unconstrained fit failure log"
  git push origin main
  goto :eof
)
type %D%\run_stdout_unconstrained.txt
python hh_residual_topology_v1.py %D%\residuals.csv %D%\residual_topology_v1_local.json > %D%\residual_topology_stdout.txt 2>&1
type %D%\residual_topology_stdout.txt
git add %D%\summary_U.json %D%\residuals_U.csv %D%\run_stdout_unconstrained.txt %D%\residual_topology_v1_local.json %D%\residual_topology_stdout.txt
git commit -m "HN-M59/M61: unconstrained M0 fit; residual topology (local re-run)" || goto :fail
git push origin main || goto :fail
git rev-parse HEAD
echo DONE
goto :eof
:fail
echo STOPPED -- inspect the last message; nothing force-pushed.
