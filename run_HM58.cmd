@echo off
setlocal DisableDelayedExpansion
if not exist .git exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
if not exist met\hm58_reference mkdir met\hm58_reference
python hm58_reference_audit.py --selftest > met\hm58_reference\selftest_local.txt 2>&1
if errorlevel 1 exit /b 1
python hh_reading_graph.py "text_lit\repo\Urban Transportation and Air Pollution (2018) Schulte, N., & Venkatram, A..txt" --root text_lit --tag HM58_full --seed "emissions;concentrations;meteorology;emission factor;receptor" --maxdf 1.0 --klocal 30 > met\hm58_reference\graph_stdout.txt 2>&1
if errorlevel 1 exit /b 1
python hh_reading_radius.py "text_lit\repo\Urban Transportation and Air Pollution (2018) Schulte, N., & Venkatram, A..txt" --root text_lit --tag HM58_full --seed "emissions;concentrations;meteorology;emission factor;receptor" --cover 1.0 --maxpar 12 > met\hm58_reference\radius_stdout.txt 2>&1
if errorlevel 1 exit /b 1
python hm58_reference_audit.py --mirror > met\hm58_reference\run.txt 2>&1
if errorlevel 1 exit /b 1
type met\hm58_reference\run.txt
python -c "from pathlib import Path; import subprocess; g=sorted(str(p) for p in Path('text_lit/graph').glob('Urban_Transportation_and_Air_Pollution_2018_Schulte_N_Venkat__HM58_full_*')); assert len(g)>=5,'Missing full-book graph products'; files=['hm58_reference_audit.py','run_HM58.cmd','met/hm58_reference','literature/READING_NOTES_v1.md','literature/METHOD_NOTES_v1.md']+g; subprocess.run(['git','add','-f','--',*files],check=True); rc=subprocess.run(['git','diff','--cached','--quiet','--',*files]).returncode; assert rc in [0,1]; subprocess.run(['git','commit','--only','-m','HM58 reference lineage and paired diagnostics; book graph; notes; current export verified','--',*files],check=True) if rc else print('No new scoped changes'); subprocess.run(['git','pull','--rebase','--autostash','origin','main'],check=True); subprocess.run(['git','push','origin','main'],check=True)"
if errorlevel 1 exit /b 1
endlocal
