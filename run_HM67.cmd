@echo off
setlocal DisableDelayedExpansion
if not exist .git exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
python -B verify_HM67.py
if errorlevel 1 exit /b 1
python -B push_HM67.py
if errorlevel 1 exit /b 1
endlocal
