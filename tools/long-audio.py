#!/usr/bin/env python3
"""Join a long video's narrated sections into one track, add a quiet ambient pad, write timeline.json.

Usage: long-audio.py longform/lv01 remotion/public/lv01-mix.wav
Reads <dir>/script.json and <dir>/voice/<id>.mp3/.json (from narrate-long.py).
Writes <dir>/timeline.json (section starts and global cue seconds) and the final mix.
Copy timeline.json into remotion/src/long/ for the composition.
"""
import json, os, subprocess, sys

d, out = sys.argv[1], sys.argv[2]
secs = json.load(open(os.path.join(d, "script.json")))
t, tl, inputs, filt = 0.8, [], [], []
for k, x in enumerate(secs):
    m = json.load(open(os.path.join(d, "voice", x["id"] + ".json")))
    tl.append({"id": x["id"], "start": round(t, 3), "speech": round(m["speech_end"], 3), "cues": [round(t + m["cues"][c], 3) for c in x["cues"]]})
    inputs += ["-i", os.path.join(d, "voice", x["id"] + ".mp3")]
    filt.append(f"[{k}:a]adelay={int(t * 1000)}:all=1[a{k}]")
    t += m["speech_end"] + (1.6 if x["id"] == "cta" else 1.3)
endcard = t - 1.3 + 0.6
total = round(endcard + 18, 2)
for x, nx in zip(tl, tl[1:] + [None]):
    x["end"] = nx["start"] if nx else round(endcard, 3)
json.dump({"total": total, "endcard": round(endcard, 3), "sections": tl}, open(os.path.join(d, "timeline.json"), "w"), indent=1)
ff = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
raw, voice, pad = (os.path.join(d, n) for n in ("voice-raw.wav", "voice.wav", "pad.wav"))
filt.append("".join(f"[a{k}]" for k in range(len(secs))) + f"amix=inputs={len(secs)}:normalize=0,apad=whole_dur={total},atrim=0:{total}[o]")
subprocess.run(ff + inputs + ["-filter_complex", ";".join(filt), "-map", "[o]", "-ar", "48000", "-ac", "1", raw], check=True)
subprocess.run(ff + ["-i", raw, "-af", "highpass=f=70,lowshelf=f=140:g=2,equalizer=f=4000:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=100:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7", "-ar", "48000", voice], check=True)
tones = [(110, 0.5, 0.11, 0.4), (164.81, 0.35, 0.13, 0.6), (220, 0.22, 0.17, 0.7), (329.63, 0.1, 0.19, 0.8)]
srcs = sum((["-f", "lavfi", "-i", f"sine=f={f}:d={total}"] for f, *_ in tones), [])
mix = ";".join(f"[{i}]volume={v},tremolo=f={tf}:d={td}[p{i}]" for i, (_, v, tf, td) in enumerate(tones))
mix += ";" + "".join(f"[p{i}]" for i in range(4)) + f"amix=inputs=4:normalize=0,lowpass=f=900,aecho=0.8:0.7:600|900:0.3|0.2,volume=0.06,volume=16dB,afade=t=in:d=4,afade=t=out:st={total - 5}:d=5[o]"
subprocess.run(ff + srcs + ["-filter_complex", mix, "-map", "[o]", "-ar", "48000", "-ac", "1", pad], check=True)
subprocess.run(ff + ["-i", voice, "-i", pad, "-filter_complex", "[0][1]amix=inputs=2:normalize=0,alimiter=limit=0.85[o]", "-map", "[o]", "-ar", "48000", "-ac", "2", out], check=True)
print(f"total {total}s, end screen from {endcard:.1f}s")
