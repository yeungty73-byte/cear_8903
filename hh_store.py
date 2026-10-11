"""hh_store.py v0.1 -- CEAR CS 8903, 2026-10-10 (chat v1.0.13)
Storage discipline for met/ data products after GitHub's 25 MB web-upload refusal ("Yowza").
Rules: (1) long form, no repeated strings -- site/param/method/unit/lat/lon live once in a lookup table;
(2) gzip CSV (pandas reads it natively; diffable after `git diff --textconv`); Parquet would be smaller still but adds
a pyarrow dependency to every reader, so not yet; (3) one file per natural partition (param x year) and, if a partition
still exceeds max_mb, an automatic row-chunk split ..._part01.csv.gz, ..._part02.csv.gz; (4) a manifest row per file.
Measured on the AQS pulls: hourly 9.13 MB -> 174 KB (52x); daily 17.5 MB -> 98 KB (dedup across pollutant standards 6x, gzip 30x).
Usage (library):  from hh_store import write_gz_split, read_gz_glob
"""
import glob, gzip, hashlib, io, json, os
import pandas as pd
def _sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()
def write_gz_split(df, prefix, by=None, max_mb=20, manifest="met/_store_manifest.jsonl"):
    """df -> prefix[_key].csv.gz, one file per value of `by` (column name or list), each split into _partNN if > max_mb."""
    os.makedirs(os.path.dirname(prefix) or ".", exist_ok=True); written = []
    groups = [((), df)] if by is None else list(df.groupby(by))
    for key, g in groups:
        key = key if isinstance(key, tuple) else (key,)
        base = prefix + ("".join(f"_{k}" for k in key) if key else "")
        buf = io.BytesIO(); g.to_csv(buf, index=False, compression="gzip"); size = buf.tell()
        nparts = max(1, int(-(-size // int(max_mb * 1024 * 1024))))
        if nparts == 1:
            open(base + ".csv.gz", "wb").write(buf.getvalue()); written.append(base + ".csv.gz")
        else:
            step = -(-len(g) // nparts)
            for i in range(nparts):
                p = f"{base}_part{i+1:02d}.csv.gz"; g.iloc[i*step:(i+1)*step].to_csv(p, index=False, compression="gzip"); written.append(p)
    with open(manifest, "a") as f:
        for p in written: f.write(json.dumps(dict(time=pd.Timestamp.now("UTC").isoformat(), path=p, bytes=os.path.getsize(p), sha256=_sha(p))) + "\n")
    return written
def read_gz_glob(pattern, **kw):
    """Concatenate every file matching the glob (e.g. 'met/aqs_hourly/88101_*.csv.gz')."""
    files = sorted(glob.glob(pattern))
    if not files: raise FileNotFoundError(pattern)
    return pd.concat([pd.read_csv(f, **kw) for f in files], ignore_index=True)
if __name__ == "__main__":
    import numpy as np
    t = pd.DataFrame({"k": np.repeat([1, 2], 50000), "v": np.random.default_rng(0).normal(size=100000)})
    w = write_gz_split(t, "/tmp/_store_test", by="k", max_mb=0.3, manifest="/tmp/_m.jsonl")
    back = pd.concat([pd.read_csv(p) for p in w]); assert len(back) == len(t) and len(w) >= 2; print("selftest ok:", len(w), "files")
