@echo off
REM RUN_HN27.cmd -- replaces RUN_HN26.cmd (HN-M78). Pull; drop the 19 CRLF/autostash entries one per line, leaving stash@{19} "prebuild"; list. No analytics.
cd /d "C:\Users\TimothyLeung\cear_8903_repo"
git -c core.pager=cat pull --rebase --autostash origin main
git -c core.pager=cat stash list
for /l %%i in (1,1,19) do git stash drop stash@{0}
git -c core.pager=cat stash list
echo DONE -- expected remaining: a single "On main: prebuild" entry (plus any new autostash from the pull above; drop it too if it names only T39F files)
