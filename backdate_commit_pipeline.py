#!/usr/bin/env python3
"""Interactive backdated Git commit pipeline for Corporate-Finance-Financial-Markets-Basics.

Creates 2-5 (configurable) commits per day for Day-01 .. Day-30
(2025-09-01 .. 2025-09-30) with daytime IST (+05:30) timestamps, then
optionally pushes to origin main.
"""
import os
import json
import random
import subprocess
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
START = date(2025, 9, 1)
TOTAL_DAYS = 30
TZ = "+05:30"
TIMEOUT = 15            # seconds for every local git command
PUSH_TIMEOUT = 180      # network push needs longer than local commands
ROOT_FILES = ["README.md", "repo_metadata.json", "backdate_commit_pipeline.py"]
REVISION_NOTES = [
    "Revised formula notation and clarified variable names.",
    "Added a reminder to double-check units (percent vs decimal).",
    "Expanded the practice-exercise hints for self-study.",
    "Tidied wording in the theory section for readability.",
    "Cross-checked definitions against standard textbook notation.",
    "Added a short note on common student mistakes for this topic.",
]


def run(args, env=None, timeout=TIMEOUT, check=True):
    """Run a command inside ROOT with a timeout and return the CompletedProcess."""
    merged = os.environ.copy()
    if env:
        merged.update(env)
    try:
        proc = subprocess.run(args, cwd=ROOT, env=merged, capture_output=True,
                              text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"Timed out after {timeout}s: {' '.join(args)}")
    if check and proc.returncode != 0:
        detail = proc.stderr.strip() or proc.stdout.strip()
        raise RuntimeError(f"{' '.join(args)} failed: {detail}")
    return proc


def prepare_repo():
    """Remove stale lock, init repo if needed, and make sure identity is set."""
    lock = ROOT / ".git" / "index.lock"
    if lock.exists():
        lock.unlink()
        print("Removed stale .git/index.lock", flush=True)
    if not (ROOT / ".git").exists():
        run(["git", "init"])
        run(["git", "branch", "-M", "main"])
        print("Initialised new git repository on branch main", flush=True)
    for key, label in (("user.name", "Git user.name"), ("user.email", "Git user.email")):
        if not run(["git", "config", key], check=False).stdout.strip():
            value = ""
            while not value:
                value = input(f"{label} is not configured. Enter a value: ").strip()
            run(["git", "config", key, value])


def ask_remote():
    """Ask for the empty GitHub repository URL and register it as origin."""
    url = ""
    while not url:
        url = input("Empty GitHub repository URL (e.g. https://github.com/you/repo.git): ").strip()
    remotes = run(["git", "remote"], check=False).stdout.split()
    if "origin" in remotes:
        run(["git", "remote", "set-url", "origin", url])
    else:
        run(["git", "remote", "add", "origin", url])
    return url


def ask_int(prompt, default, low=1, high=50):
    """Prompt for an integer with a default value and bounds."""
    while True:
        raw = input(f"{prompt} [default {default}]: ").strip()
        if not raw:
            return default
        if raw.isdigit() and low <= int(raw) <= high:
            return int(raw)
        print(f"  Please enter a whole number between {low} and {high}.", flush=True)


def day_timestamps(day, n):
    """Return n sorted daytime timestamps (09:00-20:00 IST) for the given date."""
    base = datetime.combine(day, datetime.min.time())
    minutes = sorted(random.sample(range(9 * 60, 20 * 60), n))
    stamps = []
    for m in minutes:
        moment = base + timedelta(minutes=m, seconds=random.randint(0, 59))
        stamps.append(moment.strftime("%Y-%m-%dT%H:%M:%S") + TZ)
    return stamps


def day_files(index):
    """Files belonging to a day, in the order they are staged."""
    folder = f"Day-{index:02d}"
    files = [f"{folder}/README.md", f"{folder}/corp_fin.py", f"{folder}/metadata.json"]
    return ROOT_FILES + files if index == 1 else files


