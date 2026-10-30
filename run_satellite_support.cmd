@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "GIT_PAGER=cat"
cd /d "C:\Users\TimothyLeung\cear_8903_repo" || exit /b 1
set "R=met\satellite_support_v1"
set "SAVED_STASH="
if exist ".git\MERGE_HEAD" goto fail
if exist ".git\rebase-merge" goto fail
python -c "import subprocess; assert subprocess.check_output(['git','branch','--show-current'],text=True).strip()=='main'; u=subprocess.check_output(['git','remote','get-url','origin'],text=True).strip().rstrip('/'); assert u in ['https://github.com/yeungty73-byte/cear_8903.git','https://github.com/yeungty73-byte/cear_8903','https://yeungty73-byte@github.com/yeungty73-byte/cear_8903.git','git@github.com:yeungty73-byte/cear_8903.git']" || goto fail
if not exist "%R%" mkdir "%R%"
python audit_satellite_support.py --selftest > "%R%\native_tests.json" 2>&1 || goto fail
python hh_reading_graph.py "text_lit\repo\literature\gneiting2002_excerpt.txt" --root "%R%" --tag SUPPORT --seed "full symmetry;Lagrangian;positive definiteness;stationarity;temporal aggregation" --klocal 30 --maxdf 1 --top-edges 100000 > "%R%\reading_graph.txt" 2>&1 || goto fail
python hh_reading_radius.py "text_lit\repo\literature\gneiting2002_excerpt.txt" --root "%R%" --tag SUPPORT --seed "full symmetry;Lagrangian;positive definiteness;stationarity;temporal aggregation" --cover 1 --maxpar 12 > "%R%\reading_radius.txt" 2>&1 || goto fail
python audit_satellite_support.py %* > "%R%\run.txt" 2>&1 || goto fail
type "%R%\run.txt"
git add -f -- "%R%" || goto fail
git --no-pager diff --cached --stat -- "%R%" || goto fail
git diff --cached --quiet -- "%R%"
if errorlevel 2 goto fail
if not errorlevel 1 goto preserve
git commit --only -m "Execute source reading and satellite observation-support reconstruction" -- "%R%" || goto fail
:preserve
git diff --quiet
if errorlevel 1 goto stash
git diff --cached --quiet
if not errorlevel 1 goto sync
:stash
git stash push -m "satellite support: preserve unrelated tracked work" || goto fail
for /f %%H in ('git rev-parse refs/stash') do set "SAVED_STASH=%%H"
if not defined SAVED_STASH goto fail
:sync
git pull --rebase origin main || goto fail
if not defined SAVED_STASH goto push
git stash apply --index %SAVED_STASH% || goto fail
for /f %%H in ('git rev-parse refs/stash') do set "TOP_STASH=%%H"
if not "%TOP_STASH%"=="%SAVED_STASH%" goto push
git stash drop "stash@{0}" || goto fail
set "SAVED_STASH="
:push
git push origin HEAD:main || goto fail
python -c "import subprocess; h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(); r=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],text=True).split()[0]; assert h==r; print('VERIFIED_REMOTE_HEAD='+h)" || goto fail
exit /b 0
:fail
echo STOPPED. No reset, clean, force-push or automatic conflict resolution.
if defined SAVED_STASH echo Preserved tracked-work snapshot: %SAVED_STASH%
if exist "%R%\run.txt" powershell -NoProfile -Command "Get-Content '%R%\run.txt' -Tail 30"
exit /b 1
