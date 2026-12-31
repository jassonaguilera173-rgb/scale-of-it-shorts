#!/usr/bin/env python3
"""Turn checked episodes into Buffer posts with dates.

Usage: plan.py buffer_posts.json buffer_channel_id episode_dir [...] [--private-test]
buffer_posts.json: the channel's Buffer posts (scheduled, sending, sent in the last 2 days, error) as list_posts returns them.
Prints one JSON object per episode: {"dir", "file", "size", "post"}; upload "file" with upload_asset,
put the asset id where ASSET_ID stands, and pass "post" to create_post.
"""
import json, os, sys
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from common import config, load_ledger


def slots(cfg, now, taken, queued, n):
    tz, out, day = ZoneInfo(cfg["timezone"]), [], now.astimezone(ZoneInfo(cfg["timezone"])).date()
    earliest = now + timedelta(minutes=cfg["min_lead_minutes"])
    for i in range(60):
        for hm in cfg["post_times"]:
            h, m = map(int, hm.split(":"))
            t = datetime(day.year, day.month, day.day, h, m, tzinfo=tz) + timedelta(days=i)
            near = [x for x in taken + out if abs(x - t) < timedelta(hours=24)]
            clash = any(abs(x - t) < timedelta(hours=2) for x in near)
            # any 24 h window holding t must stay within the plan's limit
            full = any(sum(w <= x < w + timedelta(hours=24) for x in near + [t]) > cfg["max_posts_per_24h"] for w in near + [t])
            if t >= earliest and not clash and not full:
                out.append(t)
            if len(out) >= min(n, max(0, cfg["queue_limit"] - queued)):
                return out
    return out


def main(argv):
    private = "--private-test" in argv
    argv = [a for a in argv if a != "--private-test"]
    cfg, posts, channel, dirs = config(), json.load(open(argv[0])), argv[1], argv[2:]
    if not cfg["live"] and not private:
        sys.exit("config.json has live: false, so nothing may be scheduled publicly")
    posts = [e.get("node", e) for e in (posts["edges"] if isinstance(posts, dict) else posts)]
    done = {v.get("slug") for v in load_ledger(cfg)["videos"]}
    taken = [datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")) for p in posts if p.get("dueAt") and p.get("status") != "error"]
    queued = sum(p.get("status") in ("scheduled", "sending") for p in posts)
    ready = []
    for d in dirs:
        ep, chk = json.load(open(os.path.join(d, "episode.json"))), json.load(open(os.path.join(d, "check.json")))
        video = os.path.join(d, "video.mp4")
        if not chk["pass"] or os.path.getmtime(video) > os.path.getmtime(os.path.join(d, "check.json")):
            print(f"skipping {ep['slug']}: not passed, or changed since its check", file=sys.stderr)
        elif ep["slug"] in done:
            print(f"skipping {ep['slug']}: already in the ledger", file=sys.stderr)
        else:
            ready.append((d, ep, video))
    now = datetime.now(ZoneInfo("UTC"))
    times = [now] * len(ready) if private else slots(cfg, now, taken, queued, len(ready))
    if len(times) < len(ready):
        print(f"queue has room for {len(times)} of {len(ready)}; the rest wait for the next run", file=sys.stderr)
    for (d, ep, video), t in zip(ready, times):
        src = "\n".join(f"- {s['url']}" for s in ep["sources"])
        post = {"channelId": channel, "schedulingType": "automatic", "text": f"{ep['description']}\n\nSources:\n{src}",
                "assets": [{"video": {"id": "ASSET_ID"}}],
                "metadata": {"youtube": {"type": "short", "title": ep["title"], "categoryId": ep.get("categoryId", cfg["youtube_category_id"]),
                                         "privacy": "private" if private else "public", "madeForKids": False, "isAiGenerated": True,
                                         "notifySubscribers": not private}}}
        post.update({"mode": "shareNow"} if private else {"mode": "customScheduled", "dueAt": t.isoformat(timespec="seconds")})
        print(json.dumps({"dir": d, "file": os.path.abspath(video), "size": os.path.getsize(video), "post": post}))


if __name__ == "__main__":
    main(sys.argv[1:])
