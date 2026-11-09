# METHOD_NOTES_v1_add_HN8.md — lane HN, CEAR v1.0.39, 2026-11-02 13:45 CST (14:45 ET)
Private speech.

## HN-M17  Environment rule E1 (recorded after the v1.5 crash)
TL's geo environment: numpy 2.5.4, pandas 3.0.6, matplotlib 3.11.2 (2026-11-02). My sandbox: numpy 1.26.4. np.trapz is absent in numpy 2.x and the v1.5 Betti block crashed before persistence.json was written, so the on-disk persistence.json stayed at v1.4 and the figure script found no betti block. Rule E1: every numeric call I add is checked against the numpy 2 API before push (trapz → trapezoid; in1d → isin; product → prod; alltrue/sometrue gone; np.float_/np.NaN gone; row_stack gone); pandas 3 implications to watch: copy-on-write default and string dtype default — build_tensor_wide's groupby/mean is unaffected, resample('MS') unaffected. v1.5.1 ships the trapezoid shim and the figure script now exits with a message on a missing betti block. No analytical change.
