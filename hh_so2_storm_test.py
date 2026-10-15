#!/usr/bin/env python
"""hh_so2_storm_test.py v0.1.3 (Beta posteriors on effective sample size) (mask as hour list; matching adds wind class and Turner class) (tolerant humidity / mask columns) (2026-10-15, CEAR v1.0.24) -- does weather mask SO2 and not PM2.5? The Seinfeld-Pandis claim (READING_NOTES BA:
p. 977 SO2 uptake into cloud water governed by H2O2 and droplet pH; p. 989 more than half of an episode's sulfate formed inside a fog layer the
previous night) entered 8.4.5 as a CONDITION on the SO2 reading. It has not been tested on our record. This is the test, pre-registered:
  H1 (wet removal / aqueous uptake): in storm hours the odds that SO2 at 1002 exceeds its MDL fall relative to matched dry hours.
  H2 (asymmetry): the PM2.5 anomaly at the receptors does not fall in the same hours -- and in fog hours (RH >= 95, no storm) it rises, since
     fog converts the gas into the particle.
Matching: every storm (or fog) hour is compared with the dry hours of the same calendar month, hour of day and mill-sector state (wind from the
International Paper bearing seen from 1002, 25 deg +- 30, non-calm), so season, diurnal cycle and source geometry are held. Posteriors:
Beta(1,1) on the two exceedance rates -> Delta log-odds with its 95% interval and P(Delta < 0); for PM2.5 the storm-minus-matched mean anomaly
with a day-block bootstrap (B draws) read under a flat prior; a third row per receptor for fog hours.
Inputs: hh_hourly_v2.csv (hour_utc, RH, drct, ws_ms, calm, smoke, excess_*); SO2 hourly at 1002 from open_data/aqs/sample_42401_*.json or
met/aqs_hourly/h_42401_*.csv.gz (the hh_port_trend loader); storm hours from met/storm_mask_hourly_v1.csv (any datetime column + any 0/1 column).
Output: met/hh_so2_storm_test_v1.csv.  Usage: python hh_so2_storm_test.py [--B 400] [--rh 95]   python hh_so2_storm_test.py --selftest
"""
import os, sys, glob, json, argparse, numpy as np, pandas as pd
TZ = "America/New_York"; MILL_BRG = 25.0; HALF = 30.0; MDL = 2.0
EXC = {"og": "excess_ogeecheeton", "hh": "excess_hudson", "wv": "excess_woodville"}
def so2_hourly():
    fs = sorted(glob.glob("open_data/aqs/sample_42401_*.json"))
    if fs:
        d = pd.concat([pd.DataFrame(json.load(open(f))["Data"]) for f in fs], ignore_index=True); d = d[d.site_number.astype(str) == "1002"]
        t = pd.to_datetime(d.date_gmt + " " + d.time_gmt, utc=True); v = pd.to_numeric(d.sample_measurement, errors="coerce")
    else:
        gz = sorted(glob.glob("met/aqs_hourly/h_42401_*.csv.gz"))
        if not gz: return pd.Series(dtype=float)
        d = pd.concat([pd.read_csv(f, dtype={"site": str}) for f in gz]); d = d[d.site == "1002"]; t = pd.to_datetime(d.datetime_gmt, format="%Y-%m-%dT%H", utc=True); v = pd.to_numeric(d.value, errors="coerce")
    s = pd.Series(v.values, index=t).dropna(); return s[~s.index.duplicated()].sort_index()
def storm_hours(path="met/storm_mask_hourly_v1.csv"):
    if not os.path.exists(path): return None
    m = pd.read_csv(path); tcol = next((c for c in m.columns if "hour" in c.lower() or "time" in c.lower() or "date" in c.lower()), m.columns[0])
    fcol = next((c for c in m.columns if c != tcol and set(pd.to_numeric(m[c], errors="coerce").dropna().unique()) <= {0, 1}), None)
    t = pd.to_datetime(m[tcol], utc=True, errors="coerce"); print("storm mask columns:", list(m.columns), "| time column:", tcol, "| flag column:", fcol)
    fnum = pd.to_numeric(m[fcol], errors="coerce") if fcol else None
    if fcol is None or fnum.isna().all() or (fnum == 1).all(): return set(t.dropna().dt.floor("h"))   # a list of storm hours (string event column)
    return set(t[pd.to_numeric(m[fcol], errors="coerce") == 1].dropna().dt.floor("h"))
