#!/usr/bin/env python3
"""Quality, duplicate and policy gate. Usage: check.py episode_dir [episode_dir ...]

Each folder holds episode.json and video.mp4. Writes check.json next to them.
Exit code 0 only when every episode passes. Only passing episodes may be scheduled.
"""
import json, os, re, subprocess, sys
from datetime import datetime, timedelta, timezone
from difflib import SequenceMatcher
from common import config, load_ledger, fingerprint, frame_match, overlap, probe

REVIEW_TRUE = ["no_popular_copy_exists", "facts_checked_against_sources", "watched_frames", "own_angle"]
REVIEW_FALSE = ["realistic_real_person", "needs_ai_label", "distress_or_shock_bait", "medical_legal_financial_advice", "third_party_footage_or_music"]


def ff(path, *args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, *args, "-f", "null", "-"], capture_output=True, text=True).stderr


def video_checks(path, c):
    bad, info, p = [], {}, probe(path)
    v = next((s for s in p["streams"] if s["codec_type"] == "video"), None)
    if not v or not any(s["codec_type"] == "audio" for s in p["streams"]):
        return ["video or audio track is missing"], info
    dur = info["seconds"] = round(float(p["format"]["duration"]), 2)
    if (v["width"], v["height"]) != (1080, 1920):
        bad.append(f"size is {v['width']}x{v['height']}, not 1080x1920")
    if not c["seconds"][0] <= dur <= c["seconds"][1]:
        bad.append(f"runs {dur}s, outside {c['seconds']}")
    if os.path.getsize(path) > 500 * 1024 * 1024:
        bad.append("file is over 500 MB")
    log = ff(path, "-vf", f"freezedetect=n=0.0005:d={c['max_freeze_s']},blackdetect=d=0.4:pix_th=0.05",
             "-af", f"silencedetect=n=-45dB:d={min(c['max_silence_s'], c['voice_starts_by_s'])},ebur128=peak=true")
    lufs = float(re.findall(r"I:\s+(-?[\d.]+|-inf) LUFS", log)[-1]); peak = float(re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", log)[-1])
    info.update(lufs=lufs, true_peak=peak)
    if not c["loudness_lufs"][0] <= lufs <= c["loudness_lufs"][1]:
        bad.append(f"loudness {lufs} LUFS is outside {c['loudness_lufs']}")
    if peak > c["max_true_peak_db"]:
        bad.append(f"audio clips (true peak {peak} dB)")
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", log)] + [dur]
    for s, e in zip(starts, ends):
        if s < 0.05 and e > c["voice_starts_by_s"]:
            bad.append(f"sound only starts at {e:.1f}s")
        elif e - s > c["max_silence_s"] and e < dur - 0.2:
            bad.append(f"silent from {s:.1f}s to {e:.1f}s")
    for s in re.findall(r"freeze_start: ([\d.]+)", log):
        bad.append(f"picture stops moving at {float(s):.1f}s")
    for s, e in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log):
        if float(e) < dur - 0.2:
            bad.append(f"black screen from {float(s):.1f}s to {float(e):.1f}s")
    return bad, info


def text_checks(ep, c):
    bad, title = [], ep.get("title", "")
    if not 10 <= len(title) <= 100:
        bad.append(f"title is {len(title)} characters (10 to 100 allowed)")
    if len(ep.get("description", "")) < 60:
        bad.append("description is missing or too short")
    urls = {s.get("url") for s in ep.get("sources", []) if s.get("url", "").startswith("https://") and s.get("supports")}
    if len(urls) < c["min_sources"]:
        bad.append(f"needs {c['min_sources']} sources, each with an https url and the claim it supports")
    if not ep.get("lines"):
        bad.append("script lines are missing")
    r = ep.get("review", {})
    bad += [f"review: {k} must be true" for k in REVIEW_TRUE if r.get(k) is not True]
    bad += [f"review: {k} must be false" for k in REVIEW_FALSE if r.get(k) is not False]
    if len(r.get("whats_new", "")) < 30:
        bad.append("review: whats_new must say what this video adds that earlier ones did not")
    return bad


def premise_checks(d):
    """The premise must have been searched on YouTube, with no popular near-copy (see premise.py)."""
    path = os.path.join(d, "premise.json")
    if not os.path.exists(path):
        return ["premise was not searched on YouTube (run premise.py)"]
    return [f"a popular video has the same premise: '{r['title']}' ({r['views']:,} views)" for r in json.load(open(path))["copies"]]


def plain(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.lower().replace("'", "")))


def same_wording(a, b):
    """True for the same phrase with small changes, or one phrase inside the other."""
    a, b = plain(a), plain(b)
    if not a or not b:
        return False
    short, long = sorted((a, b), key=len)
    return (len(short.split()) >= 2 and f" {short} " in f" {long} ") or SequenceMatcher(None, a, b).ratio() >= 0.75


