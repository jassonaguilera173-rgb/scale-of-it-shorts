#!/usr/bin/env python3
"""Narrate a Short in the cloned ElevenLabs voice and place each line on the visual timeline.

Usage: ELEVENLABS_API_KEY=... clone-narrate.py lines.json out_dir total_seconds
lines.json: [[start_seconds, "line text"], ...]  (same as LINES in the Remotion source)
Writes out_dir/raw.mp3, align.json and placed.wav. Then run:
  tools/voice-chain.sh out_dir/placed.wav out.wav 0 <total_seconds> podcast
"""
import base64, json, os, subprocess, sys, urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import voice_budget

VOICE_ID = "lb4GzrN28egI2Qhzawch"  # "Scale of It narrator" (Instant Voice Clone)
SETTINGS = {"stability": 0.4, "similarity_boost": 0.85, "style": 0.3, "use_speaker_boost": True, "speed": 1.1}  # the clone reads slower than the live takes

sched_lines, out_dir, total = json.load(open(sys.argv[1])), sys.argv[2], float(sys.argv[3])
os.makedirs(out_dir, exist_ok=True)
sched = [s for s, _ in sched_lines]; lines = [l for _, l in sched_lines]
body = {"text": " ".join(lines), "model_id": "eleven_multilingual_v2", "voice_settings": SETTINGS}
req = urllib.request.Request(
    f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps?output_format=mp3_44100_128",
    data=json.dumps(body).encode(), headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
raw, align_path = os.path.join(out_dir, "raw.mp3"), os.path.join(out_dir, "align.json")
if os.path.exists(raw) and os.path.exists(align_path):  # reuse earlier generation, no credits
    a = json.load(open(align_path)); body["text"] = ""
else:
    voice_budget.require(len(body["text"]))
    resp = urllib.request.urlopen(req); r = json.load(resp)
    voice_budget.log(int(resp.headers.get("character-cost") or len(body["text"])), os.path.abspath(out_dir))
    open(raw, "wb").write(base64.b64decode(r["audio_base64"]))
    a = r["alignment"]; json.dump(a, open(align_path, "w"))
text = "".join(a["characters"]); st, en = a["character_start_times_seconds"], a["character_end_times_seconds"]
pos, segs = 0, []
for l in lines:
    i = text.index(l, pos); j = i + len(l) - 1; pos = j + 1; segs.append((st[i], en[j]))
def plan(f):
    """Place lines at their scheduled times with the voice sped up by f; return (end time, segments)."""
    t_end, out = 0.0, []
    for k, ((s, e), t) in enumerate(zip(segs, sched)):
        lo = segs[k - 1][1] if k else 0; hi = segs[k + 1][0] if k + 1 < len(segs) else e + 0.3
        s0 = max(s - 0.05, (lo + s) / 2 if k else 0) / f; e0 = min(e + 0.12, (e + hi) / 2) / f
        place = max(t + 0.1 if k else 0.15, t_end + 0.12); t_end = place + (e0 - s0)
        out.append((s0, e0, place))
    return t_end, out

f = 1.0
while plan(f)[0] > total - 0.3 and f < 1.3:  # speed up just enough for the last line to fit
    f = round(f + 0.02, 2)
t_end, out = plan(f)
src = f"[0:a]rubberband=tempo={f}," if f > 1 else "[0:a]"
filt = [src + "asplit=" + str(len(out)) + "".join(f"[r{k}]" for k in range(len(out)))]
for k, (s0, e0, place) in enumerate(out):
    filt.append(f"[r{k}]atrim={s0:.3f}:{e0:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,"
                f"afade=t=out:st={e0 - s0 - 0.03:.3f}:d=0.03,adelay={int(place * 1000)}[s{k}]")
n = len(segs)
filt.append("".join(f"[s{k}]" for k in range(n)) + f"amix=inputs={n}:normalize=0,apad=whole_dur={total},atrim=0:{total}[o]")
subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", raw, "-filter_complex", ";".join(filt),
                "-map", "[o]", "-ar", "48000", "-ac", "1", os.path.join(out_dir, "placed.wav")], check=True)
print(f"{len(body['text'])} characters used; tempo {f}; last line ends at {t_end:.2f}s of {total}s")
print("line starts:", " ".join(f"{p:.2f}" for _, _, p in out))
