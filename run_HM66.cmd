@echo off
setlocal DisableDelayedExpansion
if not exist .git exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
if not exist met\hm66_update mkdir met\hm66_update
python hm66_update.py --build > met\hm66_update\run.txt 2>&1
if errorlevel 1 (
 type met\hm66_update\run.txt
 exit /b 1
)
type met\hm66_update\run.txt
git add -f -- hm66_update.py run_HM66.cmd hh_preliminary_analysis.tex hh_preliminary_analysis.pdf hh_preliminary_analysis.log prelim_log.txt met/hm66_update literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 1 exit /b 1
git diff --cached --quiet -- hm66_update.py run_HM66.cmd hh_preliminary_analysis.tex hh_preliminary_analysis.pdf hh_preliminary_analysis.log prelim_log.txt met/hm66_update literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 1 git commit --only -m "HM66 primary history and four referenced method clarifications;134 references;rendered review pending" -- hm66_update.py run_HM66.cmd hh_preliminary_analysis.tex hh_preliminary_analysis.pdf hh_preliminary_analysis.log prelim_log.txt met/hm66_update literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 1 exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
git push origin main
if errorlevel 1 exit /b 1
endlocal
