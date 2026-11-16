@echo off
rem run_v31.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping build_v31.py and this file there. Text only: the notebook is not rerun.
cd /d "%~dp0"
echo === 1. build v31 from v30
python build_v31.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v31.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v31.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v31.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Underfull .vbox" /c:"Float too large" /c:"Output written" credibility_report_v31.log
echo === 3. commit and push
git add build_v31.py run_v31.cmd credibility_report_v31.tex
git add -f credibility_report_v31.log
if exist credibility_report_v31.pdf git add -f credibility_report_v31.pdf
git commit -m "ISYE6420 credibility: report v31 (bin, bar, index and height named once each in the calibration test and Figure 3; sentences of 4.1, 6 and 7 compounded more tightly; font shrink 46)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
