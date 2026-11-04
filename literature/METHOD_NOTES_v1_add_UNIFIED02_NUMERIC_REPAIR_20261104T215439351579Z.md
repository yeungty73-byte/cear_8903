# UNIFIED02 numeric repair
Private research history.
User traceback confirms a string-backed subtotal was subtracted from an integer total. Empty date-filtered tables are a plausible trigger; the failing file was not established from that traceback. Native pandas 2.2.3 reproduced empty StringDtype conversion retention and reduction failure, not the exact user Arrow stack.
Patch: per-column conversion to float64 NumPy arrays; finite complete-row mask; explicit row-axis reductions; no missing-to-zero conversion; explicit NO_ISO_DATED_ROWS status. Zero-numeric-support registry entries are retained separately, not interpreted as observed zero concentration.
Original runner and input data are not rewritten. Core registry checkpoints precede traffic parsing. Repair child return code: 0. No empirical model fit or canonical TeX/PDF promotion is claimed.
