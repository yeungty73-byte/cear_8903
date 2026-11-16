@echo off
rem run_v25.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping patch_v25.py, build_v25.py and this file there.
cd /d "%~dp0"
echo === 1. patch the Figure 1 cell
python patch_v25.py
if errorlevel 1 goto fail
echo === 2. run the whole notebook in one kernel and store its outputs (about 25 minutes)
python run_notebook_v19.py
if errorlevel 1 goto fail
echo === 3. build v25 from v24
python build_v25.py
if errorlevel 1 goto fail
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v25.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v25.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v25.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Underfull .vbox" /c:"Float too large" /c:"Output written" credibility_report_v25.log
echo === 5. commit and push
git add patch_v25.py build_v25.py run_v25.cmd credibility_report_v25.tex ISYE6420_credibility_project.ipynb
git add -f fig_v20_numbers.json fig_K_bootstrap.pdf fig_shrinkage_holdout.pdf fig_pit_test.pdf credibility_report_v25.log
if exist figs\fig_K_bootstrap.pdf git add -f figs\fig_K_bootstrap.pdf figs\fig_shrinkage_holdout.pdf figs\fig_pit_test.pdf
if exist credibility_report_v25.pdf git add -f credibility_report_v25.pdf
git commit -m "ISYE6420 credibility: report v25 (too much shrinkage given a measure on year 7, with the share resting on class 89; Klugman's 111.34 on Figure 1; microtype 15/40)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
