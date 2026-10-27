@echo off
setlocal
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
python publish_HM62.py
if errorlevel 1 exit /b 1
git add -f -- publish_HM62.py run_HM62.cmd met/hm62_release literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 1 exit /b 1
git diff --cached --quiet -- publish_HM62.py run_HM62.cmd met/hm62_release literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 1 git commit --only -m "HM62 reviewed preliminary report published locally; cloud verification separate" -- publish_HM62.py run_HM62.cmd met/hm62_release literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 1 exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
git push origin main
if errorlevel 1 exit /b 1
endlocal
