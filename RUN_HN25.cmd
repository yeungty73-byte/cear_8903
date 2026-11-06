@echo off
REM RUN_HN25.cmd -- Student-t refit of the joint model (nu = 3, 5, 10 beside Gaussian), 1500 x 4 per nu (expect 40-60 min). Logs named *_log.txt (not in .gitignore).
setlocal
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
set D=met\HN_physics_joint_v1
git -c core.pager=cat pull --rebase --autostash origin main || goto :fail
python -W ignore hh_physics_joint_t_v1.py --selftest || goto :fail
python -W ignore hh_physics_joint_t_v1.py --panel hh_hourly_v2.csv --weights met\hh_linesource_weight_hourly_v2.csv --stations 510107,510129 --nus 3,5,10 --draws 1500 --chains 4 > %D%\t_fit_log.txt 2>&1
if errorlevel 1 (
  echo T FIT FAILED -- log follows
  type %D%\t_fit_log.txt
  git add %D%\t_fit_log.txt
  git commit -m "HN-M69: Student-t fit failure log"
  git push origin main
  goto :eof
)
type %D%\t_fit_log.txt
git add %D%\summary_T.json %D%\t_fit_log.txt %D%\draws_T3.npy %D%\draws_T5.npy %D%\draws_T10.npy %D%\draws_Tinf.npy
git commit -m "HN-M69: Student-t joint model fits (nu 3, 5, 10) beside Gaussian" || goto :fail
git push origin main || goto :fail
git rev-parse HEAD
echo DONE
goto :eof
:fail
echo STOPPED -- inspect the last message; nothing force-pushed.
