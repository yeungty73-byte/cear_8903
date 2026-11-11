@echo off
rem run_v11.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v11.zip there.
cd /d "%~dp0"
echo === 1. build v11 from v10
python build_v11.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v11.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v11.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v11.log
echo === 3. commit and push (close anything that has the CSV open first)
git add build_v11.py run_v11.cmd credibility_report_v11.tex ISYE6420_credibility_project.ipynb NOTES_20261111d.md extension_results_v11.csv
git add -f credibility_report_v11.log
if exist credibility_report_v11.pdf git add -f credibility_report_v11.pdf
git commit -m "ISYE6420 credibility: report v11 (year effect, payroll covariate, contamination, class-dispersion check); notebook sections 11-12"
git pull --rebase --autostash
git push
goto end
:fail
echo BUILD ABORTED - nothing further was run or committed. Paste the ABORT line above.
:end
