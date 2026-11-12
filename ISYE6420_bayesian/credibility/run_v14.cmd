@echo off
rem run_v14.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v14.zip there.
cd /d "%~dp0"
echo === 1. build v14 from v13
python build_v14.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v14.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v14.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v14.log
echo === 3. PyMC cross-check of M3
python pymc_check.py
echo === 4. commit and push
git add build_v14.py pymc_check.py run_v14.cmd credibility_report_v14.tex
if exist pymc_check_output.txt git add -f pymc_check_output.txt
git add -f credibility_report_v14.log
if exist credibility_report_v14.pdf git add -f credibility_report_v14.pdf
git commit -m "ISYE6420 credibility: report v14 (microtype expansion, linked limits, extensions paragraph tightened); PyMC check runs on Windows"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
