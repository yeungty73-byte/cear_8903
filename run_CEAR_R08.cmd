@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || exit /b 1
python -B cear_R08_runlane.py --selftest || exit /b 1
python -B cear_R08_runlane.py --run
exit /b %errorlevel%
