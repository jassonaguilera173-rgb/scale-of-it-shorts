#!/usr/bin/env python3
"""Voice short standalone lines (bridges, end CTA) in the cloned narrator voice.

Usage: ELEVENLABS_API_KEY=... narrate-lines.py lines.json out_dir
lines.json: {"name": "text", ...}. Writes out_dir/<name>.wav (trimmed, podcast chain, 48 kHz mono).
Skips names whose .mp3 already exists, so re-runs cost no credits.
"""
import json, os, subprocess, sys, urllib.request

VOICE_ID = "lb4GzrN28egI2Qhzawch"  # same voice and settings as tools/clone-narrate.py
SETTINGS = {"stability": 0.4, "similarity_boost": 0.85, "style": 0.3, "use_speaker_boost": True, "speed": 1.1}
here = os.path.dirname(os.path.abspath(__file__))
lines, out_dir = json.load(open(sys.argv[1])), sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
used = 0
for name, text in lines.items():
    mp3 = os.path.join(out_dir, name + ".mp3")
    if not os.path.exists(mp3):
        body = {"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": SETTINGS}
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}?output_format=mp3_44100_128",
                                     data=json.dumps(body).encode(), headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
        open(mp3, "wb").write(urllib.request.urlopen(req).read()); used += len(text)
    trimmed = os.path.join(out_dir, name + "-trim.wav")
    # trim leading/trailing silence, then the same podcast chain as the Shorts
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", mp3, "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                    "-ar", "48000", "-ac", "1", trimmed], check=True)
    subprocess.run(["bash", os.path.join(here, "..", "voice-chain.sh"), trimmed, os.path.join(out_dir, name + ".wav"), "0", "", "podcast"], check=True)
    os.remove(trimmed)
print(f"{used} characters used")
