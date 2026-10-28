@echo off
setlocal DisableDelayedExpansion
if not exist .git exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
if not exist met\hm69_bins mkdir met\hm69_bins
python -B hm69_bins.py --selftest > met\hm69_bins\selftest.txt 2>&1
if errorlevel 1 exit /b 1
python hh_reading_graph.py text_lit/extracts/HM67/batterman2015temporal.txt --root met/hm69_bins --tag HM69 --seed "vehicle class;temporal allocation factors;missing data;hourly traffic;day of week" --maxdf 0.85 --klocal 30 --top-edges 100000 > met\hm69_bins\graph.log 2>&1
if errorlevel 1 exit /b 1
python hh_reading_radius.py text_lit/extracts/HM67/batterman2015temporal.txt --root met/hm69_bins --tag HM69 --seed "vehicle class;temporal allocation factors;missing data;hourly traffic;day of week" --cover 1.0 --maxpar 12 > met\hm69_bins\radius.log 2>&1
if errorlevel 1 exit /b 1
python -B hm69_bins.py > met\hm69_bins\run.txt 2>&1
if errorlevel 1 (
 type met\hm69_bins\run.txt
 exit /b 1
)
type met\hm69_bins\run.txt
python -B hm69_bins.py --publish
if errorlevel 1 exit /b 1
endlocal