def structure_checks(ep, others, c):
    """Climax first, then a jump back and a closing line, both worded differently from recent videos."""
    bad, script, last = [], plain(" ".join(ep.get("lines", []))), plain(" ".join(ep.get("lines", [])[-3:]))
    since = (datetime.now(timezone.utc) - timedelta(days=c["ending_repeat_days"])).isoformat()
    for k, what in (("cold_open", "opening climax"), ("rewind_line", "line that jumps back to the start"), ("closing_line", "closing line")):
        line = ep.get("structure", {}).get(k, "")
        if not plain(line) or plain(line) not in script:
            bad.append(f"structure: {k} ({what}) is missing or not in the script")
            continue
        for o in others:
            if o.get("due", "9999") >= since and same_wording(line, o.get("structure", {}).get(k, "")):
                bad.append(f"structure: {what} repeats '{o['title']}'")
    if script and not script.startswith(plain(ep.get("structure", {}).get("cold_open", "")) or "\0"):
        bad.append("structure: the video must open on the climax")
    if not ("follow" in last and "subscribe" in last):
        bad.append("structure: the ending has no spoken follow and subscribe")
    return bad


def story_checks(ep, others, c):
    """Every video needs its own character, setting and ending, so the channel never looks templated."""
    bad, story = [], ep.get("story", {})
    for k in ("character", "setting", "ending", "mechanism"):
        if len(story.get(k, "")) < 4:
            bad.append(f"story: {k} is missing")
    since = (datetime.now(timezone.utc) - timedelta(days=c["ending_repeat_days"])).isoformat()
    for o in others:
        old = o.get("story")
        if not old or o.get("due", "9999") < since:
            continue
        for k in ("character", "setting", "ending"):
            if story.get(k) and overlap(story[k], old[k]) >= 0.6:
                bad.append(f"story: {k} repeats '{o['title']}'")
    return bad


def duplicate_checks(ep, prints, others, c):
    bad, script = [], " ".join(ep.get("lines", []))
    for o in others:
        name = o["title"]
        s = overlap(ep.get("title", ""), name)
        if s >= c["title_similarity"]:
            bad.append(f"title is too close to '{name}' ({s:.0%})")
        if o.get("script") and (s := overlap(script, o["script"])) >= c["script_similarity"]:
            bad.append(f"script is too close to '{name}' ({s:.0%})")
        if o.get("frames") and (s := frame_match(prints, o["frames"])) >= c["frame_match_share"]:
            bad.append(f"visuals are too close to '{name}' ({s:.0%} of frames)")
    return bad


def main(dirs):
    cfg = config(); c = cfg["checks"]
    others, ok = list(load_ledger(cfg)["videos"]), True
    week = (datetime.now(timezone.utc) - timedelta(days=7)).isoformat()
    recent = [o for o in others if o.get("due", "") >= week]  # one video is made per run, so the weekly limits look back 7 days
    opening = lambda t: " ".join(t.lower().split()[:3])
    for d in dirs:
        ep, path = json.load(open(os.path.join(d, "episode.json"))), os.path.join(d, "video.mp4")
        bad, info = video_checks(path, c)
        prints = fingerprint(path)
        rest = [o for o in others if o.get("slug") != ep["slug"]]
        bad += text_checks(ep, c) + premise_checks(d) + story_checks(ep, rest, c) + structure_checks(ep, rest, c) + duplicate_checks(ep, prints, rest, c)
        near = [o for o in recent if o.get("slug") != ep["slug"]]
        kind = ep.get("story", {}).get("mechanism", "")
        if kind and sum(overlap(kind, (o.get("story") or {}).get("mechanism", "")) >= 0.6 for o in near) >= c["same_mechanism_per_week"]:
            bad.append(f"{c['same_mechanism_per_week']} videos in the last 7 days already use '{kind}'")
        key = opening(ep.get("title", ""))
        if sum(opening(o["title"]) == key for o in near) >= c["same_title_opening_per_week"]:
            bad.append(f"{c['same_title_opening_per_week']} titles in the last 7 days already start with '{key}'")
        res = {"slug": ep["slug"], "pass": not bad, "problems": bad, **info, "frames": prints}
        json.dump(res, open(os.path.join(d, "check.json"), "w"), indent=1)
        print(("PASS " if not bad else "FAIL ") + ep["slug"], info); [print("   -", b) for b in bad]
        ok &= not bad
        if not bad:  # later episodes in the batch are compared with this one too
            recent.append({"slug": ep["slug"], "title": ep["title"], "story": ep["story"]})
            others.append({"slug": ep["slug"], "title": ep["title"], "script": " ".join(ep["lines"]), "frames": prints, "story": ep["story"], "structure": ep["structure"]})
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
