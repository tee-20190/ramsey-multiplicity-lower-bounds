"""Check this repository: first the file hashes, then the exact verification programs.

    python verify_all.py                    quick checks (a few minutes)
    python verify_all.py full               every check that needs only the Python standard library
    python verify_all.py extended           also the recounts that need g++ or NumPy
    python verify_all.py --only ID ...      selected checks
    python verify_all.py --list             show the checks and stop

Use Python 3.10 or later. The checks are listed in verification/checks.json. Each program runs in its own process with
the options -E -s -S -B, so that environment variables and installed packages cannot replace a module. A check passes
only if the program exits with code 0 and its last line is the expected one.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODES = ("quick", "full", "extended")


def fail(text):
    print("FAIL", text, flush=True)
    raise SystemExit(1)


def manifest():
    """Every file is listed once in SHA256SUMS.txt with the right hash, and nothing else is present."""
    listed = {}
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        if name in listed:
            fail("listed twice: " + name)
        listed[name] = digest
    present = set()
    for path in ROOT.rglob("*"):
        name = path.relative_to(ROOT).as_posix()
        if path.is_dir() or name == "SHA256SUMS.txt" or name.split("/")[0] == ".git":
            continue
        present.add(name)
    if present != set(listed):
        fail("files missing or not listed: " + ", ".join(sorted(present ^ set(listed))[:10]))
    for name, digest in listed.items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            fail("wrong hash: " + name)
    print("PASS manifest,", len(listed), "files", flush=True)


def missing(check):
    out = []
    if "g++" in check.get("needs", []) and not shutil.which("g++"):
        out.append("g++")
    if "numpy" in check.get("needs", []):
        if subprocess.run([sys.executable, "-E", "-s", "-c", "import numpy"], capture_output=True).returncode:
            out.append("numpy")
    return out


def run(check):
    options = ["-E", "-s", "-B"] + ([] if "numpy" in check.get("needs", []) else ["-S"])
    start = time.time()
    done = subprocess.run([sys.executable, *options, *check["argv"]], cwd=ROOT / "verification" / check["dir"],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    text = done.stdout.decode("utf-8", "replace")
    lines = [x.rstrip() for x in text.splitlines() if x.strip()]
    ok = done.returncode == 0 and bool(lines) and lines[-1] == check["last_line"]
    print("PASS" if ok else "FAIL", check["id"], f"({time.time() - start:.0f} s)", flush=True)
    if not ok:
        print(f"  exit code {done.returncode}, expected last line: {check['last_line']}\n  " + "\n  ".join(lines[-12:]), flush=True)
    return ok


def main():
    if sys.version_info < (3, 10):
        fail("Python 3.10 or later is needed")
    if not __debug__:
        fail("do not use the option -O, since some programs use assertions")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", nargs="?", choices=MODES, default="quick")
    p.add_argument("--only", nargs="+", metavar="ID")
    p.add_argument("--jobs", type=int, default=1, help="number of programs that run at the same time")
    p.add_argument("--list", action="store_true")
    a = p.parse_args()
    manifest()
    checks = json.loads((ROOT / "verification" / "checks.json").read_text(encoding="utf-8"))["checks"]
    ids = [c["id"] for c in checks]
    if len(set(ids)) != len(ids) or any(c["mode"] not in MODES for c in checks):
        fail("bad list of checks")
    if a.list:
        for c in checks:
            print(f"{c['id']:<24} {c['mode']:<9} about {c['seconds']:>5} s  {c['what']}")
        return
    if a.only:
        if set(a.only) - set(ids):
            fail("unknown: " + ", ".join(sorted(set(a.only) - set(ids))))
        todo = [c for c in checks if c["id"] in a.only]
    else:
        todo = [c for c in checks if MODES.index(c["mode"]) <= MODES.index(a.mode)]
    for c in todo:
        if missing(c):
            fail(f"{c['id']} needs " + " and ".join(missing(c)))
    with ThreadPoolExecutor(max(1, a.jobs)) as pool:
        results = list(pool.map(run, todo))
    if not all(results):
        fail(f"{results.count(False)} of {len(results)} checks")
    left = len(checks) - len(todo)
    print(f"PASS {len(todo)} checks" + (f", {left} not run in this mode" if left else ", all checks of this repository"))


if __name__ == "__main__":
    main()
