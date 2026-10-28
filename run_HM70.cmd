@echo off
setlocal DisableDelayedExpansion
if not exist .git exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
if not exist met\hm70_support mkdir met\hm70_support
python -B hm70_support.py --selftest > met\hm70_support\selftest.txt 2>&1
if errorlevel 1 exit /b 1
python hh_reading_graph.py text_lit/extracts/HM67/batterman2015temporal.txt --root met/hm70_support --tag HM70 --seed "vehicle class;day of week;model performance;independent;limitations" --maxdf 0.85 --klocal 30 --top-edges 100000 > met\hm70_support\graph.log 2>&1
if errorlevel 1 exit /b 1
python hh_reading_radius.py text_lit/extracts/HM67/batterman2015temporal.txt --root met/hm70_support --tag HM70 --seed "vehicle class;day of week;model performance;independent;limitations" --cover 1.0 --maxpar 12 > met\hm70_support\radius.log 2>&1
if errorlevel 1 exit /b 1
python -B hm70_support.py > met\hm70_support\run.txt 2>&1
if errorlevel 1 (
 type met\hm70_support\run.txt
 exit /b 1
)
type met\hm70_support\run.txt
git add -f -- hm70_support.py run_HM70.cmd met/hm70_support literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 1 exit /b 1
git diff --cached --quiet -- hm70_support.py run_HM70.cmd met/hm70_support literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
if errorlevel 2 exit /b 1
if errorlevel 1 (
 git commit --only -m "HM70 paired-delay support versus legacy masks;no effect fit" -- hm70_support.py run_HM70.cmd met/hm70_support literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md
 if errorlevel 1 exit /b 1
)
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
git push origin main
if errorlevel 1 exit /b 1
endlocal
