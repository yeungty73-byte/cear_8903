"""HN30: strict exposure masks and exact-hour transition contract. Not a replacement sampler."""
import numpy as np
import pandas as pd

def exposure_sum(traffic, weights, stations, index):
    if not stations or len(set(stations)) != len(stations):
        raise ValueError("Require distinct explicit stations")
    contributions = {}
    for station in stations:
        if station not in traffic or station not in weights:
            raise ValueError("Missing requested station: " + str(station))
        h = traffic[station]
        w = weights[station]
        if h.index.has_duplicates or w.index.has_duplicates:
            raise ValueError("Duplicate source timestamps")
        h = pd.to_numeric(h.reindex(index), errors="raise")
        w = pd.to_numeric(w.reindex(index), errors="raise")
        if np.isinf(h).any() or np.isinf(w).any():
            raise ValueError("Infinite exposure input")
        if (h.dropna() < 0).any() or (w.dropna() < 0).any():
            raise ValueError("Negative traffic or kernel")
        contributions[station] = h * w
    parts = pd.DataFrame(contributions, index=index)
    available = parts.notna().all(axis=1)
    total = parts.sum(axis=1, min_count=len(stations)).where(available)
    return total.rename("X"), available.rename("X_available"), parts

def exact_hour_pairs(site, hours):
    site = np.asarray(site)
    hours = pd.DatetimeIndex(pd.to_datetime(hours, utc=True))
    if len(site) != len(hours) or hours.hasnans:
        raise ValueError("Invalid row timestamps")
    for s in pd.unique(site):
        t = hours[site == s]
        if t.has_duplicates or not t.is_monotonic_increasing:
            raise ValueError("Within-site times must be unique and increasing")
    current = np.arange(1, len(site))
    keep = (site[1:] == site[:-1]) & ((hours[1:] - hours[:-1]) == pd.Timedelta(hours=1))
    current = current[keep]
    return current - 1, current

if __name__ == "__main__":
    idx = pd.date_range("2026-01-01", periods=4, freq="h", tz="UTC")
    h = {"A": pd.Series([0., 2., np.nan, 3.], index=idx), "B": pd.Series([1., 1., 1., 1.], index=idx)}
    w = {"A": pd.Series([1., 0., 1., 1.], index=idx), "B": pd.Series([0., 0., 0., np.nan], index=idx)}
    x, ok, parts = exposure_sum(h, w, ["A", "B"], idx)
    assert x.iloc[:2].eq(0).all() and x.iloc[2:].isna().all()
    assert ok.tolist() == [True, True, False, False]
    p, c = exact_hour_pairs(["a", "a", "a", "b", "b"], [idx[0],idx[1],idx[3],idx[0],idx[1]])
    assert p.tolist() == [0,3] and c.tolist() == [1,4]
    try:
        exposure_sum(h,w,["C"],idx)
        raise AssertionError("Missing station accepted")
    except ValueError:
        pass
    try:
        exact_hour_pairs(["a","a"],[idx[1],idx[0]])
        raise AssertionError("Unsorted time accepted")
    except ValueError:
        pass
    print("PASS: observed zeros retained; missing inputs remain missing; missing station rejected; gap and site-boundary transitions excluded; unsorted times rejected")
