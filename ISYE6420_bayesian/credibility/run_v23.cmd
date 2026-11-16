@echo off
rem run_v23.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping build_v23.py and this file there. Text only: the notebook is not rerun.
cd /d "%~dp0"
echo === 1. build v23 from v22
python build_v23.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v23.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v23.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v23.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Underfull .vbox" /c:"Float too large" /c:"Output written" credibility_report_v23.log
echo === 3. commit and push
git add build_v23.py run_v23.cmd credibility_report_v23.tex
git add -f credibility_report_v23.log
if exist credibility_report_v23.pdf git add -f credibility_report_v23.pdf
git commit -m "ISYE6420 credibility: report v23 (deletion as a diagnostic warranted by Cook 1977 and Klugman 1992 p.141; class 125 cell checked against the printed appendix)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
