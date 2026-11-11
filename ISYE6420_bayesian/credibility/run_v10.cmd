@echo off
rem run_v10.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v10.zip there.
cd /d "%~dp0"
echo === 1. build v10 from v9
python build_v10.py
if errorlevel 1 goto fail
echo === 2. compile
pdflatex -interaction=nonstopmode credibility_report_v10.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v10.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v10.log
echo === 3. commit and push (the notebook and the data text file came in the zip)
git rm -q --ignore-unmatch ISYE6420_project_code.zip
git add build_v10.py run_v10.cmd credibility_report_v10.tex ISYE6420_credibility_project.ipynb klugman1992_dataset2_wc_frequency.txt
git add -f credibility_report_v10.log
if exist credibility_report_v10.pdf git add -f credibility_report_v10.pdf
git commit -m "ISYE6420 credibility: self-contained executed notebook, data as txt, report v10 (M4 with both variance terms)"
git pull --rebase --autostash
git push
goto end
:fail
echo BUILD ABORTED - nothing further was run or committed. Paste the ABORT line above.
:end
