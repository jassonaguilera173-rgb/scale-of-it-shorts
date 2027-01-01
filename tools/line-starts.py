#!/usr/bin/env python3
"""Print a start time for every narration line, leaving room so that the cloned voice fits later without rendering again.

Usage: line-starts.py EPISODE_DIR VOICE_DIR [gap]     gap: seconds of air after each line (default .15)
A line gets the longer of its draft length and its likely length in the cloned voice (about 15.5 letters a second)."""
import json, sys
ep, voice = sys.argv[1:3]; gap = float(sys.argv[3]) if len(sys.argv) > 3 else .15
a = json.load(open(f'{voice}/align.json')); txt = ''.join(a['characters']); t, pos = .05, 0
for k, (_, l) in enumerate(json.load(open(f'{ep}/lines.json'))):
    i = txt.index(l, pos); pos = i + len(l); d = a['character_end_times_seconds'][pos - 1] - a['character_start_times_seconds'][i]
    w = [(l[:q].count(' '), round(t + a['character_start_times_seconds'][i + q] - a['character_start_times_seconds'][i], 2)) for q in range(len(l)) if q == 0 or l[q - 2:q] in ('. ', ', ')]
    s = max(d * 1.06, len(l) / 15.5) + gap; print(f'{k:2} start {t:6.2f} slot {s:5.2f} draft {d:5.2f}  {[x[1] for x in w]}  {l}'); t += s
print(f'total {t:.2f}')
