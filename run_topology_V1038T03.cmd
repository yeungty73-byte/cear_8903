@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || exit /b 1
set GIT_PAGER=cat
python -c "import subprocess; assert subprocess.check_output(['git','branch','--show-current'],text=True).strip()=='main'; u=subprocess.check_output(['git','remote','get-url','origin'],text=True).strip(); assert u.endswith('/yeungty73-byte/cear_8903.git') or u=='git@github.com:yeungty73-byte/cear_8903.git' or u=='https://github.com/yeungty73-byte/cear_8903'" || exit /b 1
git pull --rebase --autostash origin main || exit /b 1
git diff HEAD --quiet -- literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md || goto dirtynotes
python -B cear_topology_v1038t03.py --selftest || exit /b 1
python -B cear_topology_v1038t03.py || exit /b 1
python -B cear_topology_v1038t03.py --finish || exit /b 1
git add -f -- cear_topology_v1038t03.py run_topology_V1038T03.cmd met/topology_V1038T03 literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md || exit /b 1
git diff --cached --quiet -- cear_topology_v1038t03.py run_topology_V1038T03.cmd met/topology_V1038T03 literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 2 exit /b 1
if not errorlevel 1 goto sync
git commit --only -m "V1038T03 finite-sample topology and time-separated response neighborhoods" -- cear_topology_v1038t03.py run_topology_V1038T03.cmd met/topology_V1038T03 literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md || exit /b 1
:sync
git pull --rebase --autostash origin main || exit /b 1
git push origin HEAD:main || exit /b 1
python -c "import subprocess; h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(); r=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],text=True).split()[0]; assert h==r; print('VERIFIED_REMOTE_HEAD='+h)" || exit /b 1
exit /b 0
:dirtynotes
echo STOPPED: preserve or commit existing master-note edits before this scoped run. Nothing reset or discarded.
exit /b 1
