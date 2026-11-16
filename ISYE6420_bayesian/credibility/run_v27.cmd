@echo off
rem run_v27.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping build_v27.py and this file there. Text only: the notebook is not rerun.
cd /d "%~dp0"
echo === 1. build v27 from v26
python build_v27.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v27.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v27.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v27.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Underfull .vbox" /c:"Float too large" /c:"Output written" credibility_report_v27.log
echo === 3. commit and push
git add build_v27.py run_v27.cmd credibility_report_v27.tex
git add -f credibility_report_v27.log
if exist credibility_report_v27.pdf git add -f credibility_report_v27.pdf
git commit -m "ISYE6420 credibility: report v27 (Czado, Gneiting and Held 2009 quoted as printed: number of bins, formal tests, intervals for counts, ranked probability score)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
