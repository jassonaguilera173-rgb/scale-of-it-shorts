"""A Ghost Pirate Lost His Treasure. The Island Moved. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('holes', 2.65), ('seventy', 2.45), ('careful', 1.75), ('bury', 3.8), ('stars', 2.35), ('dies', 1.3), ('annoying', .8), ('back', 1.65), ('dig', 1.2), ('nothing', 1.6), ('kid', 2.5), ('sir', 1.9), ('plate', 3.05), ('slide', 3.0), ('nails', 3.05), ('adds', 2.1), ('look', 2.3), ('walk', 2.8), ('clunk', .95), ('split', 1.85), ('cta', 3.35)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 5.12, 6.9, 15.16, 19.61, 22.12, 23.97, 35.16, 37.48, 41.18, 43.07]
BPM = 116
CHORDS = [(50, 57, 62, 65), (48, 55, 60, 64), (58, 62, 65, 70), (57, 61, 64, 69)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('dies', .4), c('back'), .35), (c('sir', .5), c('sir', 1.3), .3)]
TAG = (c('cta', .1), c('cta', 3.25), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'waves', 2.6)] + [(.32 + .85 * i, 'knock', .7) for i in range(3)] + [(.45 + .85 * i, 'rattle', .3) for i in range(3)] + [(c('seventy', .32), 'knock', .6), (c('seventy', .75), 'whoosh', .4), (c('seventy', 1.15), 'ding', 1568), (c('seventy', 1.35), 'rattle', .3), (c('seventy', 1.6), 'ding', 2093), (c('careful'), 'rewind', .35), (c('careful', .5), 'click'), (c('careful', .9), 'click'), (c('careful', 1.3), 'click')]
HITS += [(c('bury'), 'waves', 3.6), (c('bury', .3), 'knock', .7), (c('bury', .85), 'boom', .3)] + [(c('bury', 1.3 + .7 * i), 'rattle', .3) for i in range(4)] + [(c('stars', .3 + .25 * i), 'ding', (1046, 1318, 1568)[i]) for i in range(3)] + [(c('stars', 1.35), 'pop', 320), (c('stars', 1.4), 'ding', 2093), (c('dies', .33), 'boom', .4), (c('dies', .36), 'rattle', .4), (c('dies', .77), 'pop', 300), (c('annoying', .02), 'whoosh', .35), (c('annoying', .35), 'pop', 240)]
HITS += [(c('back'), 'crickets', 1.5), (c('back', .1), 'whoosh', .4), (c('back', .6), 'ding', 1318), (c('dig', .2), 'knock', .8), (c('dig', .3), 'rattle', .25), (c('dig', .8), 'knock', .8), (c('dig', .9), 'rattle', .25), (c('nothing', .1), 'wind', 1.4), (c('nothing', .6), 'pop', 240), (c('nothing', 1.2), 'pop', 220)]
HITS += [(c('kid', .1 + .5 * i), 'ding', 2093) for i in range(4)] + [(c('kid', .4), 'pop', 520), (c('kid'), 'waves', 2.4), (c('sir', .1), 'pop', 620), (c('sir', .6), 'pop', 260), (c('plate'), 'hum', 3.0), (c('plate', .2), 'whoosh', 1.1), (c('plate', 1.4), 'ding', 1318), (c('plate', 1.7), 'rattle', 1.2), (c('slide', .2), 'rattle', 2.2)] + [(c('slide', .6 + .28 * i), 'click') for i in range(7)] + [(c('slide', 2.4), 'ding', 1568)]
HITS += [(c('nails', .6 + .3 * i), 'pop', 420 + 50 * i) for i in range(7)] + [(c('adds', .15), 'whoosh', 1.5)] + [(c('adds', .2 + .1 * i), 'click') for i in range(15)] + [(c('adds', 1.75), 'ding', 1568), (c('look', .3), 'pop', 420), (c('look', 1.1), 'pop', 360), (c('look', 1.75), 'pop', 560)] + [(c('walk', .1 + .24 * i), 'knock', .25) for i in range(9)] + [(c('walk', .3), 'ding', 1760), (c('walk', .9), 'ding', 1760), (c('walk', 1.4), 'ding', 1760)] + [(c('walk', 1.75 + .13 * i), 'ding', 2093) for i in range(7)]
HITS += [(c('clunk', .15), 'clang', .6), (c('clunk', .16), 'knock', 1.0)] + [(c('clunk', .38 + .06 * i), 'ding', 1568 + 130 * (i % 4)) for i in range(8)] + [(c('split', .2), 'ding', 1318), (c('split', .35), 'ding', 1568)] + [(c('split', .6 + .14 * i), 'ding', 1568 + 130 * (i % 4)) for i in range(7)] + [(c('cta'), 'waves', 3.2), (c('cta', .9), 'whoosh', .3), (c('cta', 1.25), 'ding', 1568), (c('cta', 1.5), 'pop', 620)]
def counter(t):
    """How far the island has carried the gold."""
    L = lambda n: ('ISLAND MOVED', str(n), 'ft')
    if t < c('careful'): return L(70)
    if c('bury') <= t < c('dies'): return L(0)
    if c('plate') <= t < c('adds'): return L(0)
    if c('adds') <= t < c('split'): return L(round(70 * ease((t - c('adds', .15)) / 1.6)))
    return None
