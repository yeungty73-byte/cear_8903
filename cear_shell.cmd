@echo off
rem cear_shell.cmd v0.1 (2026-10-18, CEAR v1.0.29): put the geo environment on PATH without starting conda.exe.
rem Why: 'call ...\activate.bat geo' runs conda.exe, and if HKCU\Software\Microsoft\Command Processor\AutoRun also runs conda_hook,
rem every cmd that conda spawns re-runs the hook (the flashing window). This file never calls conda; it sets the same variables the
rem activation would and runs the env's own activate.d scripts (GDAL, PROJ data paths for geopandas).
rem Usage: double-click, or from any cmd window:  call %USERPROFILE%\cear_8903_repo\cear_shell.cmd
rem Diagnose:  cear_shell.cmd diag   (prints the AutoRun value; remove it with: reg delete "HKCU\Software\Microsoft\Command Processor" /v AutoRun /f)
set "CEAR_ENV=%USERPROFILE%\.conda\envs\geo"
if /i "%~1"=="diag" (
  reg query "HKCU\Software\Microsoft\Command Processor" /v AutoRun 2>nul || echo no HKCU AutoRun value
  reg query "HKLM\Software\Microsoft\Command Processor" /v AutoRun 2>nul || echo no HKLM AutoRun value
  doskey /macros | findstr /i conda
  goto :eof
)
if not exist "%CEAR_ENV%\python.exe" (echo geo env not found at %CEAR_ENV% & goto :eof)
set "PATH=%CEAR_ENV%;%CEAR_ENV%\Library\mingw-w64\bin;%CEAR_ENV%\Library\usr\bin;%CEAR_ENV%\Library\bin;%CEAR_ENV%\Scripts;%CEAR_ENV%\bin;%PATH%"
set "CONDA_PREFIX=%CEAR_ENV%"
set "CONDA_DEFAULT_ENV=geo"
set "PROMPT=(geo) $P$G"
if exist "%CEAR_ENV%\etc\conda\activate.d" for %%f in ("%CEAR_ENV%\etc\conda\activate.d\*.bat") do call "%%f"
cd /d "%USERPROFILE%\cear_8903_repo"
python -c "import sys; print('python', sys.executable)"
