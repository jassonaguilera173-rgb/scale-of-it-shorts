#!/usr/bin/env python3
"""Cut a story's shots to its recorded voice.

Usage: retime.py NAME VOICE_DIR ANCHORS.json TAIL
ANCHORS: [[shot, "words that start it", early], ...] in order; the words may be empty for "right after the last one, lasting `early` seconds".
Sets SHOTS in blender/NAME.py and episodes/NAME/episode.py, and STARTS in episode.py. TAIL: seconds the last shot lasts."""
import json, re, sys
name, voice, anchors, tail = sys.argv[1:5]; ep = f'blender/episodes/{name}'
a = json.load(open(f'{voice}/align.json')); txt = ''.join(a['characters']); S, E = a['character_start_times_seconds'], a['character_end_times_seconds']; t, pos, starts, span = .05, 0, [], []
for _, l in json.load(open(f'{ep}/lines.json')):
    i = txt.index(l, pos); pos = i + len(l); d = E[pos - 1] - S[i]; starts.append(round(t, 2)); span.append((i, pos, t - S[i])); t += max(d * 1.06, len(l) / 15.5) + .15
def when(w, p): i = txt.index(w, p); return i, next(S[i] + o for x, y, o in span if x <= i < y)
T, p, prev = [], 0, None
for n, w, e in json.load(open(anchors)):
    if w: p, s = when(w, p); s = max(0, s - e) if T else 0.0
    else: s = T[-1][1] + e
    T.append((n, s))
D = [(n, round((T[i + 1][1] if i + 1 < len(T) else s + float(tail)) * 24) - round(s * 24)) for i, (n, s) in enumerate(T)]
assert all(d >= 14 for _, d in D), [x for x in D if x[1] < 14]
D = [(n, round(d / 24, 3)) for n, d in D]; old = dict(re.findall(r"'(\w+)': ([\d.]+)", re.search(r"^SHOTS = \{.*?\}$", open(f'blender/{name}.py').read(), re.M).group(0)))
for f, new in ((f'blender/{name}.py', 'SHOTS = {' + ', '.join(f"'{n}': {d:g}" for n, d in D) + '}'), (f'{ep}/episode.py', 'SHOTS = [' + ', '.join(f"('{n}', {d:g})" for n, d in D) + ']')):
    s = open(f).read(); s, k = re.subn(r"^SHOTS = [\[{].*?[\]}]$", lambda m: new, s, count=1, flags=re.M); assert k == 1, f
    if f.endswith('episode.py'): s, k = re.subn(r"^STARTS = .*$", 'STARTS = ' + str(starts), s, count=1, flags=re.M); assert k == 1
    open(f, 'w').write(s)
print('voice ends', round(t, 2), 'video', round(sum(d for _, d in D), 2)); print(' '.join(f"{n}:{old.get(n)}>{d:g}" for n, d in D))
