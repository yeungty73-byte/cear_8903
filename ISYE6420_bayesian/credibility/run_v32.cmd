@echo off
rem run_v32.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping patch_v32.py, build_v32.py and this file there.
cd /d "%~dp0"
echo === 1. patch the calibration cell (Figure 3 redrawn)
python patch_v32.py
if errorlevel 1 goto fail
echo === 2. run the whole notebook in one kernel and store its outputs (about 20 minutes)
python run_notebook_v19.py
if errorlevel 1 goto fail
echo === 3. build v32 from v31
python build_v32.py
if errorlevel 1 goto fail
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v32.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v32.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v32.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Float too large" /c:"Output written" credibility_report_v32.log
echo === 5. commit and push
git add patch_v32.py build_v32.py run_v32.cmd credibility_report_v32.tex ISYE6420_credibility_project.ipynb
git add -f fig_v20_numbers.json fig_K_bootstrap.pdf fig_shrinkage_holdout.pdf fig_pit_test.pdf credibility_report_v32.log
if exist figs\fig_K_bootstrap.pdf git add -f figs\fig_K_bootstrap.pdf figs\fig_shrinkage_holdout.pdf figs\fig_pit_test.pdf
if exist credibility_report_v32.pdf git add -f credibility_report_v32.pdf
git commit -m "ISYE6420 credibility: report v32 (Figure 3 prints its three tests in each panel and its caption defines them; the text keeps formulation and decision; two sentences rebuilt with the condition leading)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
