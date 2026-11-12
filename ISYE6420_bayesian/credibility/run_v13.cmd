@echo off
rem run_v13.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v13.zip there.
cd /d "%~dp0"
echo === 1. build v13 from v12
python build_v13.py
if errorlevel 1 goto fail
echo === 2. notebook: embed data and style file, append the PyMC cell
python add_cells_v13.py
if errorlevel 1 goto fail
echo === 3. compile
pdflatex -interaction=nonstopmode credibility_report_v13.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v13.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v13.log
echo === 4. PyMC cross-check of M3 (several minutes)
python pymc_check.py
echo === 5. commit and push
git add build_v13.py add_cells_v13.py pymc_check.py run_v13.cmd credibility_report_v13.tex ISYE6420_credibility_project.ipynb
if exist pymc_check_output.txt git add -f pymc_check_output.txt
git add -f credibility_report_v13.log
if exist credibility_report_v13.pdf git add -f credibility_report_v13.pdf
git commit -m "ISYE6420 credibility: report v13 (extensions table captioned and cited); notebook self-contained; PyMC cross-check of M3"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
