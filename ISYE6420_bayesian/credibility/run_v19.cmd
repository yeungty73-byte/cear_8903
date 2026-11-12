@echo off
rem run_v19.cmd -- run from inside ISYE6420_bayesian\credibility (replaces the earlier run_v19.cmd; patch_v19.py and build_v19.py stay as unzipped before).
cd /d "%~dp0"
echo === 0. requirements for running the notebook
python -m pip install -q nbformat nbclient ipykernel
if errorlevel 1 goto fail
python -c "import nbformat, nbclient, ipykernel, numpy, scipy, pandas, matplotlib, pymc, arviz; print('OK: requirements present')"
if errorlevel 1 goto fail
echo === 1. shorten the two figures
python patch_v19.py
if errorlevel 1 goto fail
echo === 2. run the whole notebook in one kernel and store its outputs (20-25 minutes)
python run_notebook_v19.py
if errorlevel 1 goto fail
echo === 3. build v19 from v18
python build_v19.py
if errorlevel 1 goto fail
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v19.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v19.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v19.log
echo === 5. commit and push
git add patch_v19.py run_notebook_v19.py build_v19.py run_v19.cmd credibility_report_v19.tex ISYE6420_credibility_project.ipynb
git add -f fig_v18_numbers.json fig_K_bootstrap.pdf fig_shrinkage_holdout.pdf credibility_report_v19.log
if exist figs\fig_K_bootstrap.pdf git add -f figs\fig_K_bootstrap.pdf figs\fig_shrinkage_holdout.pdf
if exist credibility_report_v19.pdf git add -f credibility_report_v19.pdf
git commit -m "ISYE6420 credibility: report v19 (Figures 1-2 shorter, captions trimmed, independence assumption of the coverage test stated); notebook executed end to end with outputs stored"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
