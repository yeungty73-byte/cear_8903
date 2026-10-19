r"""patch_ais_v012.py -- hh_ais_bulk v0.1.1 -> v0.1.2 (2026-10-19, CEAR v1.0.31). Three changes, each a rule written before the run:
I1 when a year's listing cannot be fetched (2025: bare path and index.html both 404 on 2026-10-19), the index is synthesised from the
   daily file pattern AIS_<Y>_<MM>_<DD>.csv.zst for every calendar day and marked listed=False; the clip step verifies each such URL
   with a HEAD request before downloading and records misses in met/ais_bulk_missing_v1.csv instead of failing.
I2 --tmp <dir> puts the one-file-at-a-time download on a chosen drive (E:\ais_tmp on TL's machine); default stays the system temp.
I3 before each download the free space on that drive must exceed 3 GB (one compressed day is about 230 MB; decoding is streamed,
   so the uncompressed day never touches the disk); below 3 GB the run stops cleanly with the partial hourly table already written.
Idempotent; 'selftest' checks the anchors."""
import sys
P = "hh_ais_bulk.py"; s = open(P, encoding="utf-8").read()
A1 = "        html = fetch_listing(BASE.format(y=y))\n        D, tot = parse_listing(html, y); frames.append(D); recs.append(dict(year=y, files=len(D), listed_total_gb=tot))"
N1 = ("        try:\n            html = fetch_listing(BASE.format(y=y)); D, tot = parse_listing(html, y); D[\"listed\"] = True\n"
      "        except Exception as e:\n            print(f\"{y}: listing unavailable ({e}); synthesising daily names, to be HEAD-checked at clip time\"); D = synth_listing(y); tot = np.nan\n"
      "        frames.append(D); recs.append(dict(year=y, files=len(D), listed_total_gb=tot, listed=bool(D.listed.iloc[0])))")
A2 = "def cmd_index(a):"
N2 = ('def synth_listing(year):\n'
      '    days = pd.date_range(f"{year}-01-01", f"{year}-12-31", freq="D")\n'
      '    return pd.DataFrame(dict(year=year, file=[f"AIS_{d:%Y_%m_%d}.csv.zst" for d in days], url=[BASE.format(y=year) + f"AIS_{d:%Y_%m_%d}.csv.zst" for d in days], listed=False))\n'
      'def head_ok(url):\n'
      '    try: return urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=60).status == 200\n'
      '    except Exception: return False\n'
      'def free_gb(path):\n'
      '    import shutil as _sh; return _sh.disk_usage(path).free / 1e9\n'
      'def cmd_index(a):')
A3 = "        with tempfile.TemporaryDirectory() as td:"
N3 = ("        if a.tmp: os.makedirs(a.tmp, exist_ok=True)\n"
      "        if free_gb(a.tmp or tempfile.gettempdir()) < 3.0: print(\"stopping: under 3 GB free on the download drive; partial table kept\"); return\n"
      "        if not getattr(r, \"listed\", True) and not head_ok(r.url):\n"
      "            pd.DataFrame([dict(year=a.year, file=r.file, url=r.url)]).to_csv(os.path.join(OUT, \"ais_bulk_missing_v1.csv\"), mode=\"a\", header=not os.path.exists(os.path.join(OUT, \"ais_bulk_missing_v1.csv\")), index=False); print(f\"  {r.file}: not on server, recorded\"); continue\n"
      "        with tempfile.TemporaryDirectory(dir=a.tmp) as td:")
A4 = 'ap.add_argument("--go", action="store_true")'
N4 = 'ap.add_argument("--tmp", default=None); ap.add_argument("--go", action="store_true")'
if "selftest" in sys.argv:
    assert (A1 in s or N1 in s) and (A3 in s or N3 in s) and (A4 in s or N4 in s), "anchor missing"; print("selftest ok: three anchors present"); sys.exit()
if N1 in s: print("already v0.1.2"); sys.exit()
s = s.replace(A1, N1).replace(A2, N2, 1).replace(A3, N3).replace(A4, N4).replace("hh_ais_bulk.py v0.1.1 --", "hh_ais_bulk.py v0.1.2 --", 1)
open(P, "w", encoding="utf-8").write(s); print("applied: synthesised listing + HEAD check (I1), --tmp (I2), 3 GB floor (I3); v0.1.2")
