"""hh_so2_episode_sector.py v0.1 -- 2026-10-11 CEAR v1.0.17
Places the SO2 EPISODE at AQS 13-051-1002 (L&A), 2024-09..2025-02, by wind sector. CHECKPOINT v27 item 3.
Question: during the episode, did the hours at or above the 2 ppb MDL come from the Ocean Terminal bearing (85.3 deg, 2.4 km),
the Garden City Terminal bearing (342.3 deg, 4.6 km), from calm hours, or from everywhere? The same partition is computed in the
quiet months before (2024-01..08), the quiet months after (2025-03..07), the lay-berth months (2025-08..09) and the floor (2025-10..),
so each sector's episode excess is read against its own quiet level, not against the all-hours mean.
Inputs:  met/aqs_hourly/h_42401_*.csv.gz (site,poc,param,duration,datetime_gmt,value,qualifier; hour label = START, UTC)
         met/aqs_hourly/h_61103_*.csv.gz (1002 wind speed, knots), h_61104_*.csv.gz (1002 wind direction, deg from)
         met/ksav_hourly.csv (hour, drct, ws_ms; ISD label = END of the AQS hour -> shifted back one hour here, per hh_wind_audit v0.1)
         met/hh_source_geometry_v1.csv (la row: bearing_gct 342.3, bearing_ot 85.3, half_width 30)
         events/hms_smoke_flags.csv (optional; dates flagged for any site are EXCLUDED and counted; the file as of 2026-10-11 covers
         2025-26 dates only, so the episode months carry no smoke exclusion and the table says so in n_smoke_excluded)
Conventions carried from the repo: wind direction is the direction the wind blows FROM; the receptor is downwind of a source when
|angd(wd, bearing)| <= half_width; calm = speed < 0.5 m/s at 1002, < 1.5 m/s at KSAV (ASOS reports nothing below 3 kt); sectors are
assigned on each wind source separately and the wind source is part of the estimand (two tables, never merged).
Outputs: met/so2_episode_sector_v1.csv   regime x wind_source x 30-deg sector: n_h, share_ge_mdl, mean_ppb, p99, mean_ge_mdl
         met/so2_episode_class_v1.csv    regime x wind_source x class {GCT, OT, calm, other}: the same, plus the episode-minus-quiet
                                         difference in share_ge_mdl with a 2000-rep day-block bootstrap interval (seed 8905)
         met/so2_episode_diurnal_v1.csv  episode only, class x hour block {00-05, 06-11, 12-17, 18-23} local and weekday/weekend
         met/so2_episode_0021_v1.csv     the second SO2 monitor (0021) by regime, all hours -- if 0021 rose with 1002 the episode is
                                         regional; if not, it is local to L&A
Reading rule (header, so the table is read the same way twice): an episode is 'placed' on a bearing only if that sector's share_ge_mdl
rises above its own quiet level by more than the bootstrap interval AND the other sectors do not; a rise in every sector including calm
is a regional or an in-situ (instrument) question, not a bearing.
Usage:  python hh_so2_episode_sector.py          python hh_so2_episode_sector.py selftest
"""
import os, sys, numpy as np, pandas as pd
from hh_store import read_gz_glob
KT = 0.514444; TZ = "America/New_York"; MDL = 2.0; SEED = 8905; NBOOT = 2000
REGIMES = [("2024-01", "2024-08", "quiet_pre"), ("2024-09", "2025-02", "episode"), ("2025-03", "2025-07", "quiet_post"),
           ("2025-08", "2025-09", "layberth"), ("2025-10", "2026-08", "floor")]
BLOCKS = [(-1, 5, "00-05"), (5, 11, "06-11"), (11, 17, "12-17"), (17, 23, "18-23")]

def angd(a, b): return (a - b + 180) % 360 - 180

def regime_of(ym):
    for a, b, lab in REGIMES:
        if a <= ym <= b: return lab
    return ""

def load_hourly():
    so = read_gz_glob("met/aqs_hourly/h_42401_*.csv.gz", dtype={"site": str})
    ws = read_gz_glob("met/aqs_hourly/h_61103_*.csv.gz", dtype={"site": str})
    wd = read_gz_glob("met/aqs_hourly/h_61104_*.csv.gz", dtype={"site": str})
    def hourly(d, site, scale=1.0):
        d = d[d.site == site].copy(); d["t"] = pd.to_datetime(d.datetime_gmt, utc=True)
        return pd.to_numeric(d.value, errors="coerce").groupby(d.t).mean() * scale
    H = pd.DataFrame({"so2_1002": hourly(so, "1002"), "so2_0021": hourly(so, "0021"),
                      "ws1002": hourly(ws, "1002", KT), "wd1002": hourly(wd, "1002")})
    k = pd.read_csv("met/ksav_hourly.csv", usecols=["hour", "drct", "ws_ms"]); k["hour"] = pd.to_datetime(k.hour, utc=True)
    k = k.drop_duplicates("hour").set_index("hour").sort_index()
    k.index = k.index - pd.Timedelta(hours=1)          # ISD label is the END of the AQS averaging hour (hh_wind_audit v0.1, TIMING)
    H = H.join(k.rename(columns={"drct": "wdksav", "ws_ms": "wsksav"}), how="left")
    return H

