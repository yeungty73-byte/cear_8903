@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || exit /b 1
python -B cear_R09_synthesis.py
exit /b %errorlevel%
