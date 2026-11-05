@echo off
REM RUN_HN18.cmd -- pull, self-test v1.1, support audit, design ladder (HN-M43), push. Carte blanche push per standing directive.
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
git -c core.pager=cat pull --rebase --autostash origin main || goto :fail
python -W ignore hh_lowwind_afternoon_v11.py --selftest || goto :fail
python -W ignore hh_lowwind_afternoon_v11.py --audit --panel hh_hourly_v2.csv --tada "open_data\000000510107-051-0107.csv" "open_data\000000510649-051-0649.csv" > met\HN_tensor_topology_v1\run_stdout_lowwind_audit_v11.txt 2>&1 || goto :fail
type met\HN_tensor_topology_v1\run_stdout_lowwind_audit_v11.txt
python -W ignore hh_lowwind_afternoon_v11.py --ladder --draws 300 --panel hh_hourly_v2.csv --tada "open_data\000000510107-051-0107.csv" "open_data\000000510649-051-0649.csv" > met\HN_tensor_topology_v1\run_stdout_lowwind_ladder_v11.txt 2>&1 || goto :fail
type met\HN_tensor_topology_v1\run_stdout_lowwind_ladder_v11.txt
git add met\HN_tensor_topology_v1\lowwind_support_audit_v11.json met\HN_tensor_topology_v1\lowwind_afternoon_v11.json met\HN_tensor_topology_v1\run_stdout_lowwind_audit_v11.txt met\HN_tensor_topology_v1\run_stdout_lowwind_ladder_v11.txt
git commit -m "HN-M43: low-wind afternoon support audit and design ladder, empirical run" || goto :fail
git push origin main || goto :fail
git rev-parse HEAD
echo DONE & goto :eof
:fail
echo STOPPED -- inspect the last message; nothing force-pushed.
