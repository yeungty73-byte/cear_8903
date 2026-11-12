@echo off
rem run_v16.cmd -- run from inside ISYE6420_bayesian\credibility after unzipping isye_cred_v16.zip there.
cd /d "%~dp0"
python build_v16.py
if errorlevel 1 goto end
pdflatex -interaction=nonstopmode credibility_report_v16.tex > knit_pass1.txt
pdflatex -interaction=nonstopmode credibility_report_v16.tex > knit_pass2.txt
findstr /r /c:"^!" /c:"Overfull" /c:"undefined" /c:"Output written" credibility_report_v16.log
git add build_v16.py run_v16.cmd credibility_report_v16.tex
git add -f credibility_report_v16.log
if exist credibility_report_v16.pdf git add -f credibility_report_v16.pdf
git commit -m "ISYE6420 credibility: report v16 (model names in captions coloured and linked)"
git pull --rebase --autostash
git push
:end
