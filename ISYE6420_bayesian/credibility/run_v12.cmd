@echo off
rem run_v12.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v12.zip there. Close Excel first if the CSV is open.
cd /d "%~dp0"
echo === 1. build v12 from v11
python build_v12.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v12.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v12.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v12.log
echo === 3. commit and push
git add build_v12.py run_v12.cmd run_notebook_v12.cmd credibility_report_v12.tex ISYE6420_credibility_project.ipynb NOTES_20261111e.md extension_results_v12.csv
git add -f credibility_report_v12.log
if exist credibility_report_v12.pdf git add -f credibility_report_v12.pdf
git commit -m "ISYE6420 credibility: report v12 (class-dispersion model converged, calibration for every extension, source pinpoints); notebook sections 11-12"
git pull --rebase --autostash
git push
goto end
:fail
echo BUILD ABORTED - nothing further was run or committed. Paste the ABORT line above.
:end
