@echo off
rem run_v35.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping build_v35.py and this file there. Text and float placement only: the notebook is not rerun.
cd /d "%~dp0"
echo === 1. build v35 from v34
python build_v35.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v35.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v35.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v35.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Float too large" /c:"Output written" credibility_report_v35.log
echo === 3. commit and push
git add build_v35.py run_v35.cmd credibility_report_v35.tex
git add -f credibility_report_v35.log
if exist credibility_report_v35.pdf git add -f credibility_report_v35.pdf
git commit -m "ISYE6420 credibility: report v35 (insurer's implication stated in exposure; Table 8 read at the observed level; least year-7 error stated; effective sample sizes for M3 and PyMC; Figures 1 and 3 nearer their text)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
