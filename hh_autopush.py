#!/usr/bin/env python
r"""hh_autopush.py v0.1 (2026-10-18, CEAR v1.0.29) -- run a long job unattended, and commit and push its output while it runs.
Why: the overnight L1 run finished but the laptop crashed before the console could be saved; nothing that lives only in a console survives.
What it does:
  1. starts the command after '--' as a child process; stdout and stderr go line by line to LOG (and to the console);
  2. every --every minutes, and once at exit, stages LOG plus every path matching --paths (globs), commits '[autopush] TAG: ...' and pushes;
     before each push it runs 'git pull --rebase --autostash' so another session's commits are never overwritten (directive 18);
     a failed pull or push is logged and retried at the next tick, never forced;
  3. writes a heartbeat line (UTC and Eastern time, elapsed minutes, last log line) to LOG.hb, so a crash time can be dated afterwards;
  4. on a non-zero exit, Ctrl-C or an exception in the child, it still makes the final commit with the exit code in the message.
It stages only LOG, LOG.hb and the --paths matches, never 'git add -A', so credentials and Dropbox mirrors stay out (any path containing 'creds' is refused).
Usage: python hh_autopush.py --tag bb_no2 --every 15 --paths "met/l1_bb_no2_*" "met/l1_design_no2_*" -- python hh_l1_bb.py ...
       python hh_autopush.py --selftest     (builds a throwaway bare repo and two clones in a temp folder; touches nothing else)"""
import argparse, datetime as dt, glob, os, subprocess, sys, threading, time
def sh(args, cwd=None):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def stamp():
    u = dt.datetime.now(dt.timezone.utc)
    try:
        from zoneinfo import ZoneInfo; e = u.astimezone(ZoneInfo("America/New_York")).strftime("%H:%M %Z")
    except Exception: e = "ET n/a"
    return u.strftime("%Y-%m-%d %H:%M UTC") + " / " + e
def push(tag, log, paths, note, cwd=None):
    root = cwd or "."; files = [log, log + ".hb"] + sorted({os.path.relpath(f, root) for p in paths for f in glob.glob(os.path.join(root, p), recursive=True) if "creds" not in f.lower()})
    files = [f for f in files if os.path.exists(os.path.join(cwd or ".", f))]
    if not files: return "nothing to stage"
    sh(["git", "add", "--"] + files, cwd)
    c, out = sh(["git", "commit", "-m", f"[autopush] {tag}: {note} ({stamp()})"], cwd)
    if c != 0 and "nothing to commit" in out: return "no change"
    c, out = sh(["git", "pull", "--rebase", "--autostash", "origin", "main"], cwd)
    if c != 0: sh(["git", "rebase", "--abort"], cwd); return "pull failed, retry next tick: " + out[-200:]
    c, out = sh(["git", "push", "origin", "HEAD:main"], cwd)
    return "pushed" if c == 0 else "push failed, retry next tick: " + out[-200:]
def run(cmd, tag, every, paths, log, cwd=None):
    t0 = time.time(); last = [""]; fh = open(os.path.join(cwd or ".", log), "a", encoding="utf-8", buffering=1)
    fh.write(f"# autopush start {stamp()}: {' '.join(cmd)}\n")
    p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", bufsize=1)
    def pump():
        for line in p.stdout: fh.write(line); last[0] = line.rstrip(); print(line, end="", flush=True)
    th = threading.Thread(target=pump, daemon=True); th.start(); code = None
    try:
        nxt = time.time() + every * 60
        while p.poll() is None:
            time.sleep(min(5, max(0.05, every * 60 / 4)))
            if time.time() >= nxt:
                with open(os.path.join(cwd or ".", log + ".hb"), "a", encoding="utf-8") as hb: hb.write(f"{stamp()} elapsed {(time.time() - t0) / 60:.1f} min | {last[0][:160]}\n")
                fh.flush(); print("[autopush]", push(tag, log, paths, f"running, {(time.time() - t0) / 60:.0f} min", cwd), flush=True); nxt = time.time() + every * 60
        code = p.returncode
    except KeyboardInterrupt:
        p.terminate(); code = "interrupted"
    finally:
        th.join(timeout=10); fh.write(f"# autopush end {stamp()}: exit {code}\n"); fh.close()
        with open(os.path.join(cwd or ".", log + ".hb"), "a", encoding="utf-8") as hb: hb.write(f"{stamp()} END exit {code}\n")
        print("[autopush]", push(tag, log, paths, f"final, exit {code}", cwd), flush=True)
    return code
def selftest():
    import tempfile
    d = tempfile.mkdtemp(); bare = os.path.join(d, "o.git"); wc = os.path.join(d, "w"); wc2 = os.path.join(d, "w2")
    sh(["git", "init", "--bare", "-b", "main", bare]); sh(["git", "clone", bare, wc])
    for w in (wc,): sh(["git", "config", "user.email", "t@t"], w); sh(["git", "config", "user.name", "t"], w)
    open(os.path.join(wc, "README"), "w").write("x"); open(os.path.join(wc, "dropbox_creds.txt"), "w").write("SECRET")
    sh(["git", "add", "README"], wc); sh(["git", "commit", "-m", "init"], wc); sh(["git", "push", "origin", "HEAD:main"], wc)
    sh(["git", "clone", bare, wc2]); sh(["git", "config", "user.email", "u@u"], wc2); sh(["git", "config", "user.name", "u"], wc2)
    open(os.path.join(wc2, "other_session.md"), "w").write("y"); sh(["git", "add", "."], wc2); sh(["git", "commit", "-m", "other"], wc2); sh(["git", "push", "origin", "HEAD:main"], wc2)
    child = [sys.executable, "-c", "import time,sys\nfor i in range(6):\n print('iter',i,flush=True); open('met_ckpt.txt','w').write(str(i)); time.sleep(0.6)\nsys.exit(3)"]
    code = run(child, "selftest", 0.02, ["met_ckpt*"], "job_stdout.txt", cwd=wc)
    _, logs = sh(["git", "log", "--oneline", "origin/main"], wc); _, files = sh(["git", "ls-tree", "-r", "--name-only", "origin/main"], wc)
    assert code == 3 and "final, exit 3" in logs and "running" in logs, logs
    assert "job_stdout.txt" in files and "met_ckpt.txt" in files and "other_session.md" in files and "dropbox_creds.txt" not in files, files
    print("selftest ok: %d autopush commits incl. a running tick and the final one (exit 3); other session's commit kept by rebase; creds never staged" % logs.count("[autopush]"))
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    if "--" not in sys.argv: sys.exit("usage: hh_autopush.py --tag T [--every 15] [--paths G ...] [--log F] -- command ...")
    i = sys.argv.index("--"); ap = argparse.ArgumentParser(); ap.add_argument("--tag", required=True); ap.add_argument("--every", type=float, default=15)
    ap.add_argument("--paths", nargs="*", default=[]); ap.add_argument("--log"); a = ap.parse_args(sys.argv[1:i])
    sys.exit(0 if run(sys.argv[i + 1:], a.tag, a.every, a.paths, a.log or f"{a.tag}_stdout.txt") in (0, None) else 1)