def split_chunks(files, n):
    """Split files into min(n, len(files)) consecutive, near-equal groups."""
    k = min(n, len(files))
    size, extra = divmod(len(files), k)
    chunks, pos = [], 0
    for i in range(k):
        step = size + (1 if i < extra else 0)
        chunks.append(files[pos:pos + step])
        pos += step
    return chunks


def commit_message(messages, i):
    """Pick the i-th message, cycling with a suffix if more than 5 are needed."""
    if i < len(messages):
        return messages[i]
    return f"{messages[i % len(messages)]} (follow-up {i // len(messages)})"


def process_day(index, lo, hi):
    """Create the backdated commits for one day; return a summary row."""
    folder = ROOT / f"Day-{index:02d}"
    meta = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
    day = START + timedelta(days=index - 1)
    n = random.randint(lo, hi)
    stamps = day_timestamps(day, n)
    chunks = split_chunks(day_files(index), n)
    readme = folder / "README.md"
    made = 0
    for i in range(n):
        if i < len(chunks):
            paths = chunks[i]
        else:
            note = REVISION_NOTES[(i - len(chunks)) % len(REVISION_NOTES)]
            with readme.open("a", encoding="utf-8") as fh:
                fh.write(f"\n\n> Revision note {i - len(chunks) + 1}: {note}\n")
            paths = [f"Day-{index:02d}/README.md"]
        msg = commit_message(meta["commit_messages"], i)
        run(["git", "add", "--"] + paths)
        if run(["git", "diff", "--cached", "--quiet"], check=False).returncode == 0:
            print(f"  [Day-{index:02d}] nothing new to commit, skipping #{i + 1}", flush=True)
            continue
        env = {"GIT_AUTHOR_DATE": stamps[i], "GIT_COMMITTER_DATE": stamps[i]}
        run(["git", "commit", "-m", msg], env=env)
        made += 1
        print(f"  [Day-{index:02d}] {i + 1}/{n} {stamps[i]}  {msg}", flush=True)
    return {"day": index, "date": day.isoformat(), "commits": made,
            "first": stamps[0][11:19], "last": stamps[-1][11:19]}


def print_summary(rows):
    """Print a compact table of everything that was committed."""
    print("\n" + "=" * 58, flush=True)
    print(f"{'Day':<8}{'Date':<14}{'Commits':<10}{'First':<10}{'Last':<10}", flush=True)
    print("-" * 58, flush=True)
    for r in rows:
        print(f"Day-{r['day']:02d}  {r['date']:<14}{r['commits']:<10}{r['first']:<10}{r['last']:<10}",
              flush=True)
    print("-" * 58, flush=True)
    print(f"Total commits: {sum(r['commits'] for r in rows)}", flush=True)


def main():
    """Entry point: prepare, prompt, commit day by day, summarise, optionally push."""
    print("=== Backdated commit pipeline: Corporate-Finance-Financial-Markets-Basics ===", flush=True)
    prepare_repo()
    ask_remote()
    lo = ask_int("Minimum commits per day", 2)
    hi = ask_int("Maximum commits per day", 5)
    if hi < lo:
        print(f"Maximum ({hi}) is below minimum ({lo}); using {lo} for both.", flush=True)
        hi = lo
    rows = []
    for index in range(1, TOTAL_DAYS + 1):
        print(f"\nDay-{index:02d} ({START + timedelta(days=index - 1)})", flush=True)
        rows.append(process_day(index, lo, hi))
    print_summary(rows)
    answer = input("Push all commits to origin main now? [y/N]: ").strip().lower()
    if answer == "y":
        try:
            run(["git", "push", "-u", "origin", "main"], timeout=PUSH_TIMEOUT)
            print("Push complete.", flush=True)
        except RuntimeError as err:
            print(f"Push failed: {err}", flush=True)
    else:
        print("Skipped push. Run `git push -u origin main` when ready.", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted by user.", flush=True)
    except RuntimeError as exc:
        print(f"\nError: {exc}", flush=True)