def geometry():
    g = pd.read_csv("met/hh_source_geometry_v1.csv").set_index("site").loc["la"]
    return float(g.bearing_gct), float(g.bearing_ot), float(g.half_width)

def classify(wd, ws, b_gct, b_ot, hw, calm_ms):
    c = pd.Series("other", index=wd.index, dtype=object)
    c[(np.abs(angd(wd, b_gct)) <= hw)] = "GCT"
    c[(np.abs(angd(wd, b_ot)) <= hw)] = "OT"
    c[ws < calm_ms] = "calm"
    c[wd.isna() | ws.isna()] = np.nan
    return c

def smoke_dates():
    p = "events/hms_smoke_flags.csv"
    if not os.path.exists(p): return set()
    T = pd.read_csv(p, index_col=0)
    flagged = T.apply(lambda r: any(str(v) not in ("none", "nan", "file not found") for v in r), axis=1)
    return set(pd.to_datetime(T.index[flagged]).strftime("%Y-%m-%d"))

def stats(v):
    v = v.dropna()
    return dict(n_h=len(v), share_ge_mdl=(v >= MDL).mean() if len(v) else np.nan, mean_ppb=v.mean() if len(v) else np.nan,
                p99=v.quantile(.99) if len(v) else np.nan, mean_ge_mdl=v[v >= MDL].mean() if (v >= MDL).any() else np.nan)

