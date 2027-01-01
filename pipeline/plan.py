#!/usr/bin/env python3
"""Turn checked episodes into scheduled YouTube uploads.

Usage: plan.py scheduled.json episode_dir [...] [--private-test | --post-now]
scheduled.json: the output of youtube.py scheduled.
--post-now makes the video public as soon as it is uploaded, even when live is false. Only for a video the person asked to post now.
Writes upload.json into each episode folder that may be posted and prints its path, title and time.
"""
import json, os, sys
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from common import config, load_ledger


def slots(cfg, now, taken, n):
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
            if len(out) >= n:
                return out
    return out


def main(argv):
    private, now_ = "--private-test" in argv, "--post-now" in argv
    argv = [a for a in argv if not a.startswith("--")]
    cfg, posts, dirs = config(), json.load(open(argv[0])), argv[1:]
    if private and now_:
        sys.exit("choose --private-test or --post-now, not both")
    if not cfg["live"] and not private and not now_:
        sys.exit("config.json has live: false, so nothing may be scheduled publicly")
    done = {v.get("slug") for v in load_ledger(cfg)["videos"]}
    taken = [datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")) for p in posts if p.get("dueAt") and p["status"] in ("scheduled", "public")]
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
    times = [now] * len(ready) if private or now_ else slots(cfg, now, taken, len(ready))
    for (d, ep, video), t in zip(ready, times):
        src = "\n".join(f"- {s['url']}" for s in ep["sources"])
        # a scheduled video must be uploaded as private; YouTube makes it public at publishAt
        # AI label off, as the owner asked on 2026-12-31. check.py stops any video that YouTube would require it on.
        status = {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False}
        if now_:
            status["privacyStatus"] = "public"
        elif not private:
            status["publishAt"] = t.astimezone(ZoneInfo("UTC")).strftime("%Y-%m-%dT%H:%M:%SZ")
        out = {"file": os.path.abspath(video), "notify": not private, "video": {
            "snippet": {"title": ep["title"], "description": f"{ep['description']}\n\nSources:\n{src}",
                        "categoryId": ep.get("categoryId", cfg["youtube_category_id"])}, "status": status}}
        path = os.path.join(d, "upload.json")
        with open(path, "w") as f:
            json.dump(out, f, indent=1)
        print(path, "|", ep["title"], "|", "private test" if private else "public now" if now_ else t.isoformat(timespec="minutes"))


if __name__ == "__main__":
    main(sys.argv[1:])
