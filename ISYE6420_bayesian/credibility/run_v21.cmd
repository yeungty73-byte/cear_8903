@echo off
rem run_v21.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping patch_v21.py, build_v21.py and this file there.
cd /d "%~dp0"
echo === 1. patch the Figure 2 cell
python patch_v21.py
if errorlevel 1 goto fail
echo === 2. run the whole notebook in one kernel and store its outputs (about 25 minutes)
python run_notebook_v19.py
if errorlevel 1 goto fail
echo === 3. build v21 from v20
python build_v21.py
if errorlevel 1 goto fail
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v21.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v21.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v21.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Underfull .vbox" /c:"Float too large" /c:"Output written" credibility_report_v21.log
echo === 5. commit and push
git add patch_v21.py build_v21.py run_v21.cmd credibility_report_v21.tex ISYE6420_credibility_project.ipynb
git add -f fig_v20_numbers.json fig_K_bootstrap.pdf fig_shrinkage_holdout.pdf fig_pit_test.pdf credibility_report_v21.log
if exist figs\fig_K_bootstrap.pdf git add -f figs\fig_K_bootstrap.pdf figs\fig_shrinkage_holdout.pdf figs\fig_pit_test.pdf
if exist credibility_report_v21.pdf git add -f credibility_report_v21.pdf
git commit -m "ISYE6420 credibility: report v21 (one-column tables may float, float separations reduced; Figure 2 panel names clear of data; median log ratios restored to the Figure 2 caption)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
