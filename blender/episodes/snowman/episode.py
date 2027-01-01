"""She Mailed Her Snowman to the South Pole. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('pole', 3.4), ('step', 3.35), ('yard', 2.95), ('melt', 1.45), ('freezer', 2.4), ('mom', 1.75), ('globe', 3.9), ('flat', 4.15), ('sunbath', 4.35), ('mail', 1.2), ('truck', .6), ('ship', .6), ('plane', .8), ('short', 1.85), ('write', 1.35), ('never', 1.35), ('face', 1.1), ('off', 2.5), ('carrot', 1.55), ('hi', 2.6), ('keep', 1.2), ('cta', 3.4)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 6.82, 9.76, 13.63, 19.22, 27.79, 32.54, 36.35, 40.42, 43.02, 44.24]
BPM = 96
CHORDS = [(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('face'), c('off'), .05), (c('hi'), c('hi', .8), .4)]
TAG = (c('cta', .3), c('cta', 3.3), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'wind', 3.4), (.3, 'ding', 1568), (c('step'), 'engine', 1.6), (c('step'), 'wind', 3.3), (c('step', 1.6), 'ding', 1318), (c('yard'), 'rewind', .4)] + [(c('yard', .5 + .33 * i), 'pop', 700 + 60 * (i % 3)) for i in range(7)] + [(c('melt', .1 + .22 * i), 'pop', 820 - 70 * (i % 4)) for i in range(6)] + [(c('freezer', .1), 'whoosh', .6), (c('freezer', .55), 'pop', 260), (c('freezer', 1.85), 'knock', .9), (c('mom', .02), 'whoosh', .5), (c('mom', .35), 'pop', 420)]
HITS += [(c('globe'), 'whoosh', 1.4), (c('globe', 1.5), 'whoosh', .8), (c('globe', 2.58), 'knock', .5), (c('globe', 2.62), 'ding', 1568), (c('globe', 2.9), 'ding', 2093), (c('flat'), 'wind', 4.1), (c('flat', .9), 'whoosh', 1.8), (c('flat', 2.85), 'ding', 784), (c('sunbath', .3), 'whoosh', 1.4), (c('sunbath', .75), 'pop', 520), (c('sunbath', 2.1), 'ding', 1046), (c('mail', .33), 'knock', .9), (c('truck'), 'engine', .6), (c('ship'), 'splash', .6), (c('plane'), 'engine', .8), (c('plane'), 'whoosh', .8)]
HITS += [(c('short', .1), 'knock', .6), (c('short', .9), 'pop', 300), (c('write'), 'whoosh', .4), (c('write', .45), 'whoosh', .4), (c('write', .9), 'whoosh', .4), (c('never'), 'wind', 1.3), (c('never', .8), 'pop', 360), (c('face'), 'wind', 1.1), (c('off', .15), 'knock', .4), (c('off', .55), 'knock', .4), (c('off', .95), 'knock', .4), (c('off'), 'wind', 2.4), (c('carrot', .35), 'ding', 1318), (c('carrot', .5), 'ding', 1760), (c('hi', .95), 'pop', 300), (c('hi', 1.3), 'pop', 620), (c('hi', 1.35), 'ding', 2093), (c('keep'), 'ding', 1046), (c('keep', .2), 'ding', 1318), (c('keep', .4), 'ding', 1568), (c('cta', .78), 'pop', 520), (c('cta', 1.08), 'pop', 620), (c('cta', 1.5), 'ding', 2093)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; T = lambda f: ('TEMPERATURE', f'{f:.0f}°F'.replace('-', '−'), None)
    if n in ('pole', 'step'): return T(-57)
    if n in ('yard', 'melt'): return T(41)
    if n in ('freezer', 'mom'): return T(0)
    if n == 'flat': return T(41 - 98 * ease((u - .9) / 1.9))
    if n == 'sunbath': return ('WARMEST DAY EVER', f'{-57 + 67 * ease((u - .25) / 1.9):.0f}°F'.replace('-', '−'), None)
    if n in ('mail', 'truck'): return T(41)
    if n == 'ship': return T(33)
    if n == 'plane': return T(-20)
    if n in ('short', 'never', 'face', 'off', 'carrot', 'hi'): return T(-57)
    return None
