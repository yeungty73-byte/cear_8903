#!/usr/bin/env python
r"""hh_autopush.py v0.2 (2026-10-18, CEAR v1.0.29) -- run a long job unattended, and commit and push its output while it runs.
v0.2 fixes the Windows failure of v0.1 ('unable to unlink old job_stdout.txt: Invalid argument', then a stuck .git/rebase-merge):
  Windows locks a file that a process holds open, and v0.1 committed the live log it was still writing, so 'git pull --rebase' could not
  rewrite it. Now the live log (<tag>_live.log) is never committed and is listed in .git/info/exclude; each tick copies it to
  <tag>_stdout.txt, a closed file, and commits that copy. A failed rebase is ended with 'git rebase --abort', then '--quit' if a
  rebase directory is still present, so the next tick starts clean.
What it does:
  1. starts the command after '--'; its stdout and stderr go line by line to the live log and to the console;
  2. every --every minutes, and once at exit (also after a crash, a non-zero exit or Ctrl-C), snapshots the log, stages the snapshot,
     the heartbeat and every --paths match, commits '[autopush] TAG: ...', runs 'git pull --rebase --autostash', and pushes;
     a failed pull or push is retried at the next tick, never forced;
  3. appends a heartbeat (UTC and Eastern time, elapsed minutes, last log line) to <tag>_stdout.txt.hb, so a crash can be dated;
  4. stages only those files, never 'git add -A', and refuses any path containing 'creds'.
Usage: python hh_autopush.py --tag bb_no2 --every 5 --paths "met/l1_bb_no2_*" "met/l1_design_no2_*" -- python hh_l1_bb.py ...
       python hh_autopush.py --selftest     (throwaway bare repo and two clones in a temp folder)"""
import argparse, datetime as dt, glob, os, shutil, subprocess, sys, threading, time
def sh(args, cwd=None):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def stamp():
    u = dt.datetime.now(dt.timezone.utc)
    try:
        from zoneinfo import ZoneInfo; e = u.astimezone(ZoneInfo("America/New_York")).strftime("%H:%M %Z")
    except Exception: e = "ET n/a"
    return u.strftime("%Y-%m-%d %H:%M UTC") + " / " + e
def end_rebase(cwd):
    sh(["git", "rebase", "--abort"], cwd)
    gd = os.path.join(cwd or ".", ".git")
    if os.path.isdir(os.path.join(gd, "rebase-merge")) or os.path.isdir(os.path.join(gd, "rebase-apply")): sh(["git", "rebase", "--quit"], cwd)
def exclude(live, cwd):
    p = os.path.join(cwd or ".", ".git", "info", "exclude")
    try:
        os.makedirs(os.path.dirname(p), exist_ok=True); cur = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
        if live not in cur.split(): open(p, "a", encoding="utf-8").write(("\n" if cur and not cur.endswith("\n") else "") + live + "\n")
    except OSError: pass
def push(tag, live, snap, paths, note, cwd=None):
    root = cwd or "."
    try: shutil.copyfile(os.path.join(root, live), os.path.join(root, snap))
    except OSError as e: return f"snapshot failed: {e}"
    files = [snap, snap + ".hb"] + sorted({os.path.relpath(f, root) for p in paths for f in glob.glob(os.path.join(root, p), recursive=True) if "creds" not in f.lower()})
    files = [f for f in files if os.path.exists(os.path.join(root, f)) and f != live]
    sh(["git", "add", "--"] + files, cwd)
    c, out = sh(["git", "commit", "-m", f"[autopush] {tag}: {note} ({stamp()})"], cwd)
    if c != 0 and "nothing" in out: return "no change"
    c, out = sh(["git", "pull", "--rebase", "--autostash", "origin", "main"], cwd)
    if c != 0: end_rebase(cwd); return "pull failed, retry next tick: " + out[-200:]
    c, out = sh(["git", "push", "origin", "HEAD:main"], cwd)
    return "pushed" if c == 0 else "push failed, retry next tick: " + out[-200:]
