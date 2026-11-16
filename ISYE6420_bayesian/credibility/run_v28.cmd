@echo off
rem run_v28.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping patch_v28.py, build_v28.py and this file there.
cd /d "%~dp0"
echo === 1. patch the calibration cell
python patch_v28.py
if errorlevel 1 goto fail
echo === 2. run the whole notebook in one kernel and store its outputs (about 20 minutes)
python run_notebook_v19.py
if errorlevel 1 goto fail
echo === 3. build v28 from v27
python build_v28.py
if errorlevel 1 goto fail
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v28.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v28.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v28.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Float too large" /c:"Output written" credibility_report_v28.log
echo === 5. commit and push
git add patch_v28.py build_v28.py run_v28.cmd credibility_report_v28.tex ISYE6420_credibility_project.ipynb
git add -f fig_v20_numbers.json fig_K_bootstrap.pdf fig_shrinkage_holdout.pdf fig_pit_test.pdf credibility_report_v28.log
if exist figs\fig_K_bootstrap.pdf git add -f figs\fig_K_bootstrap.pdf figs\fig_shrinkage_holdout.pdf figs\fig_pit_test.pdf
if exist credibility_report_v28.pdf git add -f credibility_report_v28.pdf
git commit -m "ISYE6420 credibility: report v28 (Figure 3 read by shape: end bars for dispersion, share above one half for the centre, each against its simulated reference)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
