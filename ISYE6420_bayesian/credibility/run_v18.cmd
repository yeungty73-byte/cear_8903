@echo off
rem run_v18.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v18.zip there.
cd /d "%~dp0"
echo === 1. rewrite three notebook cells
python patch_figs_v18.py
if errorlevel 1 goto fail
echo === 2. redraw Figures 1 and 2 (a few minutes)
if exist fig_v18_numbers.json del fig_v18_numbers.json
python figs_v18.py > figs_v18_log.txt
findstr /b /c:"Figure" /c:"S96" /c:"copied" /c:"  " figs_v18_log.txt
echo === 3. build v18 from v17
python build_v18.py
if errorlevel 1 goto fail
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v18.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v18.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v18.log
echo === 5. commit and push
git add patch_figs_v18.py figs_v18.py build_v18.py run_v18.cmd credibility_report_v18.tex ISYE6420_credibility_project.ipynb
git add -f fig_v18_numbers.json figs_v18_log.txt fig_K_bootstrap.pdf fig_shrinkage_holdout.pdf credibility_report_v18.log
if exist figs\fig_K_bootstrap.pdf git add -f figs\fig_K_bootstrap.pdf figs\fig_shrinkage_holdout.pdf
if exist credibility_report_v18.pdf git add -f credibility_report_v18.pdf
git commit -m "ISYE6420 credibility: report v18 (Figure 1 as densities with S96; Figure 2 with every estimator and a coverage test of every forecast)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
