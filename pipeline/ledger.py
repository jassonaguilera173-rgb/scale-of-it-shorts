#!/usr/bin/env python3
"""The list of every video made, used for duplicate checks and learning.

ledger.py add episode_dir youtube_id due_at   record an uploaded video
ledger.py sync                                    add live videos from YouTube, refresh views, print a ranking
"""
import json, os, sys, urllib.request
from common import config, load_ledger, save_ledger, fingerprint


def yt(path):
    return json.load(urllib.request.urlopen(f"https://www.googleapis.com/youtube/v3/{path}&key={os.environ['YOUTUBE_API_KEY']}"))


def sync(cfg, led):
    uploads, page, ids = "UU" + cfg["youtube_channel_id"][2:], "", []
    while True:
        r = yt(f"playlistItems?part=contentDetails&maxResults=50&playlistId={uploads}{page}")
        ids += [i["contentDetails"]["videoId"] for i in r["items"]]
        if "nextPageToken" not in r: break
        page = "&pageToken=" + r["nextPageToken"]
    live = []
    for i in range(0, len(ids), 50):
        live += yt(f"videos?part=snippet,statistics&id={','.join(ids[i:i + 50])}")["items"]
    claimed = {v.get("youtube_id") for v in led["videos"]}
    for it in live:
        row = next((v for v in led["videos"] if v.get("youtube_id") == it["id"]), None)
        if not row and it["id"] not in claimed:
            row = next((v for v in led["videos"] if v["title"] == it["snippet"]["title"] and not v.get("youtube_id")), None)
        if not row:
            row = {"title": it["snippet"]["title"]}; led["videos"].append(row)
        s = it["statistics"]
        row.update(youtube_id=it["id"], published=it["snippet"]["publishedAt"], views=int(s.get("viewCount", 0)), likes=int(s.get("likeCount", 0)), comments=int(s.get("commentCount", 0)))
    for v in sorted((v for v in led["videos"] if "views" in v), key=lambda v: -v["views"]):
        print(f"{v['views']:>8} views {v['likes']:>5} likes  {v['published'][:10]}  {v['title']}")


def main(a):
    cfg = config(); led = load_ledger(cfg)
    if a[0] == "add":
        ep = json.load(open(os.path.join(a[1], "episode.json"))); chk = json.load(open(os.path.join(a[1], "check.json")))
        led["videos"].append({"slug": ep["slug"], "title": ep["title"], "script": " ".join(ep["lines"]), "frames": chk["frames"],
                              "story": ep["story"], "structure": ep["structure"], "category": ep.get("category"), "youtube_id": a[2], "due": a[3]})
    elif a[0] == "sync":
        sync(cfg, led)
    elif a[0] == "seed":  # seed "title" file.mp4 [script]: attach a fingerprint to an older video
        row = next((v for v in led["videos"] if v["title"] == a[1]), None)
        if not row: row = {"title": a[1]}; led["videos"].append(row)
        row["frames"] = fingerprint(a[2])
        if len(a) > 3: row["script"] = a[3]
    save_ledger(cfg, led)


if __name__ == "__main__":
    main(sys.argv[1:])
