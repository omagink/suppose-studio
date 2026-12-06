#!/usr/bin/env python
"""Record a verified post, or add a stats check-in, in analytics/posts.csv.

New post:   python log_post.py post --file 2026-12-07-greg-day4.mp4 --series greg --platform instagram \
                --media-id 1812... --hook "Greg built the house..." --length 58 --mood playful --slot evening
Check-in:   python log_post.py stats --media-id 1812... --age 24h --views 1530 --likes 61 --comments 9 \
                --shares 2 --saves 3 --avg-watch 19.1 --skip 0.31
Only log a post after the platform returned a media/video id. Unknown metrics: leave them out
(they are stored as 'unavailable', never guessed).
"""
import argparse, csv, datetime, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
POSTS = os.path.join(ROOT, "analytics", "posts.csv")
STATS = os.path.join(ROOT, "analytics", "stats.csv")
PF = ["posted_at", "file", "series", "platform", "media_id", "hook", "length_s", "mood", "slot", "notes"]
SF = ["checked_at", "media_id", "age", "views", "likes", "comments", "shares", "saves",
      "avg_watch_s", "skip_rate", "follows", "notes"]


def append(path, fields, row):
    new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fields)
        if new: w.writeheader()
        w.writerow({k: ("unavailable" if row.get(k) in (None, "") else row[k]) for k in fields})


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("kind", choices=["post", "stats"])
    for k in ["file", "series", "platform", "media-id", "hook", "length", "mood", "slot", "notes",
              "age", "views", "likes", "comments", "shares", "saves", "avg-watch", "skip", "follows"]:
        ap.add_argument("--" + k)
    a = vars(ap.parse_args()); now = datetime.datetime.now().astimezone().isoformat(timespec="minutes")
    if a["kind"] == "post":
        append(POSTS, PF, {"posted_at": now, "file": a["file"], "series": a["series"], "platform": a["platform"],
                           "media_id": a["media_id"], "hook": a["hook"], "length_s": a["length"],
                           "mood": a["mood"], "slot": a["slot"], "notes": a["notes"]})
    else:
        append(STATS, SF, {"checked_at": now, "media_id": a["media_id"], "age": a["age"], "views": a["views"],
                           "likes": a["likes"], "comments": a["comments"], "shares": a["shares"],
                           "saves": a["saves"], "avg_watch_s": a["avg_watch"], "skip_rate": a["skip"],
                           "follows": a["follows"], "notes": a["notes"]})
    print("logged")


if __name__ == "__main__":
    main()
