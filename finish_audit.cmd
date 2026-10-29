@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "C:\Users\TimothyLeung\cear_8903_repo" || exit /b 1
set "SAVED_STASH="
set "AUDIT=met\method_figure_audit"
set "SOURCES=hh_style.py hh_figures.py hh_figures_v2.py hh_figures_v3.py hh_figures_v2_run.py hh_fig_met_equivalence.py fig_weekly_cycle.py hm53_weekly_figure.py hh_map.py hh_model.py hh_export.py hh_tex_orphan_audit.py cear_methods_figures_audit.py cear_consolidate_figures.py repair_audit_parsers.py"

rem The two --apply operations have ALREADY succeeded. Do not repeat them.
if not exist ".git\HEAD" goto stopped
if exist ".git\MERGE_HEAD" goto stopped
if exist ".git\rebase-merge" goto stopped
if exist ".git\rebase-apply" goto stopped
if not exist "%AUDIT%\parser_repair_execution.json" goto stopped
for %%F in (%SOURCES% finish_audit.cmd) do if not exist "%%F" goto stopped

python -c "import json,subprocess; from pathlib import Path; r=json.loads(Path(r'%AUDIT%\parser_repair_execution.json').read_text()); assert r['status']=='PARSER_REPAIR_APPLIED'; b=subprocess.check_output(['git','branch','--show-current'],text=True).strip(); assert b=='main',b; u=subprocess.check_output(['git','remote','get-url','origin'],text=True).strip().rstrip('/'); assert u in ['https://github.com/yeungty73-byte/cear_8903.git','https://github.com/yeungty73-byte/cear_8903','git@github.com:yeungty73-byte/cear_8903.git','https://yeungty73-byte@github.com/yeungty73-byte/cear_8903.git'],u" || goto stopped

rem Parse code without executing the analytical modules or exporter.
python -m py_compile %SOURCES% > "%AUDIT%\syntax_check.txt" 2>&1 || goto stopped
type "%AUDIT%\syntax_check.txt"

rem Include the repaired tools in the scanner's tracked-file inventory.
git add -f -- %SOURCES% finish_audit.cmd || goto stopped
python cear_methods_figures_audit.py --history-contents > "%AUDIT%\completion_audit.txt" 2>&1 || goto stopped
type "%AUDIT%\completion_audit.txt"
python hh_tex_orphan_audit.py hh_preliminary_analysis.tex --out "%AUDIT%\current_float_links_repaired.csv" > "%AUDIT%\current_float_links_stdout.txt" 2>&1 || goto stopped
type "%AUDIT%\current_float_links_stdout.txt"
python -c "import pandas as pd; d=pd.read_csv(r'%AUDIT%\current_float_links_repaired.csv').fillna(''); print(d.loc[d['kind'].str.startswith('figure') & d['graphics'].eq(''),['line','labels','status']].to_string(index=False))" || goto stopped

rem Publish ordinary text reports, not a ZIP or new scientific output.
git add -f -- %SOURCES% finish_audit.cmd "%AUDIT%" || goto stopped
git diff --cached --stat -- %SOURCES% finish_audit.cmd "%AUDIT%" || goto stopped
git diff --cached --quiet -- %SOURCES% finish_audit.cmd "%AUDIT%"
if errorlevel 2 goto stopped
if not errorlevel 1 goto archive_check
git commit --only -m "Consolidate figure sources and repair method-audit parsers; publish audit tables" -- %SOURCES% finish_audit.cmd "%AUDIT%" || goto stopped

:archive_check
rem The browser-uploaded ZIP may still be untracked locally and block pull.
if not exist "CEAR_audit_review.zip" goto stash_check
git ls-files --error-unmatch -- CEAR_audit_review.zip >nul 2>&1
if not errorlevel 1 goto stash_check
if not exist ".git\audit_archive_backup" mkdir ".git\audit_archive_backup"
if not exist ".git\audit_archive_backup" goto stopped
set "ZIPBACKUP=.git\audit_archive_backup\CEAR_audit_review_%RANDOM%_%RANDOM%.zip"
if exist "%ZIPBACKUP%" goto stopped
move "CEAR_audit_review.zip" "%ZIPBACKUP%" || goto stopped
echo Original untracked archive preserved at %ZIPBACKUP%

:stash_check
rem Preserve unrelated tracked work, including its staged/unstaged distinction.
git diff --quiet
if errorlevel 2 goto stopped
if errorlevel 1 goto stash_work
git diff --cached --quiet
if errorlevel 2 goto stopped
if errorlevel 1 goto stash_work
goto sync

:stash_work
git stash push -m "finish_audit: preserve unrelated tracked work" || goto stopped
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
python -c "import subprocess; h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(); r=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],text=True).split()[0]; assert h==r,(h,r); print('VERIFIED_REMOTE_HEAD='+h)" || goto stopped
git status --short
echo SUCCESS: source repairs and plain-text audit reports are published.
echo No model refit, figure rendering, TeX edit, PDF build or mirror was performed.
exit /b 0

:stopped
echo STOPPED. No force-push, reset, clean or conflict resolution was attempted.
echo A local checkpoint may already exist; do not reapply the patches.
if defined SAVED_STASH echo Preserved tracked-work snapshot: %SAVED_STASH%
echo Diagnostic files are in %AUDIT%.
git status --short
exit /b 1
