import os, re, sys, glob, shutil, hashlib, datetime as dt
import pandas as pd

# Migration plan for C:\Users\TimothyLeung -> E:\cear_8903. DRY RUN by default: prints the plan and writes
# inventory\migration_plan.csv. Nothing is copied, moved or deleted unless run with --commit AND you type YES.
#   ACTIVE  : current working set; stays on C (scripts use C:\Users\TimothyLeung flat) + verified backup copy on E
#   ARCHIVE : superseded scripts/outputs and earlier-chat pipeline; MOVED to E (copy, verify, then delete on C)
#   RAW     : source downloads (HPMS shapefiles/gdb, state zips); MOVED to E
#   DOCS    : MPC planning PDFs; MOVED to E
#   DELETE  : redundant or junk (BTS zips already extracted + re-downloadable; zero-byte cmd-paste artifacts;
#             .pyc; test satellite downloads already present in raw\)
#   LEAVE   : anything not matched (other projects, dotfiles, credentials) - untouched, never copied
HOME = r"C:\Users\TimothyLeung"
DEST = r"E:\cear_8903"
HASH_CAP = 200 * 2**20  # sha1-verify files up to 200 MB; size-verify larger ones

ACTIVE = ["hpms_panel_v11.py", "hpms_xwalk_geo.py", "hpms_fetch_bts.py", "sat_batch.py", "airq_pull.py", "aqs_clean.py",
          "ga511_poll.py", "inventory.py", "migrate.py",
          "hpms_chatham_201[1-5]_zip.csv", "hpms_chatham_2017_zip.csv", "hpms_chatham_2016_v4.csv",
          "hpms_chatham_2016_v3.csv", "hpms_chatham_20[12][0-9].csv", "hpms_chatham_20??.gpkg", "hpms_geo_*.gpkg",
          "hpms_offset_*.csv", "hpms_fs_transition_*.csv", "hpms_*_v11.csv", "hpms_year_factors_v11.csv",
          "hpms_xwalk_geo_v5.csv", "hpms_gain_check_2022_2024.csv", "hpms_aadt_default_flags.csv",
          "sat_collocated.csv.gz", "harmony_capabilities_*.json", "aqs_chatham_*_2008_2025.csv", "epa_*_2026.csv",
          "airnow_monthly_savannah.csv", "airnow_pull.csv", "airgeorgia_aqi_snapshot.csv", "gdot_aadt_*.csv",
          "gdot_corridors_long.csv", "report_aadt_extract.csv", "mpc_hits.csv", "tmas_ga_interstate.csv",
          "savannah_ksav_2008_2017.csv", "savannah_weather_paginated_2026.csv",
          "airq/", "ga511/", "sat_tempo/", "sat_tropomi/", "inventory/"]
ARCHIVE_CODE = ["hpms_panel_v[4-9].py", "hpms_panel_v10.py", "hpms_sr*.py", "hpms_route_code_v*.py",
                "hpms_decompress*.py", "hpms_routeid.py", "hpms_panel_check.py", "hpms_panel_stack.py",
                "hpms_panel_transition.py", "hpms_2016_*.py", "hpms_zip_inventory.py", "hpms_id_layout.py",
                "gdot_hpms*.py", "pull_all.py", "airnow_backfill.py", "tmas.py", "extract_aadt.py", "historical.py",
                "merge.py", "join_layers.py", "sat_pull.py"]
