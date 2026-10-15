"""hh_covdiag_summary.py v0.1 -- CEAR CS 8903, 2026-10-14. met/hh_count_covdiagnostics_v2.csv (hh_count_septest v0.2.1) is too large to read whole
through the connector; this writes the compact table the reading needs: for every window x pair x residualization x lag x block, the additive
diagnostics (crosscov_asymmetry, rho_ab_lag, rho_ba_lag, separability_residual_a/b, rho0) with estimate, interval and whether the interval excludes
zero; kappa_guarded is dropped (valid_draws < 600, not calibrated). Output met/hh_count_covdiag_summary_v1.csv (a few KB) and a print of the rows
whose interval excludes zero plus the asymmetry pivot. Usage: python hh_covdiag_summary.py [--selftest]"""
import sys, os, pandas as pd
KEEP = ["crosscov_asymmetry", "rho_ab_lag", "rho_ba_lag", "separability_residual_a", "separability_residual_b", "rho0"]
def summarise(D):
    D = D[D.diagnostic.isin(KEEP)].copy(); D["excl0"] = (D.lo > 0) | (D.hi < 0)
    cols = ["window", "pair", "residualization", "lag_business_days", "block_weeks", "n_blocks", "diagnostic", "estimate", "lo", "hi", "excl0"]
    return D[cols].sort_values(["window", "pair", "diagnostic", "lag_business_days", "block_weeks"]).reset_index(drop=True)
def main():
    D = pd.read_csv("met/hh_count_covdiagnostics_v2.csv"); S = summarise(D); os.makedirs("met", exist_ok=True); S.round(3).to_csv("met/hh_count_covdiag_summary_v1.csv", index=False)
    pd.set_option("display.width", 220); print(f"{len(S)} rows from {len(D)}; windows {sorted(S.window.unique())}; pairs {sorted(S.pair.unique())}")
    X = S[S.excl0 & (S.diagnostic != "rho0")]; print(f"\n== intervals excluding zero ({len(X)}):"); print(X.round(3).to_string(index=False))
    A = S[(S.diagnostic == "crosscov_asymmetry") & (S.block_weeks == 1) & (S.residualization == "window_mean")].pivot_table(index=["window", "pair"], columns="lag_business_days", values="estimate")
    print("\n== crosscov_asymmetry by window x pair (block 1, window_mean; columns = lag in business days):"); print(A.round(3).to_string())
    B = S[(S.diagnostic == "rho_ba_lag") & (S.block_weeks == 1) & (S.residualization == "window_mean")].pivot_table(index=["window", "pair"], columns="lag_business_days", values="estimate")
    print("\n== rho_ba_lag (second series leads first) by window x pair:"); print(B.round(3).to_string())
def selftest():
    D = pd.DataFrame(dict(window=["w"] * 3, pair=["a-b"] * 3, residualization=["window_mean"] * 3, lag_business_days=[1, 1, 1], block_weeks=[1, 1, 1], n_blocks=[12] * 3,
                          diagnostic=["crosscov_asymmetry", "kappa_guarded", "rho_ba_lag"], estimate=[0.3, 0.8, -0.3], lo=[0.1, -1, -0.6], hi=[0.5, 1.7, -0.05], valid_draws=[600, 340, 600], interpretation=["x"] * 3))
    S = summarise(D); assert len(S) == 2 and S.excl0.all() and "kappa_guarded" not in S.diagnostic.values; print("selftest ok")
if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
