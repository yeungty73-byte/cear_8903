@echo off
rem run_v15.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v15.zip there.
cd /d "%~dp0"
echo === 1. patch the PyMC cell
python fix_pymc_cell_v15.py
if errorlevel 1 goto fail
echo === 2. PyMC cross-check of M3 (about two minutes)
if exist pymc_check_output.txt del pymc_check_output.txt
python pymc_check.py
echo === 3. build v15 from v14
python build_v15.py
if errorlevel 1 goto fail
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v15.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v15.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v15.log
echo === 5. commit and push
git add fix_pymc_cell_v15.py build_v15.py run_v15.cmd credibility_report_v15.tex ISYE6420_credibility_project.ipynb
git add -f pymc_check_output.txt credibility_report_v15.log
if exist credibility_report_v15.pdf git add -f credibility_report_v15.pdf
git commit -m "ISYE6420 credibility: report v15 (PyMC cross-check of M3 reported in section 4); PyMC cell reads ArviZ 1.x output"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
