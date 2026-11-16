@echo off
rem run_v29.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping build_v29.py and this file there. Text only: the notebook is not rerun.
cd /d "%~dp0"
echo === 1. build v29 from v28
python build_v29.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v29.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v29.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v29.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Underfull .vbox" /c:"Float too large" /c:"Output written" credibility_report_v29.log
echo === 3. commit and push
git add build_v29.py run_v29.cmd credibility_report_v29.tex
git add -f credibility_report_v29.log
if exist credibility_report_v29.pdf git add -f credibility_report_v29.pdf
git commit -m "ISYE6420 credibility: report v29 (running head names the first section or subsection on each page; passages added since v24 recomposed into whole sentences; argument of 4.1(c) moved out of the result box)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
