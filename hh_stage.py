"""hh_stage.py v0.1 (2026-10-15) -- failure-proof staging. git add has no conditionals; this does. Usage:
   python hh_stage.py -m "message" path1 path2 ...     (globs allowed)
Stages every path that exists, lists every path that does not in commit_missing_<stamp>.txt (also staged), commits with the message
prefixed by [MISSING n] when anything was absent, and never aborts the commit over an absent file. Prints what it did. Add --push to push."""
import sys, glob, subprocess, datetime
def sh(*a): return subprocess.run(a, capture_output=True, text=True)
args = sys.argv[1:]; push = "--push" in args; args = [a for a in args if a != "--push"]
msg = args[args.index("-m") + 1]; paths = [p for i, p in enumerate(args) if i not in (args.index("-m"), args.index("-m") + 1)]
have, missing = [], []
for p in paths:
    g = glob.glob(p); (have.extend(g) if g else missing.append(p))
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M")
if missing:
    fn = f"commit_missing_{stamp}.txt"; open(fn, "w").write("\n".join(missing) + "\n"); have.append(fn); msg = f"[MISSING {len(missing)}] " + msg
for p in have: r = sh("git", "add", "-f", p); print(("staged  " if r.returncode == 0 else "FAILED  ") + p + (" " + r.stderr.strip() if r.returncode else ""))
for p in missing: print("missing ", p)
r = sh("git", "commit", "-m", msg); print(r.stdout.strip() or r.stderr.strip())
if push: r = sh("git", "push"); print(r.stdout.strip(), r.stderr.strip())
