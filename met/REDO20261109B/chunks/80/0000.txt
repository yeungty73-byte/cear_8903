## METHOD_NOTES add EW -- 2026-10-18 16:50 CDT (17:50 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 16:35 CDT (commit 4e010b7): CEAR_DBX
setx wrote the variable for future windows only, and the run stayed in the same window, so hh_mirror_pdf.py and hh_pushdoc.py both saw
it unset and `dir "%CEAR_DBX%"` expanded to the current folder. Fix in the run block: `set` for the present window as well as `setx`.
hh_pushdoc's own mirror goes to %CEAR_DBX%\\mirror; hh_mirror_pdf goes to the folder root; both now run.
### Rules from reading EI, fixed before the two-factor Das Gupta run (hh_dasgupta_decomp v0.2, to write)
DG5 cell floor (Q-EI1): a (grade, traffic-tercile) cell with fewer than 30 allocated persons in either population is merged into its
neighbouring tercile within the same grade before the decomposition; the merge map is printed. DG6 (Q-EI2, Q-EI3): the rate effect is
reported beside the number of factors and the one-factor rate effect (Identity K), because adding a factor does not shrink it the way a
regression residual shrinks; a rate effect that moves by more than its E2 interval when the second factor enters is flagged, not
interpreted.
### Directive audit of the previous turn (TL 16:35: 'you drifted')
The recital was present but directive 1 was not honoured (no graph run) and the turn produced no analytic beyond a utility script. This
turn: dec86b run natively, EI and EW appended, two rules written before the run they govern.
