@echo off
rem run_v22.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping build_v22.py and this file there. Text only: the notebook is not rerun.
cd /d "%~dp0"
echo === 1. build v22 from v21
python build_v22.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v22.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v22.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v22.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Underfull .vbox" /c:"Float too large" /c:"Output written" credibility_report_v22.log
echo === 3. commit and push
git add build_v22.py run_v22.cmd credibility_report_v22.tex
git add -f credibility_report_v22.log
if exist credibility_report_v22.pdf git add -f credibility_report_v22.pdf
git commit -m "ISYE6420 credibility: report v22 (states that no cell with positive payroll leaves any reported posterior; deletion and truncation are diagnostics of the moment estimator; two-term variance finding tied to M4)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