def angdiff(a, b): return np.abs((a - b + 180) % 360 - 180)
def build(h, so2, storms, rh_cut):
    h = h.copy(); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True); h = h.set_index("hour_utc")
    h["so2"] = so2.reindex(h.index).values if len(so2) else np.nan; h["exc"] = (h.so2 >= MDL).astype(float).where(h.so2.notna())
    h["storm"] = h.index.isin(storms) if storms is not None else False
    rhc = next((c for c in h.columns if c.lower() in ("rh", "relh", "rh_pct", "humidity") or "humid" in c.lower() or c.lower().startswith("rh")), None)
    h["fog"] = ((h[rhc] >= rh_cut) & ~h.storm & (h.ws_ms < 3.0)) if rhc else False
    if not rhc: print("no humidity column in hh_hourly_v2.csv -- fog rows skipped; columns:", list(h.columns)[:40])
    h["mill"] = (angdiff(h.drct, MILL_BRG) <= HALF) & ~h.calm.fillna(True).astype(bool)
    loc = h.index.tz_convert(TZ); h["month"] = loc.month; h["hod"] = loc.hour; h["ucls"] = (h.ws_ms < 3.0).astype(int); h["pg"] = pd.to_numeric(h.get("pg_class", np.nan), errors="coerce").fillna(-1).astype(int); h["day"] = loc.normalize().tz_localize(None); h["smoke"] = h.smoke.astype(bool)
    return h[~h.smoke]
def matched(h, flag):
    """rows of h in condition `flag` and their dry matches (same month, hour of day, mill state) with neither storm nor fog."""
    keys = ["month", "hod", "mill", "ucls", "pg"]; cond = h[h[flag]]; dry = h[~h.storm & ~h.fog]
    cells = set(map(tuple, cond[keys].drop_duplicates().values)); dry = dry[[tuple(r) in cells for r in dry[keys].values]]
    return cond, dry
def beta_logodds(k1, n1, k0, n0, rng, draws=20000, deflate=1.0):
    k1, n1, k0, n0 = k1 * deflate, n1 * deflate, k0 * deflate, n0 * deflate   # v0.1.3: effective sample size under lag-1 autocorrelation
    p1 = rng.beta(k1 + 1, n1 - k1 + 1, draws); p0 = rng.beta(k0 + 1, n0 - k0 + 1, draws); d = np.log(p1 / (1 - p1)) - np.log(p0 / (1 - p0))
    return float(np.mean(d)), float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5)), float((d < 0).mean())
def block_diff(cond, dry, col, rng, B):
    """mean(cond) - mean(dry) within matched cells, weights = cond cell counts; day-block bootstrap of the cond rows."""
    keys = ["month", "hod", "mill", "ucls", "pg"]; dm = dry.groupby(keys)[col].mean(); c = cond.dropna(subset=[col]).copy(); c["dm"] = [dm.get(tuple(k), np.nan) for k in c[keys].values]; c = c.dropna(subset=["dm"])
    if len(c) < 10: return np.nan, np.nan, np.nan, np.nan, len(c)
    est = float((c[col] - c.dm).mean()); days = c.day.unique(); g = {d: (c.loc[c.day == d, col] - c.loc[c.day == d, "dm"]).values for d in days}; out = []
    for _ in range(B):
        pick = rng.choice(len(days), len(days), replace=True); out.append(np.concatenate([g[days[i]] for i in pick]).mean())
    return est, float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5)), float((np.array(out) < 0).mean()), len(c)
