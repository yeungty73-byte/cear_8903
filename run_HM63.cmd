@echo off
setlocal DisableDelayedExpansion
if not exist .git exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
if not exist met\hm63_design mkdir met\hm63_design
python hm63_design_audit.py --selftest > met\hm63_design\selftest.txt 2>&1
if errorlevel 1 exit /b 1
python hm63_design_audit.py > met\hm63_design\run.txt 2>&1
if errorlevel 1 (
 type met\hm63_design\run.txt
 exit /b 1
)
type met\hm63_design\run.txt
git add -f -- hm63_design_audit.py run_HM63.cmd met/hm63_design literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 1 exit /b 1
git diff --cached --quiet -- hm63_design_audit.py run_HM63.cmd met/hm63_design literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 1 git commit --only -m "HM63 verified grade contrasts and shared-clock transport design audit; no new causal fit" -- hm63_design_audit.py run_HM63.cmd met/hm63_design literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 1 exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
git push origin main
if errorlevel 1 exit /b 1
endlocal