ARCHIVE_OUT = ["hpms_*_v[3-9].csv", "hpms_*_v10.csv", "hpms_route_code_panel*.csv", "hpms_sr_*.csv",
               "hpms_final_panel.csv", "hpms_fixed_panel.csv", "hpms_panel_3yr.csv", "hpms_placeholder_check.csv",
               "hpms_truck_coverage.csv", "hpms_coverage.csv", "hpms_common_cells.csv", "hpms_dirs_breakdown.csv",
               "hpms_2020_truck_check.csv", "hpms_corridors_clean_rows.csv", "hpms_2016_*.csv",
               "hpms_panel_diagnostic.csv", "hpms_panel_fs_by_year.csv", "hpms_zip_*.csv", "hpms_series_suggest.txt",
               "hpms_2018_2022_crosswalk_candidates.csv", "hpms_id_layout_check.csv", "hpms_chatham_2016_v2.csv",
               "hpms_chatham_2016_clean.csv", "hpms_chatham_2016_zip.csv", "hpms_chatham_open_years.csv",
               "hpms_chatham_panel_noyr2016.csv", "hpms_chatham_portroads.csv", "cear_analysis_matrix.csv",
               "cear_merged_2026.csv", "gdot_noaa_merged.csv"]
RAW = ["hpms_2020_bts/", "hpms_2024_bts/", "hpms_2011/", "hpms_2012/", "hpms_2013/", "hpms_2016/", "georgia20??.zip"]
DOCS = ["mpc_pdfs/"]
DELETE = ["hpms_2020_bts.zip", "hpms_2024_bts.zip", "*.pyc"]
JUNK = re.compile(r"[\[\]()]|^import |^\d+$")  # zero-byte files created by mis-pasted python at the cmd prompt
PROJECT_HINT = re.compile(r"(?i)^(hpms|aqs|airnow|airq|gdot|sat_|tempo|tropomi|ga511|cear|epa_|mpc|tmas|savannah|harmony)")


def match(name, pats, is_dir):
    for p in pats:
        if p.endswith("/"):
            if is_dir and name.lower() == p[:-1].lower():
                return True
        elif not is_dir and glob.fnmatch.fnmatch(name.lower(), p.lower()):
            return True
    return False


def tree(p):
    if os.path.isfile(p):
        return [p]
    return [os.path.join(r, f) for r, _, fs in os.walk(p) for f in fs]


def size(p):
    return sum(os.path.getsize(f) for f in tree(p))


