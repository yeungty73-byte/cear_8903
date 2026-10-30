@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "GIT_PAGER=cat"
cd /d "C:\Users\TimothyLeung\cear_8903_repo" || exit /b 1
set "SAVED_STASH="
set "R=met\sampler_geometry_review"
set "FILES=review_sampler_geometry.py run_sampler_geometry_review.cmd sampler_geometry_review.md %R%"
if not exist ".git\HEAD" goto stopped
if exist ".git\MERGE_HEAD" goto stopped
if exist ".git\rebase-merge" goto stopped
if exist ".git\rebase-apply" goto stopped
for %%F in (review_sampler_geometry.py run_sampler_geometry_review.cmd sampler_geometry_review.md) do if not exist "%%F" goto stopped
python -c "import subprocess,arviz; assert subprocess.check_output(['git','branch','--show-current'],text=True).strip()=='main'; u=subprocess.check_output(['git','remote','get-url','origin'],text=True).strip().rstrip('/'); assert u in ['https://github.com/yeungty73-byte/cear_8903.git','https://github.com/yeungty73-byte/cear_8903','git@github.com:yeungty73-byte/cear_8903.git','https://yeungty73-byte@github.com/yeungty73-byte/cear_8903.git'],'Unexpected origin'" || goto stopped
if not exist "%R%" mkdir "%R%"
python review_sampler_geometry.py --selftest > "%R%\native_tests.json" 2>&1 || goto stopped
python review_sampler_geometry.py > "%R%\run.txt" 2>&1 || goto stopped
type "%R%\run.txt"
git add -f -- %FILES% || goto stopped
git --no-pager diff --cached --stat -- %FILES% || goto stopped
git diff --cached --quiet -- %FILES%
if errorlevel 2 goto stopped
if not errorlevel 1 goto stash_check
git commit --only -m "Inspect saved-chain covariance functionals and prior-boundary occupancy; no refit" -- %FILES% || goto stopped
:stash_check
git diff --quiet
if errorlevel 2 goto stopped
if errorlevel 1 goto stash_work
git diff --cached --quiet
if errorlevel 2 goto stopped
if errorlevel 1 goto stash_work
goto sync
:stash_work
git stash push -m "sampler geometry review: preserve unrelated tracked work" || goto stopped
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
echo SUCCESS: saved-draw diagnostic review published. No refit or prior change.
exit /b 0
:stopped
echo STOPPED. No reset, clean, force-push or automatic conflict resolution.
if defined SAVED_STASH echo Preserved tracked-work snapshot: %SAVED_STASH%
if exist "%R%\run.txt" powershell -NoProfile -Command "Get-Content '%R%\run.txt' -Tail 35"
git --no-pager status --short
exit /b 1
