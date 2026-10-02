import os, sys, zipfile, requests

D = r"C:\Users\TimothyLeung" + "\\"
ITEMS = {"2024": "5e6a977c2d7c4ec1bdc82e684d3384f2", "2020": "c199f2799b724ffbacf4cafe3ee03e55"}
URLS = ["https://www.arcgis.com/sharing/rest/content/items/{i}/data",
        "https://geodata.bts.gov/api/download/v1/items/{i}/filegdb?layers=0"]


def fetch(yr, item):
    z = D + f"hpms_{yr}_bts.zip"
    if not os.path.exists(z):
        for u in URLS:
            url = u.format(i=item)
            print(f"{yr}: trying {url}", flush=True)
            try:
                with requests.get(url, stream=True, timeout=120, allow_redirects=True) as r:
                    ct = r.headers.get("content-type", "")
                    print(f"  status {r.status_code} | {ct} | {r.headers.get('content-length', '?')} bytes")
                    if r.status_code != 200 or "json" in ct or "html" in ct:
                        print("  ", r.text[:200] if "json" in ct or "html" in ct else "")
                        continue
                    n = 0
                    with open(z + ".part", "wb") as f:
                        for c in r.iter_content(1 << 20):
                            f.write(c)
                            n += len(c)
                            if n % (100 << 20) < (1 << 20):
                                print(f"  {n >> 20} MB", flush=True)
                os.replace(z + ".part", z)
                break
            except Exception as e:
                print("  failed:", str(e)[:150])
        else:
            print(f"{yr}: no URL worked - use the Download button on the BTS page, save as {z}, rerun")
            return
    out = D + f"hpms_{yr}_bts"
    with zipfile.ZipFile(z) as zf:
        zf.extractall(out)
    gdbs = [os.path.join(r, d) for r, ds, _ in os.walk(out) for d in ds if d.lower().endswith(".gdb")]
    print(f"{yr}: extracted -> {gdbs}")


for yr in (sys.argv[1:] or ITEMS):
    fetch(yr, ITEMS[yr])
