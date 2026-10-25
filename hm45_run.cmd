@echo off
setlocal
cd /d C:\Users\TimothyLeung\cear_8903_repo
set PYTHONIOENCODING=utf-8
python hm45_weather.py --selftest > hm45_selftest_stdout.txt 2>&1
if errorlevel 1 goto failed
python hm45_weather.py --B 2000 > hm45_stdout.txt 2>&1
if errorlevel 1 goto failed
python hm45_weather.py --apply > hm45_apply_stdout.txt 2>&1
if errorlevel 1 goto failed
python hh_tex_hygiene.py > hm45_hygiene_pass1.txt 2>&1
if errorlevel 1 goto failed
pdflatex -interaction=nonstopmode -halt-on-error hh_preliminary_analysis.tex > hm45_compile_pass1.txt 2>&1
if errorlevel 1 goto failed
python hh_tex_hygiene.py > hm45_hygiene_pass2.txt 2>&1
if errorlevel 1 goto failed
pdflatex -interaction=nonstopmode -halt-on-error hh_preliminary_analysis.tex > hm45_compile_pass2.txt 2>&1
if errorlevel 1 goto failed
findstr /i /c:"Warning" /c:"Overfull" /c:"Undefined" /c:"Error" hh_preliminary_analysis.log > hm45_warnings.txt
type hm45_apply_stdout.txt
type hm45_warnings.txt
echo Fit and two-pass compile completed. Publication is NOT automatic.
echo Inspect hm45_stdout.txt, hm45_warnings.txt and the compiled PDF before publication.
exit /b 0
:failed
echo HM45 stopped at a failed stage. Do not publish or mirror. Inspect the most recent hm45 log.
exit /b 1
