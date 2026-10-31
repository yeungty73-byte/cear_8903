@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || exit /b 1
set GIT_PAGER=cat
python -c "import subprocess; assert subprocess.check_output(['git','branch','--show-current'],text=True).strip()=='main'; u=subprocess.check_output(['git','remote','get-url','origin'],text=True).strip(); assert u.endswith('/yeungty73-byte/cear_8903.git') or u=='git@github.com:yeungty73-byte/cear_8903.git' or u=='https://github.com/yeungty73-byte/cear_8903'" || exit /b 1
git pull --rebase --autostash origin main || exit /b 1
git diff HEAD --quiet -- literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md || goto dirty
if not exist met\redo_R02 mkdir met\redo_R02
python -B cear_redo_canonical_R02.py --selftest || exit /b 1
python -B cear_redo_canonical_R02.py > met\redo_R02\run.log 2>&1
if errorlevel 1 goto failed
type met\redo_R02\run.log
set "SCOPE=cear_redo_canonical_R02.py run_CEAR_REDO_R02.cmd met/redo_R02/reading met/redo_R02/source_inventory.csv met/redo_R02/reading_receipt.json met/redo_R02/full_metric_comparison.csv met/redo_R02/neighbor_margin.csv met/redo_R02/full_H0_intervals.csv met/redo_R02/execution.json met/redo_R02/artifact_inventory.csv met/redo_R02/hh_reading_graph.py.selftest.log met/redo_R02/hh_reading_radius.py.selftest.log met/redo_R02/run.log literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md"
git add -f -- %SCOPE% || exit /b 1
git diff --cached --quiet -- %SCOPE%
if errorlevel 2 exit /b 1
if not errorlevel 1 goto sync
git commit --only -m "REDO R02 canonical seeded reading pipeline and exact full-data H0 comparison" -- %SCOPE% || exit /b 1
:sync
git pull --rebase --autostash origin main || exit /b 1
git push origin HEAD:main || exit /b 1
python -c "import subprocess; h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(); r=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],text=True).split()[0]; assert h==r; print('VERIFIED_REMOTE_HEAD='+h)" || exit /b 1
exit /b 0
:dirty
echo STOPPED: existing master-note edits preserved; nothing reset or discarded.
exit /b 1
:failed
type met\redo_R02\run.log
exit /b 1
