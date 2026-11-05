@echo off
REM RUN_HN17.cmd -- pull, self-test, reading graph+radius, run HN-M40 locally, push. Carte blanche push per standing directive.
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
git -c core.pager=cat pull --rebase --autostash origin main || goto :fail
python -W ignore hh_lowwind_afternoon_v1.py --selftest || goto :fail
if not exist text_lit\graph mkdir text_lit\graph
python hh_reading_graph.py "text_lit\repo\venkatram2013_excerpt.txt" --terms "ground-level concentration;line source;near surface;random spread state;plume state;wind speed;mean plume height;eddy diffusivity;surface layer;Prairie Grass;Idaho Falls;factor of two;underestimated;sigma_z;sigma_y;coupled variables;travel time;Lagrangian time scale;noise barrier;roadway;receptor;emission rate;unstable conditions;neutral conditions;mixed layer height" --seed "low wind;meander;effective velocity;sigma_v;friction velocity;Monin-Obukhov length;stable conditions;plume spread" --tag HN40 --root text_lit --klocal 30 > met\HN_tensor_topology_v1\reading_graph_HN40.txt 2>&1
python hh_reading_radius.py "text_lit\repo\venkatram2013_excerpt.txt" --tag HN40 --seed "low wind;meander;effective velocity;sigma_v;friction velocity;Monin-Obukhov length;stable conditions;plume spread" --root text_lit --cover 0.8 > met\HN_tensor_topology_v1\reading_radius_HN40.txt 2>&1
python -W ignore hh_lowwind_afternoon_v1.py --panel hh_hourly_v2.csv --tada "open_data\000000510107-051-0107.csv" "open_data\000000510649-051-0649.csv" --out met\HN_tensor_topology_v1\lowwind_afternoon_v1.json --draws 300 > met\HN_tensor_topology_v1\run_stdout_lowwind_v1.txt 2>&1 || goto :fail
type met\HN_tensor_topology_v1\run_stdout_lowwind_v1.txt
git add met\HN_tensor_topology_v1\lowwind_afternoon_v1.json met\HN_tensor_topology_v1\run_stdout_lowwind_v1.txt met\HN_tensor_topology_v1\reading_graph_HN40.txt met\HN_tensor_topology_v1\reading_radius_HN40.txt text_lit\graph\venkatram2013_excerpt__HN40_*
git commit -m "HN-M40: low-wind afternoon Hudson contrast, empirical run" || goto :fail
git push origin main || goto :fail
git rev-parse HEAD
echo DONE & goto :eof
:fail
echo STOPPED -- inspect the last message; nothing force-pushed.
