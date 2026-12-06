#!/usr/bin/env python
"""Put a finished, QA-passed video at a public URL so Windsor can post it.

Usage: python publish_prep.py out.mp4 <slug>
- refuses if qa.py fails, or if <date>-<slug> is already in analytics/posts.csv (no double posts)
- copies to published/<YYYY-MM-DD>-<slug>.mp4, commits and pushes
- checks the raw URL answers 200 with the right size, then prints it
The posting itself (Instagram create_video_post, YouTube upload_video) is done by
Claude with the Windsor tools, followed by log_post.py.
"""
import csv, datetime, os, shutil, subprocess, sys, time, zoneinfo

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REPO = "omagink/suppose-studio"


def main():
    src, slug = sys.argv[1], sys.argv[2]
    if subprocess.call([sys.executable, os.path.join(ROOT, "pipeline", "qa.py"), src]) != 0:
        sys.exit("QA failed: not publishing")
    day = datetime.datetime.now(zoneinfo.ZoneInfo("America/New_York")).strftime("%Y-%m-%d")
    name = f"{day}-{slug}.mp4"
    log = os.path.join(ROOT, "analytics", "posts.csv")
    if os.path.exists(log) and any(r.get("file") == name for r in csv.DictReader(open(log))):
        sys.exit(f"{name} already logged as posted: refusing duplicate")
    dst = os.path.join(ROOT, "published", name)
    shutil.copy(src, dst)
    g = lambda *a: subprocess.run(["git", "-C", ROOT, *a], check=True)
    g("add", dst)
    g("commit", "-qm", f"Publish {name}\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>")
    g("-c", "push.negotiate=true", "push", "-q", "origin", "HEAD")
    # Prefer GitHub Pages (serves Content-Type video/mp4, which Instagram likes);
    # fall back to raw.githubusercontent.com (application/octet-stream).
    owner, repo = REPO.split("/")
    pages = f"https://{owner}.github.io/{repo}/published/{name}"
    raw = f"https://raw.githubusercontent.com/{REPO}/main/published/{name}"
    size = os.path.getsize(dst)
    for attempt in range(18):
        for url in (pages, raw):
            r = subprocess.run(["curl", "-sIL", url], capture_output=True, text=True).stdout.lower()
            ok = " 200" in r.split("\n\n")[-1] or "http/2 200" in r
            if ok and str(size) in r:
                if url == raw and attempt < 9:
                    continue  # give Pages ~90 s to deploy before settling for raw
                print(url); return
        time.sleep(10)
    sys.exit("pushed, but no public URL is serving the file yet: retry before posting")


if __name__ == "__main__":
    main()
