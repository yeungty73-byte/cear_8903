@echo off
rem run_v8.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v8.zip there.
cd /d "%~dp0"
echo === 1. build v8 from v7
python build_v8.py
if errorlevel 1 goto fail
echo === 2. regenerate the two figures with the simulated calibration test (two to three minutes)
python -u credibility_ds2_figs.py klugman1992_dataset2_wc_frequency.csv figs > credibility_ds2_figs_run.txt 2>&1
type credibility_ds2_figs_run.txt
echo === 3. compile
pdflatex -interaction=nonstopmode credibility_report_v8.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v8.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v8.log
echo === 4. commit and push
git add build_v8.py run_v8.cmd credibility_report_v8.tex credibility_ds2_figs.py credibility_ds2_figs_run.txt
git add -f credibility_report_v8.log figs\fig_pit_test.pdf figs\fig_K_bootstrap.pdf
if exist credibility_report_v8.pdf git add -f credibility_report_v8.pdf
git commit -m "ISYE6420 credibility: report v8 (exact Monte Carlo calibration test in place of the chi-square approximation), figure script v3"
git pull --rebase --autostash
git push
goto end
:fail
echo BUILD ABORTED - nothing was built, compiled or committed. Paste the ABORT line above.
:end
