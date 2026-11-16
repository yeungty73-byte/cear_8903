@echo off
rem run_v26.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping patch_v26.py, build_v26.py and this file there.
cd /d "%~dp0"
echo === 1. patch the Figure 1 cell
python patch_v26.py
if errorlevel 1 goto fail
echo === 2. run the whole notebook in one kernel and store its outputs (about 20 minutes)
python run_notebook_v19.py
if errorlevel 1 goto fail
echo === 3. build v26 from v25
python build_v26.py
if errorlevel 1 goto fail
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v26.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v26.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v26.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Float too large" /c:"Output written" credibility_report_v26.log
echo === 5. commit and push
git add patch_v26.py build_v26.py run_v26.cmd credibility_report_v26.tex ISYE6420_credibility_project.ipynb
git add -f fig_v20_numbers.json fig_K_bootstrap.pdf fig_shrinkage_holdout.pdf fig_pit_test.pdf credibility_report_v26.log
if exist figs\fig_K_bootstrap.pdf git add -f figs\fig_K_bootstrap.pdf figs\fig_shrinkage_holdout.pdf figs\fig_pit_test.pdf
if exist credibility_report_v26.pdf git add -f credibility_report_v26.pdf
git commit -m "ISYE6420 credibility: report v26 (class 89 as the kind of class on which the constant decides, after Klugman p.134; class 125 as its opposite; calibration statistic in Pearson form with N and the bars linked)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
