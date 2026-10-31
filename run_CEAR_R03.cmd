@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || exit /b 1
set GIT_PAGER=cat
python -c "import subprocess; from urllib.parse import urlsplit; b=subprocess.check_output(['git','branch','--show-current'],text=True).strip(); assert b=='main', 'STOP: branch is '+repr(b); urls=subprocess.check_output(['git','remote','get-url','--all','origin'],text=True).splitlines()+subprocess.check_output(['git','remote','get-url','--push','--all','origin'],text=True).splitlines(); parsed=[urlsplit('ssh://git@github.com/'+u[len('git@github.com:'):] if u.startswith('git@github.com:') else u) for u in urls]; assert parsed and all(p.scheme in ('https','ssh') and p.hostname=='github.com' and p.port in (None,22,443) and p.path.rstrip('/').removesuffix('.git')=='/yeungty73-byte/cear_8903' and not p.query and not p.fragment for p in parsed), 'STOP: fetch or push target is not the expected GitHub CEAR repository'; print('R03_BRANCH_AND_REMOTE_VERIFIED')" || exit /b 1
git pull --rebase --autostash origin main || exit /b 1
git diff HEAD --quiet -- literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md || goto dirty
if not exist met\geometry_prediction_R03 mkdir met\geometry_prediction_R03
python -B cear_geometry_prediction_R03.py --selftest || exit /b 1
python -B cear_geometry_prediction_R03.py > met\geometry_prediction_R03\run.log 2>&1
if errorlevel 1 goto failed
type met\geometry_prediction_R03\run.log
set "SCOPE=cear_geometry_prediction_R03.py run_CEAR_R03.cmd met/geometry_prediction_R03/reading met/geometry_prediction_R03/*.csv met/geometry_prediction_R03/*.json met/geometry_prediction_R03/run.log literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md"
git add -f -- %SCOPE% || exit /b 1
git diff --cached --quiet -- %SCOPE%
if errorlevel 2 exit /b 1
if not errorlevel 1 goto sync
git commit --only -m "R03 geometry-guided response models on matched forward development windows" -- %SCOPE% || exit /b 1
:sync
git pull --rebase --autostash origin main || exit /b 1
git push origin HEAD:main || exit /b 1
python -c "import subprocess; h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(); r=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],text=True).split()[0]; assert h==r; print('VERIFIED_REMOTE_HEAD='+h)" || exit /b 1
exit /b 0
:dirty
echo STOPPED: uncommitted master-note edits preserved. Nothing reset or discarded.
exit /b 1
:failed
type met\geometry_prediction_R03\run.log
exit /b 1
