"""This Family's Fortune Is at the Bottom of the Ocean (Yap stone money). Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('bottom', 3.15), ('counts', 2.6), ('look', 1.9), ('island', 2.4), ('disks', 3.05), ('hole', 1.35), ('biggest', 2.5), ('weigh', 2.5), ('sea', 2.75), ('miles', 1.9), ('pocket', 1.75), ('yours', 3.05), ('stays', 1.65), ('recall', 1.4), ('slips', 3.8), ('splash', .8), ('gone', .8), ('agree', 2.45), ('trade', 1.7), ('silly', .9), ('bank', 1.2), ('vault', 1.7), ('cta', 3.75)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 5.83, 7.74, 19.53, 24.17, 32.02, 37.41, 41.59, 45.39]
BPM = 112
CHORDS = [(53, 60, 65, 69), (58, 62, 65, 70), (50, 57, 62, 65), (48, 55, 60, 64)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('gone'), c('agree'), .3), (c('vault', .6), c('cta'), .35)]
TAG = (c('cta', .1), c('cta', 3.6), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'hum', 3.1)] + [(.2 + .45 * i, 'pop', 300 + 40 * (i % 3)) for i in range(6)] + [(c('counts', .25), 'pop', 560), (c('counts', 1.3), 'ding', 1568), (c('counts', 1.45), 'ding', 2093), (c('look', .1), 'whoosh', .5), (c('look', .7), 'ding', 1318), (c('island'), 'waves', 2.3), (c('island', .1), 'pop', 520), (c('island', .1), 'whoosh', .6)]
HITS += [(c('disks', .6), 'pop', 420), (c('disks', 1.0), 'boom', .3), (c('hole', .3), 'pop', 620), (c('biggest', .1), 'whoosh', .8), (c('biggest', .9), 'whoosh', .4), (c('biggest', 1.15), 'ding', 1568), (c('weigh', .2), 'boom', .4), (c('weigh', .3), 'rattle', .5), (c('weigh', 1.3), 'ding', 1318), (c('sea'), 'waves', 2.7), (c('sea', .8), 'rattle', .4)]
HITS += [(c('miles', .2 + .18 * i), 'click') for i in range(8)] + [(c('miles', .25), 'ding', 1568), (c('pocket', .3), 'rattle', 1.1), (c('pocket', 1.15), 'pop', 240), (c('yours', .35), 'pop', 520), (c('yours', 1.75), 'whoosh', .3), (c('yours', 2.0), 'ding', 1568), (c('yours', 2.15), 'ding', 2093)] + [(c('yours', 2.05 + .11 * i), 'knock', .2) for i in range(8)]
HITS += [(c('stays', .2), 'whoosh', .6), (c('stays', 1.0), 'whoosh', .5)] + [(c('recall', .1 + .16 * i), 'pop', 480 + 80 * i) for i in range(3)] + [(c('slips'), 'wind', 3.7), (c('slips'), 'waves', 3.7), (c('slips', 1.75), 'rattle', .6), (c('slips', 2.1), 'knock', .5), (c('slips', 2.6), 'knock', .7), (c('splash', .05), 'splash', .8), (c('splash', .05), 'boom', .45), (c('gone', .05), 'hum', .7)]
HITS += [(c('agree', .15), 'pop', 560), (c('agree', .9), 'ding', 1318), (c('agree'), 'waves', 2.4), (c('trade', .1), 'pop', 520), (c('trade', .85), 'ding', 1568), (c('silly', .12), 'pop', 380), (c('bank', .1), 'whoosh', .3), (c('bank', .4), 'ding', 1760), (c('vault', .0), 'clang', .5), (c('vault', .3), 'rattle', .4), (c('vault', 1.05), 'pop', 220), (c('cta', .1), 'pop', 560), (c('cta', 1.5), 'ding', 1568), (c('cta', 1.7), 'ding', 2093)]
def counter(t):
    """Weight of the biggest stone. The sunken stone's depth is not known, so no number for it."""
    L = lambda n: ('STONE WEIGHT', '%.1f' % n, 'tons')
    if c('biggest') <= t < c('weigh'): return L(0)
    if c('weigh') <= t < c('sea'): return L(4.4 * ease((t - c('weigh', .15)) / 1.3))
    return None
