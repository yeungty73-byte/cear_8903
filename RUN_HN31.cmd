@echo off
setlocal
REM RUN_HN31.cmd -- CEAR v1.0.40, HN31. Local replication of the v2 linear nu=3 gap-aware strict fit, local pdflatex build, auto push.
REM Parenthesised if-blocks only (HN-M48: no "if ... & goto").
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
if errorlevel 1 (
  echo [HN31] cannot cd to repo
  exit /b 1
)
set LOG=met\HN_physics_joint_v2\RUN_HN31_local_log.txt
echo [HN31] start %DATE% %TIME% > "%LOG%"
git -c core.pager=cat pull --rebase --autostash origin main >> "%LOG%" 2>&1
if errorlevel 1 (
  echo [HN31] pull failed; see %LOG%
  exit /b 1
)
set OMP_NUM_THREADS=1
set OPENBLAS_NUM_THREADS=1
set MKL_NUM_THREADS=1
python hh_physics_joint_t_v2.py --selftest >> "%LOG%" 2>&1
if errorlevel 1 (
  echo [HN31] selftest FAILED; see %LOG%
  exit /b 1
)
python -W ignore hh_physics_joint_t_v2.py --draws 1000 --chains 4 --dose linear --nus 3 --gaps aware --mask strict --tag local_linear_aware_strict > met\HN_physics_joint_v2\log_local_linear_aware_strict.txt 2>&1
if errorlevel 1 (
  echo [HN31] local fit failed; see met\HN_physics_joint_v2\log_local_linear_aware_strict.txt
  exit /b 1
)
python hn31_compare_local.py >> "%LOG%" 2>&1
python hn31_compare_local.py
pdflatex -interaction=nonstopmode -halt-on-error hh_preliminary_analysis.tex > met\HN_physics_joint_v2\compile_HN31_pass1.txt 2>&1
pdflatex -interaction=nonstopmode -halt-on-error hh_preliminary_analysis.tex > met\HN_physics_joint_v2\compile_HN31_pass2.txt 2>&1
if errorlevel 1 (
  echo [HN31] pdflatex FAILED; see met\HN_physics_joint_v2\compile_HN31_pass2.txt >> "%LOG%"
  echo [HN31] pdflatex FAILED; log kept, pushing anyway
)
findstr /b /c:"!" met\HN_physics_joint_v2\compile_HN31_pass2.txt >> "%LOG%"
findstr /c:"Output written" met\HN_physics_joint_v2\compile_HN31_pass2.txt >> "%LOG%"
git add -f met\HN_physics_joint_v2\log_local_linear_aware_strict.txt met\HN_physics_joint_v2\summary_local_linear_aware_strict.json met\HN_physics_joint_v2\local_compare_HN31.txt met\HN_physics_joint_v2\compile_HN31_pass1.txt met\HN_physics_joint_v2\compile_HN31_pass2.txt "%LOG%" hh_preliminary_analysis.pdf >> "%LOG%" 2>&1
git commit -m "HN31 local: replication of v2 linear nu=3 gap-aware strict fit, comparator verdict, pdflatex logs and PDF" >> "%LOG%" 2>&1
git -c core.pager=cat pull --rebase --autostash origin main >> "%LOG%" 2>&1
git push origin HEAD:main >> "%LOG%" 2>&1
if errorlevel 1 (
  echo [HN31] push FAILED; see %LOG%
  exit /b 1
)
git -c core.pager=cat log --oneline -1
echo [HN31] done; see %LOG%
endlocal
