@echo off
rem run_v17.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v17.zip there.
cd /d "%~dp0"
echo === 1. rewrite the two figure cells
python patch_figs_v17.py
if errorlevel 1 goto fail
echo === 2. redraw Figures 1 and 2 (a few minutes)
if exist fig_v17_numbers.json del fig_v17_numbers.json
python figs_v17.py
echo === 3. build v17 from v16
python build_v17.py
if errorlevel 1 goto fail
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v17.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v17.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v17.log
echo === 5. commit and push
git add patch_figs_v17.py figs_v17.py build_v17.py run_v17.cmd credibility_report_v17.tex ISYE6420_credibility_project.ipynb
git add -f fig_v17_numbers.json fig_K_bootstrap.pdf fig_shrinkage_holdout.pdf credibility_report_v17.log
if exist figs\fig_K_bootstrap.pdf git add -f figs\fig_K_bootstrap.pdf figs\fig_shrinkage_holdout.pdf
if exist credibility_report_v17.pdf git add -f credibility_report_v17.pdf
git commit -m "ISYE6420 credibility: report v17 (Figures 1 and 2 redrawn with all models; captions rebuilt from the figures' own numbers)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
