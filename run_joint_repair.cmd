@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "GIT_PAGER=cat"
set "OPENBLAS_NUM_THREADS=1"
set "OMP_NUM_THREADS=1"
set "MKL_NUM_THREADS=1"
cd /d "C:\Users\TimothyLeung\cear_8903_repo" || exit /b 1
set "SAVED_STASH="
set "RESULTS=met\joint_v3_repaired"
set "FILES=hh_l1_joint_v3.py apply_joint_repair.py joint_repair_payload.json run_joint_repair.cmd literature\joint_repair_literature_review.txt literature\READING_NOTES_v1.md literature\METHOD_NOTES_v1.md hh_preliminary_analysis.tex %RESULTS%"
if not exist ".git\HEAD" goto stopped
if exist ".git\MERGE_HEAD" goto stopped
if exist ".git\rebase-merge" goto stopped
if exist ".git\rebase-apply" goto stopped
for %%F in (apply_joint_repair.py joint_repair_payload.json hh_l1_joint_v3.py hh_map.py met\hm80_refits\510129_og_no2_F8_daily.csv met\hm80_refits\510129_hh_no2_F8_daily.csv met\hm80_refits\510129_wv_no2_F8_daily.csv) do if not exist "%%F" goto stopped
python -c "import subprocess; b=subprocess.check_output(['git','branch','--show-current'],text=True).strip(); assert b=='main'; u=subprocess.check_output(['git','remote','get-url','origin'],text=True).strip().rstrip('/'); assert u in ['https://github.com/yeungty73-byte/cear_8903.git','https://github.com/yeungty73-byte/cear_8903','git@github.com:yeungty73-byte/cear_8903.git','https://yeungty73-byte@github.com/yeungty73-byte/cear_8903.git'],'Unexpected origin'" || goto stopped
if not exist "%RESULTS%" mkdir "%RESULTS%"
python -m pip freeze > ".git\joint_repair_environment_before.txt" 2>&1
python -c "import arviz" >nul 2>&1
if not errorlevel 1 goto dependency_ready
echo Installing ArviZ and its required dependencies into the active geo environment...
python -m pip install "arviz>=0.18,<1" || goto stopped
:dependency_ready
python -c "import sys,numpy,scipy,pandas,arviz; print(sys.version); print('numpy',numpy.__version__,'scipy',scipy.__version__,'pandas',pandas.__version__,'arviz',arviz.__version__)" > "%RESULTS%\environment.txt" 2>&1 || goto stopped
python apply_joint_repair.py --install > "%RESULTS%\install.txt" 2>&1 || goto stopped
type "%RESULTS%\install.txt"
echo Running TWO dense GP development fits: route 510129, NO2, F8-13, joint H/L.
echo Each has four chains and 14000 iterations with 7000 warmup. This may take substantial time.
python hh_l1_joint_v3.py --hm80-route 510129 --pollutant no2 --firstheavy 8 --geometry centroid --mode joint --iters 14000 --warmup 7000 --chains 4 --retain-every 10 --predictive-draws 800 || goto stopped
python hh_l1_joint_v3.py --hm80-route 510129 --pollutant no2 --firstheavy 8 --geometry sensor --mode joint --iters 14000 --warmup 7000 --chains 4 --retain-every 10 --predictive-draws 800 || goto stopped
python apply_joint_repair.py --integrate > "%RESULTS%\integration_stdout.txt" 2>&1 || goto stopped
type "%RESULTS%\integration_stdout.txt"
rem A failed statistical check is recorded,not hidden or converted into an automatic rerun.
git add -f -- %FILES% || goto stopped
git --no-pager diff --cached --stat -- %FILES% || goto stopped
git diff --cached --quiet -- %FILES%
if errorlevel 2 goto stopped
if not errorlevel 1 goto stash_check
git commit --only -m "Repair joint Bayesian posterior propagation; expand literature; refit matched geometry variants" -- %FILES% || goto stopped
:stash_check
git diff --quiet
if errorlevel 2 goto stopped
if errorlevel 1 goto stash_work
git diff --cached --quiet
if errorlevel 2 goto stopped
if errorlevel 1 goto stash_work
goto sync
:stash_work
git stash push -m "joint-model repair: preserve unrelated tracked work" || goto stopped
for /f %%H in ('git rev-parse refs/stash') do set "SAVED_STASH=%%H"
if not defined SAVED_STASH goto stopped
:sync
git pull --rebase origin main || goto stopped
if not defined SAVED_STASH goto publish
git stash apply --index %SAVED_STASH% || goto stopped
for /f %%H in ('git rev-parse refs/stash') do set "TOP_STASH=%%H"
if not "%TOP_STASH%"=="%SAVED_STASH%" goto publish
git stash drop "stash@{0}" || goto stopped
set "SAVED_STASH="
:publish
git push origin HEAD:main || goto stopped
python -c "import subprocess; h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(); r=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],text=True).split()[0]; assert h==r; print('VERIFIED_REMOTE_HEAD='+h)" || goto stopped
echo SUCCESS: literature expansion, repaired model, diagnostic results and development manuscript published.
echo Candidate PDF: met\joint_v3_repaired_build\joint_repair_candidate.pdf
echo Statistical pass/fail is in the results. No causal verdict or shared-PDF mirror was issued.
git --no-pager status --short
exit /b 0
:stopped
echo STOPPED. No reset, clean, force-push or automatic conflict resolution.
if defined SAVED_STASH echo Preserved tracked-work snapshot: %SAVED_STASH%
if exist "%RESULTS%\install.txt" powershell -NoProfile -Command "Get-Content '%RESULTS%\install.txt' -Tail 20"
if exist "%RESULTS%\integration_stdout.txt" powershell -NoProfile -Command "Get-Content '%RESULTS%\integration_stdout.txt' -Tail 35"
git --no-pager status --short
exit /b 1
