@echo off
rem run_v7.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v7.zip there.
cd /d "%~dp0"
echo === 1. restore the real v5 source from the remote
git fetch origin
git checkout origin/main -- credibility_report_v5.tex
echo === 2. build v7 and repair the figure script
python build_v7.py
if errorlevel 1 goto fail
echo === 3. regenerate the two figures (about one minute)
python -u credibility_ds2_figs.py klugman1992_dataset2_wc_frequency.csv figs > credibility_ds2_figs_run.txt 2>&1
type credibility_ds2_figs_run.txt
echo === 4. compile
pdflatex -interaction=nonstopmode credibility_report_v7.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v7.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v7.log
echo === 5. commit and push
git add build_v7.py run_v7.cmd credibility_report_v5.tex credibility_report_v7.tex credibility_ds2_figs.py credibility_ds2_figs_run.txt
git add -f credibility_report_v7.log figs\fig_pit_test.pdf figs\fig_K_bootstrap.pdf
if exist credibility_report_v7.pdf git add -f credibility_report_v7.pdf
git commit -m "ISYE6420 credibility: report v7 (citations incl. Buhlmann-Straub 1970 at source, Meyers 1984, PPC, R-hat, bootstrap), figure script repaired"
git pull --rebase --autostash
git push
goto end
:fail
echo BUILD ABORTED - nothing was built, compiled or committed. Paste the ABORT line above.
:end
