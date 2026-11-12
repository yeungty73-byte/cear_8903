@echo off
rem run_v20.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping patch_v20.py, build_v20.py and this file there.
cd /d "%~dp0"
echo === 0. requirements for running the notebook
python -m pip install -q nbformat nbclient ipykernel
if errorlevel 1 goto fail
python -c "import nbformat, nbclient, ipykernel, numpy, scipy, pandas, matplotlib, pymc, arviz; print('OK: requirements present')"
if errorlevel 1 goto fail
if not exist run_notebook_v19.py (echo ABORT: run_notebook_v19.py is missing from this folder& goto fail)
echo === 1. patch the notebook (figures, added checks, PyMC comparison)
python patch_v20.py
if errorlevel 1 goto fail
echo === 2. run the whole notebook in one kernel and store its outputs (about 30 minutes)
python run_notebook_v19.py
if errorlevel 1 goto fail
echo === 3. build v20 from v19
python build_v20.py
if errorlevel 1 goto fail
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v20.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v20.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v20.log
echo === 5. commit and push
git add patch_v20.py build_v20.py run_v20.cmd credibility_report_v20.tex ISYE6420_credibility_project.ipynb
git add -f fig_v20_numbers.json fig_K_bootstrap.pdf fig_shrinkage_holdout.pdf fig_pit_test.pdf credibility_report_v20.log
if exist figs\fig_K_bootstrap.pdf git add -f figs\fig_K_bootstrap.pdf figs\fig_shrinkage_holdout.pdf figs\fig_pit_test.pdf
if exist credibility_report_v20.pdf git add -f credibility_report_v20.pdf
git commit -m "ISYE6420 credibility: report v20 (Figure 2A one panel per estimator; coverage judged against a simulated reference; Figure 1 unclipped; Figure 3 caption from the notebook; numbers of Sections 4, 6.2 and 7 read from the notebook; PyMC comparison computed)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
