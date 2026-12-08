@echo off
rem run_v37.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping build_v37.py and this file there. Text only: the notebook is not rerun.
cd /d "%~dp0"
echo === 1. build v37 from v36
python build_v37.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v37.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v37.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v37.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Float too large" /c:"Output written" credibility_report_v37.log
echo === 3. commit and push
git add build_v37.py run_v37.cmd credibility_report_v37.tex
git add -f credibility_report_v37.log
if exist credibility_report_v37.pdf git add -f credibility_report_v37.pdf
git commit -m "ISYE6420 credibility: report v37 (dyslexia-induced hyphenated in the page 1 footnote)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
