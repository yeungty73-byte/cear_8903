"""ISYE002: synthetic calibration reference and read-only hourly-panel audit.
No MCMC, no new Savannah posterior, no parent-file writes.
"""
from pathlib import Path
import argparse, hashlib, json
import numpy as np
import pandas as pd
from scipy.stats import norm
SITES = ["ogeecheeton", "hudson", "woodville", "tybee"]

def reference(out, seed=6420, n=5000, draws=199):
    rng = np.random.default_rng(seed)
    truth = rng.normal(size=n)
    y = truth + rng.normal(size=n)
    mu, sd = y/2, np.sqrt(.5)
    z = rng.normal(size=(n, draws))
    cases = {"exact": (mu, sd), "too_narrow": (mu, sd/2),
             "too_wide": (mu, sd*2), "biased": (mu+sd/2, sd),
             "ignores_data": (np.zeros(n), 1.)}
    rows, hist = [], []
    for name, (m, s) in cases.items():
        samples = m[:, None] + s*z
        ranks = (samples < truth[:, None]).sum(axis=1)
        covered = np.abs(truth-m) <= norm.ppf(.975)*s
        rows.append(dict(case=name, replications=n, posterior_draws=draws,
                         coverage95=float(covered.mean()),
                         mean_abs_mean_error_vs_exact=float(np.abs(m-mu).mean())))
        counts = np.bincount(ranks//10, minlength=20)
        hist.extend(dict(case=name, bin=i, count=int(c), expected=n/20) for i,c in enumerate(counts))
    pd.DataFrame(rows).to_csv(out/"sbc_reference.csv", index=False)
    pd.DataFrame(hist).to_csv(out/"sbc_rank_bins.csv", index=False)
    return rows

def audit(source, out):
    h = pd.read_csv(source)
    required = ["hour_utc"] + ["pm25_"+s for s in SITES]
    missing = sorted(set(required)-set(h.columns))
    if missing: raise ValueError("Missing columns: " + str(missing))
    t = pd.to_datetime(h.hour_utc, utc=True, errors="raise")
    if t.isna().any() or t.duplicated().any():
        raise ValueError("Missing or duplicate UTC keys; audit stops")
    x = h[["pm25_"+s for s in SITES]].apply(pd.to_numeric, errors="raise")
    if np.isinf(x.to_numpy()).any(): raise ValueError("Infinite concentration")
    month = t.dt.tz_convert("America/New_York").dt.strftime("%Y-%m")
    rows = []
    for site in SITES:
        v = x["pm25_"+site]
        q = v.quantile([.05,.5,.9,.95,.99])
        row = dict(site=site, finite_hours=int(v.notna().sum()),
                   negative_hours=int((v<0).sum()), missing_hours=int(v.isna().sum()))
        row.update({"q"+str(int(k*100)):float(val) for k,val in q.items()})
        rows.append(row)
    pd.DataFrame(rows).to_csv(out/"marginal_profiles.csv", index=False)
    counts = x.notna().groupby(month).sum()
    counts.to_csv(out/"monthly_site_hours.csv")
    support = pd.DataFrame({s: x["pm25_"+s].notna() & x.pm25_tybee.notna()
                            for s in SITES if s != "tybee"})
    support["all_four"] = x.notna().all(axis=1)
    support.groupby(month).sum().to_csv(out/"monthly_joint_hours.csv")
    receipt = dict(source=str(source.resolve()), sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                   rows=len(h), start_utc=str(t.min()), end_utc=str(t.max()),
                   status="DESCRIPTIVE_ONLY_NO_SCREENING_OR_CAUSAL_VERDICT",
                   negative_values="retained", sorting="none", imputations="none")
    (out/"data_receipt.json").write_text(json.dumps(receipt, indent=2))
    return receipt

def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p=Path(d); t=pd.date_range("2025-11-02T04:00Z",periods=8,freq="h")
        h=pd.DataFrame({"hour_utc":t.astype(str), **{"pm25_"+s:np.arange(8,dtype=float) for s in SITES}})
        h.loc[0,"pm25_hudson"]=np.nan; h.loc[1,"pm25_ogeecheeton"]=-1
        f=p/"input.csv"; h.to_csv(f,index=False); before=f.read_bytes()
        audit(f,p)
        assert f.read_bytes()==before
        a=pd.read_csv(p/"marginal_profiles.csv").set_index("site")
        assert a.loc["hudson","finite_hours"]==7 and a.loc["ogeecheeton","negative_hours"]==1
        assert pd.read_csv(p/"monthly_joint_hours.csv").all_four.sum()==7
        pd.concat([h,h.iloc[[0]]]).to_csv(f,index=False)
        try: audit(f,p)
        except ValueError: pass
        else: raise AssertionError("Duplicate UTC key accepted")
    return ["DST hours remain distinct UTC observations", "negative values retained",
            "pairwise/common support counted", "input bytes unchanged", "duplicate UTC rejected"]

if __name__ == "__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--selftest",action="store_true")
    ap.add_argument("--reference-only",action="store_true"); ap.add_argument("--input")
    a=ap.parse_args(); base=Path(__file__).resolve().parent
    out=base/"met"/"ISYE002"; out.mkdir(parents=True,exist_ok=True)
    if a.selftest:
        result={"passed":selftest()}; (out/"selftest.json").write_text(json.dumps(result,indent=2)); print(result)
    else:
        rows=reference(out); print(pd.DataFrame(rows).to_string(index=False))
        if not a.reference_only:
            source=Path(a.input) if a.input else base.parent/"hh_hourly_v2.csv"
            if not source.is_file(): raise FileNotFoundError("Reference completed; raw-panel audit NOT run: "+str(source))
            print(json.dumps(audit(source,out),indent=2))
