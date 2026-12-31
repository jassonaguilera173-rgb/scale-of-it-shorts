#!/usr/bin/env python3
"""ElevenLabs credits left this month. Run it alone to see the balance.

Uses the real balance when the API key may read it (permission "User: read"). Otherwise it adds up what
tools/clone-narrate.py logged in the last 31 days, which misses anything narrated another way.
"""
import json, os, sys, time, urllib.error, urllib.request
from common import config


def load(path):
    return json.load(open(path)) if os.path.exists(path) else []


def left():
    """Return (credits left, how we know)."""
    v = config()["voice"]
    try:
        r = json.load(urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}), timeout=30))
        return r["character_limit"] - r["character_count"], "ElevenLabs balance"
    except urllib.error.HTTPError as e:
        if e.code not in (401, 403):
            raise
    used = sum(x["credits"] for x in load(v["log"]) if x["at"] > time.time() - 31 * 86400)
    return v["monthly_credits"] - used, "estimate from our own log; the key may not read the real balance"


def require(credits):
    n, how = left()
    if credits + config()["voice"]["keep_in_reserve"] > n:
        sys.exit(f"not enough voice credits: needs {credits}, {n} left ({how})")


def log(credits, what):
    path = config()["voice"]["log"]; rows = load(path) + [{"at": int(time.time()), "credits": credits, "what": what}]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".tmp", "w") as f:
        json.dump(rows, f, indent=1)
    os.replace(path + ".tmp", path)


if __name__ == "__main__":
    print("%d credits left (%s)" % left())
