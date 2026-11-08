@echo off
REM RUN_HN26.cmd -- pull; show and drop the CRLF-only stashes accumulated 2026-11-05..06; no analytics (t_v1.1 follows in HN27).
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
git -c core.pager=cat pull --rebase --autostash origin main || goto :fail
git -c core.pager=cat stash list
for /l %%i in (0,1,8) do (
  git -c core.pager=cat stash show --stat stash@{0} >nul 2>&1 && (
    echo --- stash@{0} ---
    git -c core.pager=cat stash show --stat stash@{0} | findstr /v "T39F inventory_delta_T39F" | findstr /v "files changed" | findstr /r "." && (echo KEPT: stash@{0} touches a non-T39F file & goto :next) || (git stash drop stash@{0})
  )
  :next
)
git -c core.pager=cat stash list
echo DONE
goto :eof
:fail
echo STOPPED -- inspect the last message.
