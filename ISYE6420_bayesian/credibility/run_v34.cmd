@echo off
rem run_v34.cmd -- run from inside ISYE6420_bayesian\credibility, after unzipping patch_v34.py and this file there. Figure 3 only; the text of v34 is that of v33.
cd /d "%~dp0"
echo === 1. patch the tick labels of Figure 3
python patch_v34.py
if errorlevel 1 goto fail
echo === 2. run the whole notebook in one kernel and store its outputs (about 20 minutes)
python run_notebook_v19.py
if errorlevel 1 goto fail
echo === 3. v34 is v33 with the redrawn figure
copy /y credibility_report_v33.tex credibility_report_v34.tex > nul
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v34.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v34.tex > knit_pass2.txt
pdflatex -interaction=nonstopmode credibility_report_v34.tex > knit_pass3.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Float too large" /c:"Output written" credibility_report_v34.log
echo === 5. commit and push
git add patch_v34.py run_v34.cmd credibility_report_v34.tex ISYE6420_credibility_project.ipynb
git add -f fig_v20_numbers.json fig_K_bootstrap.pdf fig_shrinkage_holdout.pdf fig_pit_test.pdf credibility_report_v34.log
if exist figs\fig_K_bootstrap.pdf git add -f figs\fig_K_bootstrap.pdf figs\fig_shrinkage_holdout.pdf figs\fig_pit_test.pdf
if exist credibility_report_v34.pdf git add -f credibility_report_v34.pdf
git commit -m "ISYE6420 credibility: report v34 (Figure 3 tick labels no longer collide between panels; text unchanged from v33)"
git pull --rebase --autostash
git push
goto end
:fail
echo ABORTED - nothing further was run or committed. Paste the line above.
:end
