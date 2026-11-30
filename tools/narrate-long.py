#!/usr/bin/env python3
"""Narrate a long video section by section in the cloned ElevenLabs voice.

Usage: ELEVENLABS_API_KEY=... narrate-long.py script.json out_dir [only_id ...]
script.json: [{"id", "text", "cues": [phrase, ...]}, ...]
Writes out_dir/<id>.mp3 and out_dir/<id>.json (duration + start second of each cue phrase).
Existing sections are skipped, so a re-run only pays for missing or deleted ones.
"""
import base64, json, os, subprocess, sys, urllib.request

VOICE_ID = "lb4GzrN28egI2Qhzawch"  # "Scale of It narrator"
SETTINGS = {"stability": 0.45, "similarity_boost": 0.85, "style": 0.25, "use_speaker_boost": True, "speed": 0.97}

secs, out = json.load(open(sys.argv[1])), sys.argv[2]
only = set(sys.argv[3:])
os.makedirs(out, exist_ok=True)
used = 0
for k, s in enumerate(secs):
    mp3, meta = os.path.join(out, s["id"] + ".mp3"), os.path.join(out, s["id"] + ".json")
    if (only and s["id"] not in only) or (not only and os.path.exists(meta)):
        continue
    body = {"text": s["text"], "model_id": "eleven_multilingual_v2", "voice_settings": SETTINGS,
            "previous_text": secs[k - 1]["text"] if k else None,
            "next_text": secs[k + 1]["text"] if k + 1 < len(secs) else None}
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps(body).encode(), headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req))
    open(mp3, "wb").write(base64.b64decode(r["audio_base64"]))
    a = r["alignment"]; text = "".join(a["characters"]); st, en = a["character_start_times_seconds"], a["character_end_times_seconds"]
    cues = {c: st[text.index(c)] for c in s["cues"]}
    json.dump({"speech_end": en[-1], "cues": cues}, open(meta, "w"), indent=1)
    used += len(s["text"])
    print(f'{s["id"]}: {en[-1]:.1f}s')
print(f"{used} characters sent")
