@echo off
REM RUN_HN24.cmd -- commit the untracked unconstrained-M0 outputs, run the residual topology on both residual files, push. Carte blanche push per standing directive.
setlocal
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
set D=met\HN_physics_joint_v1
git -c core.pager=cat pull --rebase --autostash origin main || goto :fail
git add %D%\summary_U.json %D%\residuals_U.csv %D%\run_stdout_unconstrained.txt %D%\draws_M1.npy %D%\draws_M2.npy %D%\draws_U1.npy %D%\draws_U2.npy
git commit -m "HN-M59/M63: unconstrained M0 fit outputs (U1/U2) and posterior draws" || echo nothing new to commit for M0 outputs
python hh_residual_topology_v1.py %D%\residuals_U.csv %D%\residual_topology_U_local.json > %D%\residual_topology_U_stdout.txt 2>&1
type %D%\residual_topology_U_stdout.txt
python hh_residual_topology_v1.py %D%\residuals.csv %D%\residual_topology_M_local.json > %D%\residual_topology_M_stdout.txt 2>&1
type %D%\residual_topology_M_stdout.txt
git add %D%\residual_topology_U_local.json %D%\residual_topology_U_stdout.txt %D%\residual_topology_M_local.json %D%\residual_topology_M_stdout.txt
git commit -m "HN-M61: residual topology, local re-run on M1 and U1 residuals" || echo nothing new to commit for residual topology
git push origin main || goto :fail
git rev-parse HEAD
echo DONE
goto :eof
:fail
echo STOPPED -- inspect the last message; nothing force-pushed.