def sha1(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def classify():
    plan = []
    for e in os.scandir(HOME):
        n, d = e.name, e.is_dir(follow_symlinks=False)
        try:
            s = size(e.path) if (d and (match(n, ACTIVE + RAW + DOCS, True))) else (0 if d else e.stat().st_size)
        except OSError:
            continue
        act, sub = "LEAVE", ""
        if not d and s == 0 and JUNK.search(n):
            act = "DELETE"
        elif match(n, DELETE, d):
            act = "DELETE"
        elif match(n, ACTIVE, d):
            act, sub = "ACTIVE", "active"
        elif match(n, ARCHIVE_CODE, d):
            act, sub = "ARCHIVE", r"archive\code"
        elif match(n, ARCHIVE_OUT, d):
            act, sub = "ARCHIVE", r"archive\outputs"
        elif match(n, RAW, d):
            act, sub = "RAW", "raw"
        elif match(n, DOCS, d):
            act, sub = "DOCS", "docs"
        plan.append({"name": n, "is_dir": d, "action": act, "dest": os.path.join(DEST, sub, n) if sub else "",
                     "gb": s / 2**30, "unclassified_project": act == "LEAVE" and bool(PROJECT_HINT.match(n))})
    # test downloads at the top of sat_* that already exist (same granule name) in raw\
    for p, ext in (("sat_tempo", ".nc4"), ("sat_tropomi", ".nc")):
        top = os.path.join(HOME, p)
        if not os.path.isdir(top):
            continue
        rawnames = {f.split("_", 1)[1] for f in os.listdir(os.path.join(top, "raw"))} if os.path.isdir(os.path.join(top, "raw")) else set()
        for f in os.listdir(top):
            fp = os.path.join(top, f)
            if os.path.isfile(fp) and f.endswith(ext) and "_" in f:
                act = "DELETE" if f.split("_", 1)[1] in rawnames else "LEAVE"
                plan.append({"name": os.path.join(p, f), "is_dir": False, "action": act,
                             "dest": "", "gb": os.path.getsize(fp) / 2**30, "unclassified_project": act == "LEAVE"})
    return pd.DataFrame(plan)


def copy_verify(src, dst):
    if os.path.isdir(src):
        shutil.copytree(src, dst, dirs_exist_ok=True)
    else:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
    bad = []
    for f in tree(src):
        g = os.path.join(dst, os.path.relpath(f, src)) if os.path.isdir(src) else dst
        if not os.path.exists(g) or os.path.getsize(g) != os.path.getsize(f):
            bad.append(f)
        elif os.path.getsize(f) <= HASH_CAP and sha1(f) != sha1(g):
            bad.append(f)
    return bad


def main():
    P = classify()
    pd.set_option("display.width", 220, "display.max_colwidth", 70, "display.max_rows", 500)
    os.makedirs(os.path.join(HOME, "inventory"), exist_ok=True)
    P.sort_values(["action", "name"]).to_csv(os.path.join(HOME, "inventory", "migration_plan.csv"), index=False)
    summ = P.groupby("action").agg(items=("name", "size"), gb=("gb", "sum")).round(3)
    print("plan summary:\n", summ.to_string())
    for a in ("DELETE", "RAW", "DOCS", "ARCHIVE", "ACTIVE"):
        s = P[P.action == a].sort_values("name")
        print(f"\n{a} ({len(s)}):\n" + "\n".join(f"  {r.name}{'/' if r.is_dir else ''}  {r.gb:.3f} GB" for r in s.itertuples()))
    u = P[P.unclassified_project]
    print(f"\nproject-looking files NOT classified (left in place): {len(u)}")
    print("\n".join(f"  {n}" for n in u.name) if len(u) else "  none")
    need = P[P.action.isin(["ACTIVE", "ARCHIVE", "RAW", "DOCS"])].gb.sum()
    free = shutil.disk_usage(DEST[:3]).free / 2**30 if os.path.exists(DEST[:3]) else float("nan")
    freed = P[P.action.isin(["ARCHIVE", "RAW", "DOCS", "DELETE"])].gb.sum()
    print(f"\nE: needs {need:.2f} GB, has {free:.2f} GB free | C: frees {freed:.2f} GB")
    print(f"plan written to {HOME}\\inventory\\migration_plan.csv")
    if "--commit" not in sys.argv:
        print("\nDRY RUN - nothing changed. Re-run with --commit to execute.")
        return
    if not need * 1.05 < free:
        sys.exit("not enough free space on E: - aborting")
    if input("Type YES to copy/verify/move/delete as listed: ").strip() != "YES":
        sys.exit("aborted")
    log = []
    for r in P[P.action.isin(["ACTIVE", "ARCHIVE", "RAW", "DOCS"])].itertuples():
        src = os.path.join(HOME, r.name)
        bad = copy_verify(src, r.dest)
        ok = not bad
        if ok and r.action != "ACTIVE":
            shutil.rmtree(src) if os.path.isdir(src) else os.remove(src)
        log.append({"name": r.name, "action": r.action, "verified": ok, "bad_files": len(bad),
                    "source_removed": ok and r.action != "ACTIVE"})
        print(f" {r.action:7s} {'OK ' if ok else 'BAD'} {r.name}" + ("" if ok else f"  ({len(bad)} mismatched - source kept)"))
    for r in P[P.action == "DELETE"].itertuples():
        src = os.path.join(HOME, r.name)
        try:
            os.remove(src)
            log.append({"name": r.name, "action": "DELETE", "verified": True, "bad_files": 0, "source_removed": True})
            print(f" DELETE  {r.name}")
        except OSError as ex:
            print(f" DELETE failed {r.name}: {ex}")
    pd.DataFrame(log).to_csv(os.path.join(DEST, f"migration_log_{dt.datetime.now():%Y%m%d_%H%M}.csv"), index=False)
    print(f"\nlog written to {DEST}")


if __name__ == "__main__":
    main()
