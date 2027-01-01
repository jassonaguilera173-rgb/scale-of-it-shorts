"""This Ship Sailed With No Crew for 38 Years. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('wheel', 2.9), ('fog', 1.9), ('sunk', 2.65), ('alaska', 3.5), ('furs', 2.55), ('camp', 2.1), ('blizzard', 1.5), ('gone', 2.25), ('hunter', 1.7), ('saw', 3.45), ('grab', 1.55), ('leave', 2.65), ('again', 1.85), ('again2', 1.45), ('aboard', 1.35), ('trapped', 4.2), ('captain', 3.1), ('no', 1.75), ('last', 2.45), ('years', 2.7), ('never', 1.7), ('cta', 3.75)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 4.85, 7.51, 19.35, 24.51, 28.7, 42.42, 47.58, 49.25]
BPM = 104
CHORDS = [(50, 57, 62, 65), (46, 53, 58, 62), (53, 60, 65, 69), (48, 55, 60, 64)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('gone', .7), c('gone', 2.2), .25), (c('never'), c('cta'), .35)]
TAG = (c('cta', .1), c('cta', 3.6), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'wind', 2.9), (.5, 'rattle', .5), (1.5, 'rattle', .5), (2.3, 'rattle', .4), (c('fog'), 'hum', 1.8), (c('fog', .2), 'bell', .5), (c('sunk'), 'wind', 2.5)] + [(c('sunk', .3 + .5 * i), 'pop', 260 - 15 * i) for i in range(5)]
HITS += [(c('alaska'), 'waves', 3.4), (c('alaska', .2), 'engine', 3.0), (c('alaska', .35), 'bell', .5), (c('furs', .2), 'pop', 380), (c('furs', .5), 'pop', 420), (c('furs', 1.35), 'rattle', .5), (c('furs', 1.5), 'clang', .4), (c('camp', .1), 'rattle', 1.6), (c('blizzard'), 'wind', 1.5), (c('blizzard'), 'whoosh', 1.2), (c('blizzard', .6), 'whoosh', .8)]
HITS += [(c('gone', .1), 'knock', .7), (c('gone', .3), 'pop', 420), (c('gone', .45), 'pop', 460), (c('gone', .6), 'pop', 500), (c('gone', 1.2), 'pop', 240)] + [(c('hunter', .1 + .22 * i), 'knock', .2) for i in range(6)] + [(c('hunter', .8), 'pop', 560), (c('saw', .9), 'pop', 620), (c('saw', 1.5), 'ding', 1568), (c('saw', 2.5), 'pop', 300)]
HITS += [(c('grab', .05 + .17 * i), 'knock', .25) for i in range(8)] + [(c('leave'), 'wind', 2.6), (c('leave', .8), 'rattle', .6), (c('leave', 1.7), 'boom', .3), (c('again', .1), 'waves', 1.7), (c('again', .55), 'ding', 1318), (c('again2', .05), 'ding', 1760), (c('again2', .3), 'ding', 2093), (c('again2'), 'hum', 1.3)] + [(c('aboard', .1 + .2 * i), 'knock', .3) for i in range(6)]
HITS += [(c('trapped'), 'wind', 4.1)] + [(c('trapped', .5 + .26 * i), 'click') for i in range(10)] + [(c('trapped', 1.3), 'rattle', .5), (c('trapped', 2.9), 'rattle', .5), (c('captain', .1), 'ding', 1318), (c('captain'), 'engine', 3.0), (c('captain', .9), 'bell', .6), (c('captain', 1.6), 'splash', .4)]
HITS += [(c('no', .15 + .12 * i), 'boom', .25) for i in range(4)] + [(c('no', .55), 'zap', .15), (c('no', .58), 'whoosh', .5), (c('no', .2), 'rattle', 1.0), (c('last'), 'wind', 2.4), (c('last', 1.1), 'ding', 1046)] + [(c('years', .1 + .2 * i), 'click') for i in range(12)] + [(c('years', .3), 'rattle', .5), (c('years', 1.5), 'rattle', .5), (c('never'), 'waves', 1.7), (c('never', .5), 'bell', .35)]
HITS += [(c('cta'), 'waves', 3.6), (c('cta', 1.5), 'pop', 560), (c('cta', 1.65), 'pop', 620), (c('cta', 2.0), 'ding', 1568)]
def counter(t):
    """Years she has been adrift with nobody aboard: 1931 to the last sighting in 1969."""
    L = lambda n: ('YEARS ADRIFT', str(n), None)
    if t < c('sunk'): return L(round(38 * ease((t - .5) / 2.2)))
    if c('gone', .9) <= t < c('again'): return L(0)
    if c('again') <= t < c('trapped'): return L(1)
    if c('captain') <= t < c('last'): return L(8)
    if c('last') <= t < c('years'): return L(round(8 + 30 * ease((t - c('last')) / 1.2)))
    if c('years') <= t < c('never'): return L(38)
    return None
