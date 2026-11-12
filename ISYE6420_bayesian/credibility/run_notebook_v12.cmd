@echo off
rem run_notebook_v12.cmd -- optional. Executes the whole notebook top to bottom in one kernel (roughly 20 minutes) and commits the executed copy.
cd /d "%~dp0"
jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=-1 --output ISYE6420_credibility_project_executed.ipynb ISYE6420_credibility_project.ipynb
if errorlevel 1 goto fail
move /y ISYE6420_credibility_project_executed.ipynb ISYE6420_credibility_project.ipynb
git add ISYE6420_credibility_project.ipynb
git commit -m "ISYE6420 credibility: notebook executed top to bottom in one kernel"
git pull --rebase --autostash
git push
goto end
:fail
echo NOTEBOOK RUN FAILED - the shipped notebook is unchanged. Paste the last 30 lines above.
:end
