"""28,800 Bath Toys Fell Off a Ship. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 3.95), ('search', 2.45), ('ship', 3.8), ('fall', 2.55), ('spill', 3.65), ('four', 3.1), ('empty', 1.9), ('beach', 2.3), ('ask', 3.9), ('map', 4.4), ('white', 3.5), ('ice', 3.4), ('top', 2.75), ('lost', 3.25), ('cta', 4.0)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 6.47, 12.81, 19.57, 23.79, 32.08, 35.62, 41.7, 44.97]
BPM = 96
CHORDS = [(48, 55, 60, 64), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)]
QUIET = [(C['ship'], C['spill'], .0), (C['empty'], C['beach'], .5), (C['lost'], C['cta'], .7)]
TAG = (C['cta'] + .3, C['cta'] + 3.9, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(0, 'waves', 3.9), (.05, 'pop', 420), (1.5, 'splash', 1.4), (1.5, 'boom', .9), (c('search'), 'waves', 2.4), (c('search', .3), 'pop', 360)]
HITS += [(c('ship'), 'wind', 3.8), (c('ship'), 'waves', 3.8), (c('ship', .6), 'boom', 1.8), (c('ship', 2.4), 'boom', 1.8), (c('ship'), 'engine', 3.6, 36), (c('fall'), 'wind', 2.5), (c('fall', .2), 'boom', 1.0), (c('fall', .28), 'clang', .9), (c('fall', .75), 'clang', .8), (c('fall', .9), 'whoosh', 1.0), (c('fall', 1.9), 'splash', 1.6), (c('fall', 1.9), 'boom')]
HITS += [(c('spill'), 'waves', 3.6), (c('spill', .02), 'clang', .5), (c('spill', .2), 'rattle', 3.0)] + [(c('spill', .3 + .17 * i), 'pop', 260 + 37 * (i * 5 % 9)) for i in range(18)] + [(c('four', a), k, v) for i, a in enumerate((.06, .80, 1.50, 2.24)) for k, v in (('splash', .5), ('pop', 300 + 70 * i))]
HITS += [(c('empty'), 'whoosh', .9), (c('empty', .9), 'whoosh', .9), (c('empty'), 'waves', 1.9), (c('beach'), 'waves', 2.3), (c('beach', .1), 'splash', 1.8)] + [(c('beach', .9 + .1 * i), 'pop', 330 + 30 * i) for i in range(6)] + [(c('ask', 1.35 + .55 * i), 'pop', 380 + 60 * i) for i in range(3)] + [(c('ask'), 'waves', 3.9)]
HITS += [(c('map', .25 + .17 * i), 'pop', 320 + 26 * i) for i in range(12)] + [(c('map', .9), 'whoosh', 1.2), (c('map', 3.9), 'ding', 1318), (c('white'), 'waves', 3.4), (c('white', .3), 'whoosh', .9), (c('white', 1.1), 'whoosh', .9), (c('white', 2.05), 'ding', 1046), (c('ice'), 'wind', 3.3), (c('ice'), 'waves', 3.3), (c('ice', 1.05), 'splash', .6), (c('ice', 1.1), 'pop', 240), (c('top'), 'whoosh', .8), (c('top', .5), 'pop', 400), (c('top', 1.0), 'pop', 470), (c('top', 2.25), 'ding', 1318)]
HITS += [(c('lost'), 'waves', 3.2), (c('lost', .1), 'ding', 784), (c('cta', .05), 'splash', .6), (c('cta', .1), 'pop', 400), (c('cta', 1.35), 'pop', 260), (c('cta', 1.6), 'pop', 310), (c('cta', 2.4), 'ding', 1318)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; Y = lambda d, s=None: ('DAYS AT SEA', f'{round(d):,}', s)
    if n in ('hook', 'search'): return Y(300 + t * .8)
    if n == 'ship': return ('NORTH PACIFIC', 'JAN 1992', None)
    if n in ('fall', 'spill', 'four'): return Y(0) if t > C['fall'] + 1.9 else ('NORTH PACIFIC', 'JAN 1992', None)
    if n == 'empty': return Y(310 * min(1, u / 1.85))
    if n == 'beach': return Y(311)
    if n == 'ask': return Y(311 + 40 * u)
    if n == 'map': return Y(467 + 150 * u)
    if n == 'white': return Y(1127 + 260 * u)
    if n == 'ice': return Y(2037 + 400 * u)
    if n == 'top': return Y(3397 + 400 * u, 'THE THEORY')
    if n == 'lost': return Y(4497 + 300 * u)
    return None
