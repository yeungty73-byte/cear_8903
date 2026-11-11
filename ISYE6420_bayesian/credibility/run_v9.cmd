@echo off
rem run_v9.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v9.zip there.
cd /d "%~dp0"
echo === 1. build v9 from v8
python build_v9.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v9.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v9.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v9.log
echo === 3. build the notebook and execute it as a test (about ten minutes)
python make_notebook.py
if errorlevel 1 goto fail
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=3600 ISYE6420_credibility_project.ipynb
if errorlevel 1 (echo NOTEBOOK EXECUTION FAILED - see the message above) else (echo NOTEBOOK EXECUTED WITHOUT ERROR)
findstr /c:"section 1 not run" /c:"hh_style audit" /c:"M3 minus M2" ISYE6420_credibility_project.ipynb
echo === 4. submission bundle: notebook, data, and the two files section 1 needs
if exist ..\..\hh_style.py copy /y ..\..\hh_style.py hh_style.py > nul
powershell -NoProfile -Command "$f=@('ISYE6420_credibility_project.ipynb','klugman1992_dataset2_wc_frequency.csv','credibility_ds2.py'); if(Test-Path 'hh_style.py'){$f+='hh_style.py'}; Compress-Archive -Path $f -DestinationPath 'ISYE6420_project_code.zip' -Force; 'bundle: ISYE6420_project_code.zip'"
if exist ..\..\hh_style.py del hh_style.py
echo === 5. commit and push
git add build_v9.py make_notebook.py run_v9.cmd credibility_ds2_addendum.py credibility_report_v9.tex ISYE6420_credibility_project.ipynb ISYE6420_project_code.zip
git add -f credibility_report_v9.log
if exist credibility_report_v9.pdf git add -f credibility_report_v9.pdf
git commit -m "ISYE6420 credibility: report v9 (term links, local timing, Buhlmann-Straub p. 116), reproducibility notebook and code bundle"
git pull --rebase --autostash
git push
goto end
:fail
echo BUILD ABORTED - nothing further was run or committed. Paste the ABORT line above.
:end