def sector_table(H, src, b_gct, b_ot, hw, calm_ms):
    wd, ws = H["wd" + src], H["ws" + src]
    sec = (((wd + 15) % 360) // 30).astype("float") * 30
    sec[ws < calm_ms] = -1                              # calm hours are their own bin, not a direction
    D = pd.DataFrame({"v": H.so2_1002, "sec": sec, "regime": H.regime}).dropna(subset=["v", "sec"])
    rows = []
    for (rg, s), g in D.groupby(["regime", "sec"]):
        if rg == "": continue
        rows.append(dict(regime=rg, wind_source=src, sector_deg=("calm" if s < 0 else int(s)), **stats(g.v)))
    return pd.DataFrame(rows)

def class_table(H, src, b_gct, b_ot, hw, calm_ms):
    cls = classify(H["wd" + src], H["ws" + src], b_gct, b_ot, hw, calm_ms)
    D = pd.DataFrame({"v": H.so2_1002, "cls": cls, "regime": H.regime, "day": H.index.tz_convert(TZ).strftime("%Y-%m-%d")}).dropna(subset=["v", "cls"])
    rows = []; rng = np.random.default_rng(SEED)
    for rg in [r[2] for r in REGIMES]:
        for c in ["GCT", "OT", "calm", "other"]:
            g = D[(D.regime == rg) & (D.cls == c)]
            r = dict(regime=rg, wind_source=src, cls=c, **stats(g.v), share_of_hours=len(g) / max((D.regime == rg).sum(), 1))
            if rg != "quiet_pre":
                q = D[(D.regime == "quiet_pre") & (D.cls == c)]
                if len(g) >= 48 and len(q) >= 48:
                    gd = g.groupby("day").v.apply(lambda x: (x >= MDL).mean()); qd = q.groupby("day").v.apply(lambda x: (x >= MDL).mean())
                    r["diff_share_vs_quiet_pre"] = gd.mean() - qd.mean()
                    bs = [rng.choice(gd.values, len(gd)).mean() - rng.choice(qd.values, len(qd)).mean() for _ in range(NBOOT)]
                    r["diff_lo"], r["diff_hi"] = np.percentile(bs, [2.5, 97.5]); r["n_days"] = f"{len(gd)}/{len(qd)}"
                else:
                    r["diff_share_vs_quiet_pre"] = np.nan; r["diff_lo"] = r["diff_hi"] = np.nan; r["n_days"] = f"{g.day.nunique()}/{q.day.nunique()} (<48 h)"
            rows.append(r)
    return pd.DataFrame(rows)

def diurnal_table(H, src, b_gct, b_ot, hw, calm_ms):
    E = H[H.regime == "episode"].copy()
    E["cls"] = classify(E["wd" + src], E["ws" + src], b_gct, b_ot, hw, calm_ms)
    lt = E.index.tz_convert(TZ); E["block"] = pd.cut(lt.hour, [b[0] for b in BLOCKS] + [23], labels=[b[2] for b in BLOCKS]).astype(str)
    E["wk"] = np.where(lt.dayofweek >= 5, "weekend", "weekday")
    rows = []
    for (c, blk), g in E.dropna(subset=["so2_1002", "cls"]).groupby(["cls", "block"]):
        rows.append(dict(wind_source=src, cls=c, split="hour_block", level=blk, **stats(g.so2_1002)))
    for (c, w), g in E.dropna(subset=["so2_1002", "cls"]).groupby(["cls", "wk"]):
        rows.append(dict(wind_source=src, cls=c, split="weekday_weekend", level=w, **stats(g.so2_1002)))
    return pd.DataFrame(rows)

def site0021_table(H):
    rows = []
    for rg in [r[2] for r in REGIMES]:
        g = H[H.regime == rg]
        rows.append(dict(regime=rg, site="0021", **stats(g.so2_0021), site1002_share_ge_mdl=(g.so2_1002.dropna() >= MDL).mean()))
    return pd.DataFrame(rows)

def run(H, b_gct, b_ot, hw, out=True):
    H = H.copy(); H["regime"] = pd.Series(H.index.tz_convert(TZ).strftime("%Y-%m"), index=H.index).map(regime_of)
    sm = smoke_dates(); days = pd.Series(H.index.tz_convert(TZ).strftime("%Y-%m-%d"), index=H.index)
    excl = days.isin(sm); n_excl = int(excl.sum()); H = H[~excl]
    S = pd.concat([sector_table(H, "1002", b_gct, b_ot, hw, 0.5), sector_table(H, "ksav", b_gct, b_ot, hw, 1.5)], ignore_index=True)
    C = pd.concat([class_table(H, "1002", b_gct, b_ot, hw, 0.5), class_table(H, "ksav", b_gct, b_ot, hw, 1.5)], ignore_index=True)
    Dn = pd.concat([diurnal_table(H, "1002", b_gct, b_ot, hw, 0.5), diurnal_table(H, "ksav", b_gct, b_ot, hw, 1.5)], ignore_index=True)
    Z = site0021_table(H)
    for df in (S, C, Dn, Z): df["n_smoke_excluded_h"] = n_excl; df["basis"] = f"hourly 42401 at 1002; MDL {MDL} ppb; sectors on wind FROM; half-width {hw}; GCT {b_gct}, OT {b_ot}"
    if out:
        os.makedirs("met", exist_ok=True)
        S.round(4).to_csv("met/so2_episode_sector_v1.csv", index=False); C.round(4).to_csv("met/so2_episode_class_v1.csv", index=False)
        Dn.round(4).to_csv("met/so2_episode_diurnal_v1.csv", index=False); Z.round(4).to_csv("met/so2_episode_0021_v1.csv", index=False)
    return S, C, Dn, Z

def main():
    H = load_hourly(); b_gct, b_ot, hw = geometry()
    S, C, Dn, Z = run(H, b_gct, b_ot, hw)
    pd.set_option("display.width", 250)
    print("== CLASS x REGIME (share >= MDL; diff vs quiet_pre with 95% day-bootstrap)")
    print(C[["regime", "wind_source", "cls", "n_h", "share_of_hours", "share_ge_mdl", "p99", "diff_share_vs_quiet_pre", "diff_lo", "diff_hi", "n_days"]].round(3).to_string(index=False))
    print("\n== EPISODE by 30-deg sector, wind 1002")
    print(S[(S.regime == "episode") & (S.wind_source == "1002")][["sector_deg", "n_h", "share_ge_mdl", "mean_ppb", "p99"]].round(3).to_string(index=False))
    print("\n== EPISODE diurnal / weekday (wind 1002)")
    print(Dn[Dn.wind_source == "1002"][["cls", "split", "level", "n_h", "share_ge_mdl", "p99"]].round(3).to_string(index=False))
    print("\n== 0021 by regime"); print(Z.round(3).to_string(index=False))
    print("\nsmoke hours excluded:", int(C.n_smoke_excluded_h.iloc[0]))

def selftest():
    r = np.random.default_rng(1); t = pd.date_range("2024-01-01", "2025-10-31 23:00", freq="h", tz="UTC"); n = len(t)
    wd = r.uniform(0, 360, n); ws = r.gamma(2, 1.2, n)
    so2 = r.gamma(0.8, 0.6, n)                                     # mostly below MDL
    ym = pd.Series(t.tz_convert(TZ).strftime("%Y-%m"), index=t)
    ep = (ym.values >= "2024-09") & (ym.values <= "2025-02") & (np.abs(angd(wd, 85.3)) <= 30) & (ws >= 0.5)
    so2[ep] += r.gamma(2, 4, ep.sum())                           # OT-sector episode only
    H = pd.DataFrame({"so2_1002": so2, "so2_0021": r.gamma(0.8, 0.6, n), "ws1002": ws, "wd1002": wd,
                      "wsksav": ws / 0.45, "wdksav": (wd + r.normal(0, 10, n)) % 360}, index=t)
    S, C, Dn, Z = run(H, 342.3, 85.3, 30.0, out=False)
    c = C[(C.regime == "episode") & (C.wind_source == "1002")].set_index("cls")
    assert c.loc["OT", "diff_lo"] > 0.3, c.loc["OT"]
    assert all(abs(c.loc[k, "diff_share_vs_quiet_pre"]) < 0.08 for k in ("GCT", "calm", "other")), c
    k = C[(C.regime == "episode") & (C.wind_source == "ksav")].set_index("cls"); assert k.loc["OT", "diff_lo"] > 0.2
    assert S[(S.regime == "episode") & (S.wind_source == "1002")].sector_deg.tolist().count("calm") == 1
    print("selftest ok: OT episode recovered on both wind sources; other classes flat;", len(S), len(C), len(Dn), len(Z))

if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
