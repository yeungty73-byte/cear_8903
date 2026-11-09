
## READING_NOTES add EA -- 2026-10-18 11:15 CDT (12:15 EDT) (CEAR v1.0.29)  [private]

No new corpus text this turn (the five wish-list PDFs are still to be placed in literature\ and converted).
Tooling reading, from the conda documentation and issue tracker (web): conda init writes an AutoRun value under
HKCU\Software\Microsoft\Command Processor for cmd.exe; a stale or recursive AutoRun is the documented cause of cmd windows that
flash or loop, and 'conda init --reverse' or 'reg delete ... /v AutoRun /f' removes it. Consequence: cear_shell.cmd activates geo by
PATH alone and never calls conda.exe.
