import os, sys, time, json, gzip, re, datetime as dt
import requests, pandas as pd

KEY = os.environ.get("GA511_KEY") or sys.exit("set GA511_KEY first (setx GA511_KEY ...), then open a new terminal")
BASE = "https://511ga.org/api/v2/get/"
BOX = (-81.40, 31.85, -80.83, 32.25)
OUT = r"C:\Users\TimothyLeung\ga511"
EVCSV = os.path.join(OUT, "chatham_events.csv")
SGCSV = os.path.join(OUT, "chatham_signs.csv")
LOG = os.path.join(OUT, "poll.log")
TT = re.compile(r"\b\d{1,3}\s*(?:MIN|MINS|MINUTES)\b|TRAVEL\s*TIME", re.I)
RX_MI = re.compile(r"(\d+(?:\.\d+)?)\s*(?:MI|MILES)\b", re.I)
RX_TT = re.compile(r"(\d{1,3})\s*(?:-\s*(\d{1,3}))?\s*(?:MIN|MINS|MINUTES)\b", re.I)
TTCOLS = ["dest", "dist_mi", "tt_lo", "tt_hi", "mph_lo", "mph_hi"]
os.makedirs(OUT, exist_ok=True)


def say(msg):
    print(msg, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(msg + "\n")


def get(ep):
    r = requests.get(BASE + ep, params={"key": KEY, "format": "json"}, timeout=30)
    r.raise_for_status()
    return r.json()


def inbox(df, la, lo):
    if df.empty or la not in df or lo not in df:
        return df.iloc[0:0]
    a, b = pd.to_numeric(df[la], errors="coerce"), pd.to_numeric(df[lo], errors="coerce")
    return df[a.between(BOX[1], BOX[3]) & b.between(BOX[0], BOX[2])]


def flat(m):
    if isinstance(m, (list, tuple)):
        return " | ".join(flat(x) for x in m)
    if isinstance(m, dict):
        return " | ".join(f"{k}={flat(v)}" for k, v in m.items())
    return re.sub(r"<br\s*/?>|\n", " / ", str(m)).strip()


def tt_parse(msg):
    mi, tt = RX_MI.search(msg), RX_TT.search(msg)
    if not (mi and tt):
        return pd.Series({c: None for c in TTCOLS})
    d, lo = float(mi.group(1)), float(tt.group(1))
    hi = float(tt.group(2) or tt.group(1))
    parts = [p.strip() for p in re.split(r" / | \| ", msg)]
    i = next((k for k, p in enumerate(parts) if RX_MI.search(p)), 0)
    return pd.Series({"dest": " / ".join(parts[:i]) if i > 0 else None, "dist_mi": d, "tt_lo": lo, "tt_hi": hi,
                      "mph_lo": round(60 * d / hi, 1), "mph_hi": round(60 * d / lo, 1)})


def append(path, new, keys):
    if os.path.exists(path):
        new = pd.concat([pd.read_csv(path, dtype=str), new.astype(str)], ignore_index=True)
    new = new.astype(str).drop_duplicates(subset=keys, keep="first")
    new.to_csv(path, index=False)
    return len(new)


def snap():
    ts = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for ep in ["event", "messagesigns"]:
        try:
            data = get(ep)
        except Exception as e:
            say(f"{ts} {ep} failed: {str(e)[:120]}")
            continue
        with gzip.open(os.path.join(OUT, f"{ep}_{ts}.json.gz"), "wt", encoding="utf-8") as f:
            json.dump(data, f)
        df = pd.DataFrame(data)
        if ep == "event":
            e = inbox(df, "Latitude", "Longitude").copy()
            if "Restrictions" in e:
                e["Restrictions"] = e["Restrictions"].astype(str)
            for c in ["Reported", "LastUpdated", "StartDate", "PlannedEndDate"]:
                if c in e:
                    e[c + "_utc"] = pd.to_datetime(pd.to_numeric(e[c], errors="coerce").astype(float),
                                                   unit="s", utc=True, errors="coerce")
            e["polled_utc"] = ts
            n = append(EVCSV, e, ["ID", "LastUpdated"])
            say(f"{ts} events statewide {len(df)} | Chatham box {len(e)} | log rows {n}")
        else:
            s = inbox(df, "Latitude", "Longitude").copy()
            s["msg"] = s["Messages"].map(flat) if "Messages" in s else ""
            s["has_tt"] = s["msg"].str.contains(TT)
            s["polled_utc"] = ts
            tp = s["msg"].apply(tt_parse) if len(s) else pd.DataFrame(columns=TTCOLS)
            s = pd.concat([s, tp], axis=1)
            keep = [c for c in ["Id", "Name", "Roadway", "DirectionOfTravel", "Latitude", "Longitude",
                                "LastUpdated", "msg", "has_tt", *TTCOLS, "polled_utc"] if c in s]
            n = append(SGCSV, s[keep], ["Id", "msg", "LastUpdated"])
            allmsg = df["Messages"].map(flat) if "Messages" in df else pd.Series(dtype=str)
            tt_all = int(allmsg.str.contains(TT).sum())
            say(f"{ts} signs statewide {len(df)} (travel-time-like {tt_all}) | Chatham box {len(s)} "
                f"(travel-time-like {int(s.has_tt.sum())}, parsed {int(s.dist_mi.notna().sum())}) | sign log rows {n}")
            if "--show" in sys.argv:
                for _, r in s.head(15).iterrows():
                    sp = (f"  -> {r['dist_mi']} mi, {r['tt_lo']:.0f}-{r['tt_hi']:.0f} min, {r['mph_lo']}-{r['mph_hi']} mph"
                          if pd.notna(r["dist_mi"]) else "")
                    print(f"   [{r.get('Id')}] {r.get('Roadway')} {r.get('DirectionOfTravel')}: {r['msg'][:140]}{sp}")


if __name__ == "__main__":
    if "--once" in sys.argv:
        snap()
    else:
        while True:
            snap()
            time.sleep(300)
