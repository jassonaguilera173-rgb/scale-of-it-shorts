SHOTS = [('whirl', 4.25), ('angler', 3.0), ('calm', 3.65), ('rig', 3.4), ('off', 1.9), ('mine', 4.0), ('hole', 3.9), ('grow', 2.0), ('run', 4.0), ('eats', 2.75), ('land', 1.8),
         ('canal', 2.65), ('falls', 2.8), ('pop', 2.85), ('alive', 3.15), ('outro', 5.0)]
CUTS, _t = {}, 0
for _n, _d in SHOTS: CUTS[_n] = _t; _t += _d
C = CUTS
TEMPO = 1.0
STARTS = [0.05, 4.34, 7.34, 11.02, 16.33, 20.28, 26.23, 30.18, 34.76, 40.2, 43.03, 46.2, 48.11]
BPM = 118
CHORDS = [(57, 60, 64, 69), (53, 57, 60, 65), (48, 55, 60, 64), (55, 59, 62, 67)]
QUIET = [(C['calm'], C['rig'] + 1.4, .45), (C['hole'], C['grow'], .55)]
TAG = (C['outro'] + 1.9, C['outro'] + 4.9, 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom'), (0, 'whoosh', .9), (1.4, 'whoosh', .5), (2.9, 'whoosh', .5), (C['angler'], 'whoosh', .5), (C['calm'], 'bell', .4), (C['rig'] + 1.9, 'clang', .7), (C['rig'] + 2.5, 'clang', .8), (C['rig'] + 2.9, 'boom')]
HITS += [(C['off'] + .12 + .22 * i, 'whoosh', .4) for i in range(3)] + [(C['off'] + .87 + .22 * i, 'pop', 220 + 50 * i) for i in range(3)]
HITS += [(C['mine'] + .2, 'whoosh', .6), (C['mine'] + .7, 'rattle', 1.8), (C['mine'] + 2.62, 'boom'), (C['mine'] + 2.75, 'whoosh', .7), (C['hole'] + 2.6, 'whoosh', .5), (C['grow'], 'whoosh', .8), (C['grow'] + .9, 'boom'), (C['run'], 'whoosh', .8), (C['run'] + 1.9, 'boom', .6),
         (C['eats'], 'whoosh', .7), (C['eats'] + 1.3, 'boom'), (C['land'], 'whoosh', .5), (C['land'] + .5, 'boom'), (C['canal'], 'whoosh', .8), (C['falls'], 'whoosh'), (C['falls'] + 1.45, 'boom')]
HITS += [(C['pop'] + .26 + .21 * i, 'pop', 220 + 28 * i) for i in range(9)] + [(C['alive'] + .45 * i, 'bell', .45) for i in range(6)] + [(C['outro'] + 3.35, 'pop', 340), (C['outro'] + 3.4, 'whoosh', .6), (C['outro'] + 2.1, 'bell', .6)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]
    if n == 'whirl': return ('BARGES', '11', None)
    if n == 'calm': return ('LOUISIANA', '1980', None)
    if n == 'mine' and u > 1.6: return ('MINERS BELOW', '55', None)
    if n == 'hole': return ('THE HOLE', '14 INCHES', None)
    if n == 'grow': return ('THE HOLE', 'GROWING', None)
    if n == 'run': return ('MINERS OUT', str(round(55 * min(1, u / 3.3))), None)
    if n == 'eats': return ('SWALLOWED', 'THE RIG' if t < 32.05 else 'A TUGBOAT', None)
    if n == 'land': return ('SWALLOWED', '65 ACRES', None)
    if n == 'falls' and u > .4: return ('WATERFALL', f'{round(150 * min(1, (u - .4) / 1.0))} FT', '15 STORIES')
    if n == 'pop': return ('BARGES BACK', str(max(0, min(9, 1 + int((u - .26) / .21))) if u > .26 else '0'), None)
    if n == 'alive': return ('LIVES LOST', '0', None)
    return None
