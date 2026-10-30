@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "GIT_PAGER=cat"
set "OPENBLAS_NUM_THREADS=1"
set "OMP_NUM_THREADS=1"
set "MKL_NUM_THREADS=1"
cd /d "C:\Users\TimothyLeung\cear_8903_repo" || exit /b 1
set "SAVED_STASH="
set "RESULTS=met\sampler_pilot"
set "FILES=hh_l1_joint_v3.py apply_sampler_pilot.py sampler_pilot_payload.json run_sampler_pilot.cmd literature\sampler_pilot_review.txt literature\READING_NOTES_v1.md literature\METHOD_NOTES_v1.md hh_preliminary_analysis.tex %RESULTS%"
if not exist ".git\HEAD" goto stopped
if exist ".git\MERGE_HEAD" goto stopped
if exist ".git\rebase-merge" goto stopped
if exist ".git\rebase-apply" goto stopped
for %%F in (apply_sampler_pilot.py sampler_pilot_payload.json hh_l1_joint_v3.py hh_map.py) do if not exist "%%F" goto stopped
python -c "import subprocess,arviz; b=subprocess.check_output(['git','branch','--show-current'],text=True).strip(); assert b=='main'; u=subprocess.check_output(['git','remote','get-url','origin'],text=True).strip().rstrip('/'); assert u in ['https://github.com/yeungty73-byte/cear_8903.git','https://github.com/yeungty73-byte/cear_8903','git@github.com:yeungty73-byte/cear_8903.git','https://yeungty73-byte@github.com/yeungty73-byte/cear_8903.git'],'Unexpected origin'; print('ArviZ',arviz.__version__)" || goto stopped
if not exist "%RESULTS%" mkdir "%RESULTS%"
python apply_sampler_pilot.py --install > "%RESULTS%\install.txt" 2>&1 || goto stopped
type "%RESULTS%\install.txt"
echo TWO MATCHED PILOTS: sensor geometry, same data/prior/model, four chains each.
echo Each pilot uses 2000 iterations with 1000 warmup. No automatic long-run escalation.
python hh_l1_joint_v3.py --hm80-route 510129 --pollutant no2 --firstheavy 8 --geometry sensor --mode joint --sampler mh --iters 2000 --warmup 1000 --chains 4 --retain-every 2 --predictive-draws 200 --out met/sampler_pilot/mh || goto stopped
python hh_l1_joint_v3.py --hm80-route 510129 --pollutant no2 --firstheavy 8 --geometry sensor --mode joint --sampler elliptical --iters 2000 --warmup 1000 --chains 4 --retain-every 2 --predictive-draws 200 --out met/sampler_pilot/elliptical || goto stopped
python apply_sampler_pilot.py --finish > "%RESULTS%\finish.txt" 2>&1 || goto stopped
type "%RESULTS%\finish.txt"
git add -f -- %FILES% || goto stopped
git --no-pager diff --cached --stat -- %FILES% || goto stopped
git diff --cached --quiet -- %FILES%
if errorlevel 2 goto stopped
if not errorlevel 1 goto stash_check
git commit --only -m "Test prior-preserving blocked elliptical sampling and scale interweaving" -- %FILES% || goto stopped
:stash_check
git diff --quiet
if errorlevel 2 goto stopped
if errorlevel 1 goto stash_work
git diff --cached --quiet
if errorlevel 2 goto stopped
if errorlevel 1 goto stash_work
goto sync
:stash_work
git stash push -m "sampler pilot: preserve unrelated tracked work" || goto stopped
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
echo SUCCESS: sampler-only pilot, native checks, literature notes and diagnostic comparison published.
echo Candidate PDF: met\sampler_pilot_build\sampler_pilot_candidate.pdf
echo Original 14000-iteration results retained. No causal verdict or shared-PDF mirror.
git --no-pager status --short
exit /b 0
:stopped
echo STOPPED. No clean, reset, force-push or automatic conflict resolution.
if defined SAVED_STASH echo Preserved tracked-work snapshot: %SAVED_STASH%
if exist "%RESULTS%\install.txt" powershell -NoProfile -Command "Get-Content '%RESULTS%\install.txt' -Tail 25"
if exist "%RESULTS%\finish.txt" powershell -NoProfile -Command "Get-Content '%RESULTS%\finish.txt' -Tail 35"
git --no-pager status --short
exit /b 1
