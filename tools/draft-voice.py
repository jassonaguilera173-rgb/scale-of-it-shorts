#!/usr/bin/env python3
"""Free draft narration for review videos (Kokoro, open source, runs on the CPU, no credits).

Usage: draft-voice.py lines.json out_dir [voice] [speed]
Writes out_dir/raw.mp3 and align.json in the same shape as clone-narrate.py, so finish.py takes either.
Needs: pip install kokoro-onnx, and in $KOKORO_DIR (default ~/.cache/kokoro) kokoro-v1.0.int8.onnx and voices-v1.0.bin
from https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
Word times inside a line are estimated from letter counts. Record the cloned voice only after the video is approved."""
import json, os, subprocess, sys, wave
import numpy as np
from kokoro_onnx import Kokoro
lines = [l for _, l in json.load(open(sys.argv[1]))]; out = sys.argv[2]; voice = sys.argv[3] if len(sys.argv) > 3 else 'am_michael'; speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.1
d = os.environ.get('KOKORO_DIR', os.path.expanduser('~/.cache/kokoro')); k = Kokoro(f'{d}/kokoro-v1.0.int8.onnx', f'{d}/voices-v1.0.bin'); os.makedirs(out, exist_ok=True)
aud, ch, st, en, t, sr = [], [], [], [], 0.0, 24000
for n, l in enumerate(lines):
    x, sr = k.create(l, voice=voice, speed=speed, lang='en-us'); on = np.flatnonzero(np.abs(x) > .01); x = x[max(0, on[0] - 480):on[-1] + 1200]
    w = np.array([4. if c in '.?!' and i < len(l) - 1 else 2. if c == ',' else .2 if c in '.?!' else 1. for i, c in enumerate(l)]); e = np.cumsum(w) / w.sum() * len(x) / sr
    if n: ch.append(' '); st.append(t - .25); en.append(t)
    ch += list(l); st += list(t + np.r_[0, e[:-1]]); en += list(t + e); aud += [x, np.zeros(int(.25 * sr))]; t += len(x) / sr + int(.25 * sr) / sr
w = wave.open(f'{out}/raw.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(np.concatenate(aud), -1, 1) * 32000).astype('<i2').tobytes()); w.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{out}/raw.wav', '-b:a', '192k', f'{out}/raw.mp3'], check=True); os.remove(f'{out}/raw.wav')
json.dump(dict(characters=ch, character_start_times_seconds=[float(v) for v in st], character_end_times_seconds=[float(v) for v in en]), open(f'{out}/align.json', 'w')); print(f'{t:.1f}s, no credits used')
