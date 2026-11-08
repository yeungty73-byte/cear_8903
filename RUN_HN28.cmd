@echo off
REM RUN_HN28.cmd -- t_v1.1: linear dose nu=3,5 + Gaussian; log1p nu=3; rank nu=3; residual topology on the nu=3 residuals; push. Expect 60-90 min.
setlocal
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
set D=met\HN_physics_joint_v1
git -c core.pager=cat pull --rebase --autostash origin main || goto :fail
python -W ignore hh_physics_joint_t_v1.py --selftest || goto :fail
python -W ignore hh_physics_joint_t_v1.py --panel hh_hourly_v2.csv --weights met\hh_linesource_weight_hourly_v2.csv --stations 510107,510129 --nus 3,5 --gauss --dose linear --draws 1500 --chains 4 > %D%\t11_linear_log.txt 2>&1
if errorlevel 1 ( echo LINEAR FAILED & type %D%\t11_linear_log.txt & git add -f %D%\t11_linear_log.txt & git commit -m "HN-M80: t_v1.1 linear failure log" & git push origin main & goto :eof )
type %D%\t11_linear_log.txt
python -W ignore hh_physics_joint_t_v1.py --panel hh_hourly_v2.csv --weights met\hh_linesource_weight_hourly_v2.csv --stations 510107,510129 --nus 3 --dose log1p --draws 1500 --chains 4 > %D%\t11_log1p_log.txt 2>&1
type %D%\t11_log1p_log.txt
python -W ignore hh_physics_joint_t_v1.py --panel hh_hourly_v2.csv --weights met\hh_linesource_weight_hourly_v2.csv --stations 510107,510129 --nus 3 --dose rank --draws 1500 --chains 4 > %D%\t11_rank_log.txt 2>&1
type %D%\t11_rank_log.txt
python hh_residual_topology_v1.py %D%\residuals_T3_linear.csv %D%\residual_topology_T3_linear.json > %D%\residual_topology_T3_log.txt 2>&1
type %D%\residual_topology_T3_log.txt
git add -f %D%\summary_T_linear.json %D%\summary_T_log1p.json %D%\summary_T_rank.json
git add -f %D%\residuals_T3_linear.csv %D%\residuals_T5_linear.csv %D%\residuals_Tinf_linear.csv %D%\residuals_T3_log1p.csv %D%\residuals_T3_rank.csv
git add -f %D%\t11_linear_log.txt %D%\t11_log1p_log.txt %D%\t11_rank_log.txt %D%\residual_topology_T3_linear.json %D%\residual_topology_T3_log.txt
git add -f %D%\draws_T3_linear.npy %D%\draws_T5_linear.npy %D%\draws_Tinf_linear.npy %D%\draws_T3_log1p.npy %D%\draws_T3_rank.npy
git commit -m "HN-M80: t_v1.1 fits (linear nu 3,5,inf; log1p nu 3; rank nu 3), E[lambda] residuals, residual topology under t3" || goto :fail
git push origin main || goto :fail
git rev-parse HEAD
echo DONE
goto :eof
:fail
echo STOPPED -- inspect the last message; nothing force-pushed.
