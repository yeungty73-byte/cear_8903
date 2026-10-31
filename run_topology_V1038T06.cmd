@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || exit /b 1
set GIT_PAGER=cat
python -c "import subprocess; assert subprocess.check_output(['git','branch','--show-current'],text=True).strip()=='main'; u=subprocess.check_output(['git','remote','get-url','origin'],text=True).strip(); assert u.endswith('/yeungty73-byte/cear_8903.git') or u=='git@github.com:yeungty73-byte/cear_8903.git' or u=='https://github.com/yeungty73-byte/cear_8903'" || exit /b 1
git pull --rebase --autostash origin main || exit /b 1
git diff HEAD --quiet -- literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md || goto dirty
if not exist met\topology_V1038T06 mkdir met\topology_V1038T06
python -B cear_topology_v1038t06.py --selftest || exit /b 1
python -B cear_topology_v1038t06.py > met\topology_V1038T06\run.log 2>&1
if errorlevel 1 goto failed
type met\topology_V1038T06\run.log
python -B cear_topology_v1038t06.py --finish || exit /b 1
set "SCOPE=cear_topology_v1038t06.py run_topology_V1038T06.cmd literature/T06_landmark_sources.txt literature/T06_notes.json met/topology_V1038T06 literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md"
git add -f -- %SCOPE% || exit /b 1
git diff --cached --quiet -- %SCOPE%
if errorlevel 2 exit /b 1
if not errorlevel 1 goto sync
git commit --only -m "T06 paired landmark refinement; finite-data bounds and response sensitivity" -- %SCOPE% || exit /b 1
:sync
git pull --rebase --autostash origin main || exit /b 1
git push origin HEAD:main || exit /b 1
python -c "import subprocess; h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(); r=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],text=True).split()[0]; assert h==r; print('VERIFIED_REMOTE_HEAD='+h)" || exit /b 1
exit /b 0
:dirty
echo STOPPED: existing master-note edits preserved. No unrelated edits will be committed.
exit /b 1
:failed
type met\topology_V1038T06\run.log
exit /b 1
