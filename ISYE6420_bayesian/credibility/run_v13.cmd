@echo off
rem run_v13.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v13.zip there.
cd /d "%~dp0"
echo === 1. build v13 from v12
python build_v13.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v13.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v13.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v13.log
echo === 3. commit and push
git add build_v13.py run_v13.cmd credibility_report_v13.tex
git add -f credibility_report_v13.log
if exist credibility_report_v13.pdf git add -f credibility_report_v13.pdf
git commit -m "ISYE6420 credibility: report v13 (extensions table numbered, captioned and cited)"
git pull --rebase --autostash
git push
goto end
:fail
echo BUILD ABORTED - nothing further was run or committed. Paste the ABORT line above.
:end
