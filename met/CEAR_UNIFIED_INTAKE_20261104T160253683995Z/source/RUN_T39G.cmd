@echo off
setlocal
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
if errorlevel 1 goto fail
git -c core.pager=cat pull --rebase --autostash origin main
if errorlevel 1 goto fail
git diff --cached --quiet
if errorlevel 1 goto staged
if exist run_T39G.py (
  fc /b "%~dp0run_T39G.py" run_T39G.py >nul
  if errorlevel 1 goto fail
) else (
  copy "%~dp0run_T39G.py" run_T39G.py
  if errorlevel 1 goto fail
)
python run_T39G.py --selftest
if errorlevel 1 goto fail
python run_T39G.py --apply
if errorlevel 1 goto fail
python -c "import json,subprocess; a=json.load(open('met/T39G/reference_audit.json')); p=a['changed_paths']+['run_T39G.py','met/T39G','literature/READING_NOTES_v1_add_T39G.md','literature/METHOD_NOTES_v1_add_T39G.md','inventory/inventory_delta_T39G.csv']; subprocess.run(['git','add','--']+p,check=True)"
if errorlevel 1 goto fail
python -c "import json,subprocess; a=json.load(open('met/T39G/reference_audit.json')); allowed=set(a['changed_paths']+['run_T39G.py','literature/READING_NOTES_v1_add_T39G.md','literature/METHOD_NOTES_v1_add_T39G.md','inventory/inventory_delta_T39G.csv']); p=subprocess.check_output(['git','diff','--cached','--name-only','-z']).decode('utf-8').split(chr(0)); assert all(not x or x in allowed or x.startswith('met/T39G/') for x in p),'Unrelated staged changes: stopped'"
if errorlevel 1 goto fail
git --no-pager diff --cached --stat
git commit -m "T39G: integrate source-cited observation panel and deduplicated Lu reference into canonical TeX"
if errorlevel 1 goto fail
git -c core.pager=cat pull --rebase --autostash origin main
if errorlevel 1 goto fail
git push origin main
if errorlevel 1 goto fail
echo Canonical source updated after compile gates. Review PDF: met\T39G\candidate\review.pdf
echo Canonical PDF export is unchanged. Visual QA remains pending.
pause
exit /b 0
:staged
echo Existing staged changes detected; stopped.
:fail
echo STOPPED. Inspect met\T39G reports and build logs. No force push or destructive recovery performed.
pause
exit /b 1