def run(h, B, seed=0):
    rng = np.random.default_rng(seed); rows = []
    e = h.exc.dropna(); rho = float(np.corrcoef(e.values[1:], e.values[:-1])[0, 1]) if len(e) > 100 else 0.0; rho = max(rho, 0.0)
    defl = (1 - rho) / (1 + rho); print(f"exceedance indicator lag-1 autocorrelation {rho:.2f} -> effective-sample deflation {defl:.2f}")
    for flag in ("storm", "fog"):
        cond, dry = matched(h, flag)
        c1 = cond.dropna(subset=["exc"]); d0 = dry.dropna(subset=["exc"])
        if len(c1) >= 10 and len(d0) >= 10:
            m, lo, hi, p = beta_logodds(int(c1.exc.sum()), len(c1), int(d0.exc.sum()), len(d0), rng, deflate=defl)
            rows.append(dict(condition=flag, series="SO2 1002 >= MDL", n_cond=len(c1), n_dry=len(d0), rate_cond=round(c1.exc.mean(), 4), rate_dry=round(d0.exc.mean(), 4), estimate=round(m, 3), lo=round(lo, 3), hi=round(hi, 3), p_lt0=round(p, 3), unit="delta log-odds"))
        for s, col in EXC.items():
            if col not in h: continue
            est, lo, hi, p, n = block_diff(cond, dry, col, rng, B)
            rows.append(dict(condition=flag, series=f"PM2.5 anomaly {s}", n_cond=n, n_dry=int(dry[col].notna().sum()), rate_cond=np.nan, rate_dry=np.nan, estimate=round(est, 3) if est == est else np.nan, lo=round(lo, 3) if lo == lo else np.nan, hi=round(hi, 3) if hi == hi else np.nan, p_lt0=round(p, 3) if p == p else np.nan, unit="ug/m3, cond minus matched dry"))
    return pd.DataFrame(rows)
def main(a):
    h = pd.read_csv("hh_hourly_v2.csv"); so2 = so2_hourly(); st = storm_hours()
    print("hh_hourly_v2 columns:", list(h.columns))
    print(f"SO2 hours: {len(so2)}; storm hours in mask: {len(st) if st is not None else 'no mask file'}")
    H = build(h, so2, st, a.rh); print(f"hours: {len(H)}; storm {int(H.storm.sum())}, fog(RH>={a.rh}, ws<3, no storm) {int(H.fog.sum())}, mill-sector {int(H.mill.sum())}")
    R = run(H, a.B); os.makedirs("met", exist_ok=True); R.to_csv("met/hh_so2_storm_test_v1.csv", index=False); print(R.to_string(index=False))
def selftest():
    rng = np.random.default_rng(4); t = pd.date_range("2025-06-01", periods=6000, freq="h", tz="UTC")
    h = pd.DataFrame(dict(hour_utc=t, RH=rng.uniform(40, 100, 6000), drct=rng.uniform(0, 360, 6000), ws_ms=rng.gamma(2, 1.5, 6000), calm=False, smoke=False))
    storms = set(t[rng.random(6000) < 0.05]); fog = (h.RH >= 95) & (h.ws_ms < 3) & ~t.isin(storms)
    base = 0.15 + 0.2 * (np.abs((h.drct - 25 + 180) % 360 - 180) <= 30); p = np.where(t.isin(storms), base * 0.3, base)
    so2 = pd.Series(np.where(rng.random(6000) < p, 5.0, 0.5), index=t)
    h["excess_ogeecheeton"] = rng.normal(0, 1, 6000) + 1.0 * fog.values; h["excess_woodville"] = rng.normal(0, 1, 6000)
    H = build(h, so2, storms, 95); R = run(H, 80).set_index(["condition", "series"])
    r = R.loc[("storm", "SO2 1002 >= MDL")]; assert r.estimate < -0.6 and r.p_lt0 > 0.95, r.to_dict()
    f = R.loc[("fog", "PM2.5 anomaly og")]; assert f.estimate > 0.5 and f.p_lt0 < 0.05, f.to_dict()
    s = R.loc[("storm", "PM2.5 anomaly wv")]; assert s.lo < 0 < s.hi, s.to_dict()
    print("selftest ok:", round(r.estimate, 2), round(f.estimate, 2))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--B", type=int, default=400); ap.add_argument("--rh", type=float, default=95.0); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args(); selftest() if a.selftest else main(a)
