@echo off
rem run_v24.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping build_v24.py and this file there. Text only: the notebook is not rerun.
cd /d "%~dp0"
echo === 1. build v24 from v23
python build_v24.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v24.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v24.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v24.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Underfull .vbox" /c:"Float too large" /c:"Output written" credibility_report_v24.log
echo === 3. commit and push
git add build_v24.py run_v24.cmd credibility_report_v24.tex
git add -f credibility_report_v24.log
if exist credibility_report_v24.pdf git add -f credibility_report_v24.pdf
git commit -m "ISYE6420 credibility: report v24 (deletion argued from the estimator and its cost; 130 classes and 767 cells tied to Klugman p.125 and Scollnik p.142; prior work corrected for Klugman's 111.34 and reported intervals)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
