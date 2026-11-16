@echo off
rem run_v30.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping build_v30.py and this file there. Text only: the notebook is not rerun.
cd /d "%~dp0"
echo === 1. build v30 from v29
python build_v30.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v30.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v30.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v30.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Underfull .vbox" /c:"Float too large" /c:"Output written" credibility_report_v30.log
echo === 3. commit and push
git add build_v30.py run_v30.cmd credibility_report_v30.tex
git add -f credibility_report_v30.log
if exist credibility_report_v30.pdf git add -f credibility_report_v30.pdf
git commit -m "ISYE6420 credibility: report v30 (reading of the PIT bars moved into the caption of Figure 3; remaining X-not-Y contrasts rewritten as stated relations)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
