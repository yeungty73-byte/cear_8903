@echo off
rem run_v36.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping build_v36.py and this file there. Text only: the notebook is not rerun.
cd /d "%~dp0"
echo === 1. build v36 from v35
python build_v36.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v36.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v36.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v36.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Float too large" /c:"Output written" credibility_report_v36.log
echo === 3. commit and push
git add build_v36.py run_v36.cmd credibility_report_v36.tex
git add -f credibility_report_v36.log
if exist credibility_report_v36.pdf git add -f credibility_report_v36.pdf
git commit -m "ISYE6420 credibility: report v36 (wall time from the latest run; class 89 share in Table 8 agrees with the printed row; Figure 1 caption notes the covered ring)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
