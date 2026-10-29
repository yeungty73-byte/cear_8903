@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "GIT_PAGER=cat"
cd /d "C:\Users\TimothyLeung\cear_8903_repo" || exit /b 1
set "SAVED_STASH="
set "FEMOUT=met\fem_reconcile_v2"
set "SOURCES=hh_fem_receptor_reconcile.py hh_fig_femrecon.py hh_figures_v3.py apply_fem_reconcile.py recover_fem_build.py"
set "FILES=%SOURCES% fem_reconcile_payload.json run_fem_reconcile.cmd hh_preliminary_analysis.tex fig_femrecon.pdf fig_femrecon.png literature\METHOD_NOTES_v1.md literature\READING_NOTES_v1.md %FEMOUT%"
if not exist ".git\HEAD" goto stopped
if exist ".git\MERGE_HEAD" goto stopped
if exist ".git\rebase-merge" goto stopped
if exist ".git\rebase-apply" goto stopped
for %%F in (%SOURCES% fem_reconcile_payload.json run_fem_reconcile.cmd hh_hourly_v2.csv met\aqs_hourly\h_88101_2025.csv met\aqs_hourly\h_88101_2026.csv) do if not exist "%%F" goto stopped
python -c "import subprocess; b=subprocess.check_output(['git','branch','--show-current'],text=True).strip(); assert b=='main'; u=subprocess.check_output(['git','remote','get-url','origin'],text=True).strip().rstrip('/'); assert u in ['https://github.com/yeungty73-byte/cear_8903.git','https://github.com/yeungty73-byte/cear_8903','git@github.com:yeungty73-byte/cear_8903.git','https://yeungty73-byte@github.com/yeungty73-byte/cear_8903.git'],'Unexpected origin'" || goto stopped
if not exist "%FEMOUT%" mkdir "%FEMOUT%"
echo Recomputing paired Bayesian contrasts, rendering FEM figure, and compiling twice...
python apply_fem_reconcile.py --apply --build > "%FEMOUT%\run.txt" 2>&1 || goto stopped
python -m py_compile %SOURCES% > "%FEMOUT%\syntax_check.txt" 2>&1 || goto stopped
python -c "import json; from pathlib import Path; r=json.loads(Path(r'%FEMOUT%\integration.json').read_text()); print(json.dumps({k:r.get(k) for k in ['status','estimable_rows','source_applied','figure_rendered','compiled','warning_review_pending','visual_QA','pdf_candidate']},indent=2)); assert r['source_applied'] and r['compiled'] and r['automated_figure_QA']" || goto stopped
type "%FEMOUT%\float_links_stdout.txt"

rem Publish this method/figure checkpoint, not the full candidate report PDF.
git add -f -- %FILES% || goto stopped
git --no-pager diff --cached --stat -- %FILES% || goto stopped
git diff --cached --quiet -- %FILES%
if errorlevel 2 goto stopped
if not errorlevel 1 goto stash_check
git commit --only -m "Replace FEM marginal comparison with paired Bayesian contrasts and reconcile figure/table" -- %FILES% || goto stopped

:stash_check
git diff --quiet
if errorlevel 2 goto stopped
if errorlevel 1 goto stash_work
git diff --cached --quiet
if errorlevel 2 goto stopped
if errorlevel 1 goto stash_work
goto sync
:stash_work
git stash push -m "FEM reconciliation: preserve unrelated tracked work" || goto stopped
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
git --no-pager status --short
echo SUCCESS: FEM method, paired results, figure, table and caption checkpoint published.
echo The candidate report is met\fem_reconcile_build\hh_preliminary_analysis.pdf.
echo Human visual QA, global claim reconciliation and shared-PDF replacement remain pending.
exit /b 0
:stopped
echo STOPPED. No reset, clean, force-push, mirror or automatic conflict resolution.
if defined SAVED_STASH echo Preserved tracked-work snapshot: %SAVED_STASH%
if exist "%FEMOUT%\run.txt" powershell -NoProfile -Command "Get-Content '%FEMOUT%\run.txt' -Tail 45"
git --no-pager status --short
exit /b 1
