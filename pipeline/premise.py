#!/usr/bin/env python3
"""Look for existing videos with the same premise, before writing a script.

Usage: premise.py episode_dir "exact premise in a searcher's words"
Uses ONE YouTube search. The key allows roughly 90 to 100 searches a day, shared by the whole project, so run it once per
idea that is seriously considered. Prints the most viewed matches and saves them in premise.json. Read the list:
different words can still be the same story. Exit code 1 means a near-identical title already did well: drop the idea.
"""
import json, os, sys, urllib.error, urllib.parse, urllib.request
from common import overlap

API = os.environ.get("YOUTUBE_API_BASE", "https://www.googleapis.com")
POPULAR, SAME = 100_000, 0.5


def get(path, **q):
    q["key"] = os.environ["YOUTUBE_API_KEY"]
    try:
        return json.load(urllib.request.urlopen(f"{API}/youtube/v3/{path}?{urllib.parse.urlencode(q)}", timeout=60))
    except urllib.error.HTTPError as e:
        if e.code in (403, 429):
            sys.exit("today's YouTube search allowance is used up (it resets at midnight Pacific); this premise is NOT checked")
        sys.exit(f"YouTube search failed ({e.code}); this premise is NOT checked")


def main(d, premise):
    found = get("search", part="snippet", type="video", videoDuration="short", maxResults=25, q=premise)["items"]
    ids = ",".join(i["id"]["videoId"] for i in found)
    vids = get("videos", part="snippet,statistics", id=ids)["items"] if ids else []
    rows = sorted(({"title": v["snippet"]["title"], "views": int(v["statistics"].get("viewCount", 0)), "same": round(overlap(premise, v["snippet"]["title"]), 2),
                    "url": "https://youtu.be/" + v["id"]} for v in vids), key=lambda r: -r["views"])
    copies = [r for r in rows if r["same"] >= SAME and r["views"] >= POPULAR]
    os.makedirs(d, exist_ok=True)
    json.dump({"premise": premise, "copies": copies, "results": rows}, open(os.path.join(d, "premise.json"), "w"), indent=1)
    for r in rows[:12]:
        print(f"{r['views']:>12,}  {r['same']:.0%} same words  {r['title']}  {r['url']}")
    print("DROP: near-identical videos already did well" if copies else "No near-identical title found. Read the list above for the same story in other words.")
    return 1 if copies else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
