"""ISYE003: hash-bound matched-day export, no fit or imputation."""
from pathlib import Path
import argparse, hashlib, json
import numpy as np
import pandas as pd
TZ="America/New_York"
SITES=["ogeecheeton","woodville","hudson"]
MET=["ws_ms","relh","tmpf","u_ms","v_ms"]

def build(h):
    need=["hour_utc","pm25_tybee"]+["pm25_"+s for s in SITES]+MET
    if not set(need).issubset(h): raise ValueError("Missing required columns")
    z=h[need].copy()
    t=pd.to_datetime(z.hour_utc,utc=True,errors="raise")
    if t.isna().any() or t.duplicated().any() or not t.eq(t.dt.floor("h")).all():
        raise ValueError("Invalid, duplicate or off-hour UTC key")
    for c in need[1:]: z[c]=pd.to_numeric(z[c],errors="raise")
    if np.isinf(z[need[1:]].to_numpy()).any(): raise ValueError("Infinite value")
    z["day"]=t.dt.tz_convert(TZ).dt.strftime("%Y-%m-%d")
    grid=pd.date_range(t.min(),t.max(),freq="h")
    expected=pd.Series(grid.tz_convert(TZ).strftime("%Y-%m-%d")).value_counts()
    rows=[]
    for day,g in z.groupby("day",sort=True):
        start=pd.Timestamp(day,tz=TZ); end=start+pd.DateOffset(days=1)
        calendar_hours=int((end.tz_convert("UTC")-start.tz_convert("UTC")).total_seconds()/3600)
        full_day=int(expected[day])==calendar_hours
        for site in SITES:
            pair=g[["pm25_"+site,"pm25_tybee"]].notna().all(axis=1)
            a=g.loc[pair,"pm25_"+site]; b=g.loc[pair,"pm25_tybee"]
            weather=g.loc[pair,MET]; complete=weather.notna().all(axis=1)
            r=dict(day=day,site=site,year=start.year,month=start.month,
                   expected_hours=int(expected[day]),calendar_hours=calendar_hours,
                   full_local_day=full_day,panel_rows=len(g),paired_hours=int(pair.sum()),
                   complete_met_hours=int(complete.sum()),mean_site=a.mean(),
                   mean_tybee=b.mean(),mean_difference=(a-b).mean(),
                   negative_site_hours=int((a<0).sum()),negative_tybee_hours=int((b<0).sum()))
            for c in MET: r["mean_"+c]=weather[c].mean()
            for cutoff in [12,18,22]:
                r["eligible_"+str(cutoff)]=bool(full_day and pair.sum()>=cutoff and complete.sum()==pair.sum())
            rows.append(r)
    d=pd.DataFrame(rows)
    ok=d.paired_hours>0
    assert np.allclose(d.loc[ok,"mean_site"]-d.loc[ok,"mean_tybee"],d.loc[ok,"mean_difference"])
    return d,dict(rows=len(h),expected_grid_hours=len(grid),missing_grid_hours=len(grid)-len(h),
                  start_utc=str(t.min()),end_utc=str(t.max()))

def selftest():
    t=pd.date_range("2025-11-02T04:00Z",periods=25,freq="h")
    h=pd.DataFrame({"hour_utc":t.astype(str),"pm25_tybee":np.arange(25,dtype=float),
                    **{"pm25_"+s:np.arange(25,dtype=float)+2 for s in SITES},
                    **{c:np.ones(25) for c in MET}})
    h.loc[0,"pm25_ogeecheeton"]=-2
    h.loc[1,"pm25_woodville"]=np.nan
    before=h.copy(deep=True);d,_=build(h);pd.testing.assert_frame_equal(h,before)
    assert d.calendar_hours.eq(25).all() and d.full_local_day.all()
    assert d.set_index("site").loc["woodville","paired_hours"]==24
    assert d.set_index("site").loc["ogeecheeton","negative_site_hours"]==1
    p,_=build(h.iloc[:20]); assert not p.eligible_18.any()
    h.loc[2,"relh"]=np.nan;q,_=build(h);assert not q.eligible_18.any()
    try: build(pd.concat([h,h.iloc[[0]]]))
    except ValueError: pass
    else: raise AssertionError("Duplicate UTC accepted")
    return ["25-hour DST day","matched means identity","negative retained","input unchanged",
            "partial-day exclusion","missing-weather flag","duplicate rejection"]

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--selftest",action="store_true");a=ap.parse_args()
    base=Path(__file__).resolve().parent;out=base/"met"/"ISYE003";out.mkdir(parents=True,exist_ok=True)
    status=out/"run_status.json";status.write_text(json.dumps({"complete":False,"mode":"selftest" if a.selftest else "data"}))
    if a.selftest:
        result={"complete":True,"selftests":selftest(),"data_run":False}
    else:
        source=base.parent/"hh_hourly_v2.csv"
        previous=json.loads((base/"met"/"ISYE002"/"data_receipt.json").read_text())
        raw=source.read_bytes();sha=hashlib.sha256(raw).hexdigest()
        if sha!=previous["sha256"]: raise ValueError("Input differs from ISYE002; review before proceeding")
        d,info=build(pd.read_csv(source))
        if hashlib.sha256(source.read_bytes()).hexdigest()!=sha: raise ValueError("Input changed during read")
        d.to_csv(out/"daily_matched.csv",index=False)
        d.groupby(["site","year","month"])[["paired_hours","eligible_12","eligible_18","eligible_22"]].sum().to_csv(out/"monthly_eligibility.csv")
        result=dict(complete=True,data_run=True,input_sha256=sha,**info,
                    eligible_days=d.groupby("site").eligible_18.sum().astype(int).to_dict(),
                    status="DESCRIPTIVE_MATCHED_EXPORT_NOT_A_MODEL_FIT",screening="none",imputation="none")
    status.write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