def run(cmd, tag, every, paths, cwd=None):
    live, snap = f"{tag}_live.log", f"{tag}_stdout.txt"; root = cwd or "."; exclude(live, cwd); end_rebase(cwd)
    t0 = time.time(); last = [""]; fh = open(os.path.join(root, live), "a", encoding="utf-8", buffering=1)
    fh.write(f"# autopush start {stamp()}: {' '.join(cmd)}\n")
    p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", bufsize=1)
    def pump():
        for line in p.stdout: fh.write(line); last[0] = line.rstrip(); print(line, end="", flush=True)
    th = threading.Thread(target=pump, daemon=True); th.start(); code = None
    hb = lambda s: open(os.path.join(root, snap + ".hb"), "a", encoding="utf-8").write(s)
    try:
        nxt = time.time() + every * 60
        while p.poll() is None:
            time.sleep(min(5, max(0.05, every * 60 / 4)))
            if time.time() >= nxt:
                hb(f"{stamp()} elapsed {(time.time() - t0) / 60:.1f} min | {last[0][:160]}\n"); fh.flush()
                print("[autopush]", push(tag, live, snap, paths, f"running, {(time.time() - t0) / 60:.0f} min", cwd), flush=True); nxt = time.time() + every * 60
        code = p.returncode
    except KeyboardInterrupt:
        p.terminate(); code = "interrupted"
    finally:
        th.join(timeout=10); fh.write(f"# autopush end {stamp()}: exit {code}\n"); fh.close(); hb(f"{stamp()} END exit {code}\n")
        print("[autopush]", push(tag, live, snap, paths, f"final, exit {code}", cwd), flush=True)
    return code
def selftest():
    import tempfile
    d = tempfile.mkdtemp(); bare = os.path.join(d, "o.git"); wc = os.path.join(d, "w"); wc2 = os.path.join(d, "w2")
    sh(["git", "init", "--bare", "-b", "main", bare]); sh(["git", "clone", bare, wc])
    sh(["git", "config", "user.email", "t@t"], wc); sh(["git", "config", "user.name", "t"], wc)
    open(os.path.join(wc, "README"), "w").write("x"); open(os.path.join(wc, "dropbox_creds.txt"), "w").write("SECRET")
    sh(["git", "add", "README"], wc); sh(["git", "commit", "-m", "init"], wc); sh(["git", "push", "origin", "HEAD:main"], wc)
    sh(["git", "clone", bare, wc2]); sh(["git", "config", "user.email", "u@u"], wc2); sh(["git", "config", "user.name", "u"], wc2)
    open(os.path.join(wc2, "other_session.md"), "w").write("y"); sh(["git", "add", "."], wc2); sh(["git", "commit", "-m", "other"], wc2); sh(["git", "push", "origin", "HEAD:main"], wc2)
    child = [sys.executable, "-c", "import time,sys\nfor i in range(6):\n print('iter',i,flush=True); open('met_ckpt.txt','w').write(str(i)); time.sleep(0.6)\nsys.exit(3)"]
    code = run(child, "selftest", 0.02, ["met_ckpt*", "*creds*"], cwd=wc)
    _, logs = sh(["git", "log", "--oneline", "origin/main"], wc); _, files = sh(["git", "ls-tree", "-r", "--name-only", "origin/main"], wc)
    snap = open(os.path.join(wc, "selftest_stdout.txt"), encoding="utf-8").read()
    assert code == 3 and "final, exit 3" in logs and "running" in logs, logs
    assert "selftest_stdout.txt" in files and "met_ckpt.txt" in files and "other_session.md" in files, files
    assert "dropbox_creds.txt" not in files and "selftest_live.log" not in files and "iter 5" in snap and "exit 3" in snap, (files, snap)
    print("selftest ok: %d autopush commits (running ticks and final, exit 3); snapshot committed, live log never; other session's commit kept; creds refused" % logs.count("[autopush]"))
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    if "--" not in sys.argv: sys.exit("usage: hh_autopush.py --tag T [--every 15] [--paths G ...] -- command ...")
    i = sys.argv.index("--"); ap = argparse.ArgumentParser(); ap.add_argument("--tag", required=True); ap.add_argument("--every", type=float, default=15)
    ap.add_argument("--paths", nargs="*", default=[]); a = ap.parse_args(sys.argv[1:i])
    sys.exit(0 if run(sys.argv[i + 1:], a.tag, a.every, a.paths) in (0, None) else 1)
