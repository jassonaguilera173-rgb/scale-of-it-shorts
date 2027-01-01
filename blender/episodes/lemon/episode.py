"""She Opened a Lemonade Stand on Every Planet. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('blow', 4.0), ('worst', 1.8), ('maple', 2.4), ('tour', 1.8), ('mday', 2.3), ('mnight', 1.5), ('boil', 1.1), ('freeze', 1.2), ('venus', 1.75), ('sign', 1.5), ('mars', 1.5), ('storm', 3.05), ('jup', 3.1), ('closed', .8), ('titan', 2.9), ('nocust', 1.25), ('nep', 3.35), ('gone', 1.7), ('home', 3.35), ('breeze', 2.45), ('please', 1.3), ('cta', 4.35)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 5.90, 10.04, 16.14, 19.41, 23.98, 27.88, 32.01, 37.07, 42.91, 44.23]
BPM = 122
CHORDS = [(48, 55, 60, 64), (53, 60, 65, 69), (43, 50, 55, 59), (48, 55, 60, 64)]
QUIET = [(C['worst'], C['maple'], .3), (C['nocust'], C['nep'], .25), (C['gone'] + .6, C['home'], .25), (C['please'], C['cta'], .3)]
TAG = (C['cta'] + .1, C['cta'] + 4.15, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.0, 'wind', 3.9), (.05, 'whoosh', .6), (.3, 'rattle', 1.2), (1.5, 'creak' if 0 else 'rattle', .4), (1.6, 'whoosh', .7), (1.65, 'pop', 360), (2.4, 'knock', .7), (3.0, 'pop', 160), (c('worst', .0), 'wind', 1.7), (c('worst', .5), 'pop', 150)]
HITS += [(c('maple', .0), 'crickets', 2.2), (c('maple', .6), 'rattle', .25), (c('maple', 1.3), 'rattle', .25), (c('tour', .35), 'engine', 1.4, 60), (c('tour', .65), 'whoosh', 1.0), (c('tour', .66), 'boom', .8), (c('mday', .0), 'whoosh', .3), (c('mday', .55), 'whoosh', .7), (c('mday', 1.15), 'ding', 1760)]
HITS += [(c('mnight', .0), 'whoosh', .3), (c('mnight', .1), 'rattle', 1.2), (c('mnight', .3), 'ding', 2093)] + [(c('boil', .08 * i), 'pop', 200 + 40 * (i % 5)) for i in range(13)] + [(c('boil', .1), 'wind', .9), (c('freeze', .1), 'clang'), (c('freeze', .14), 'knock', 1.1), (c('freeze', .2), 'ding', 2637)]
HITS += [(c('venus', .0), 'whoosh', .3), (c('venus', .1), 'rattle', 1.4), (c('sign', .15), 'wind', 1.2), (c('sign', .6), 'pop', 240), (c('sign', 1.0), 'pop', 190), (c('mars', .0), 'whoosh', .3), (c('mars', .3), 'bell'), (c('storm', .1), 'hum', 1.1, 55), (c('storm', .7), 'whoosh', .6), (c('storm', .9), 'wind', 2.0)] + [(c('storm', 1.4 + .14 * i), 'click') for i in range(10)]
HITS += [(c('jup', .0), 'whoosh', .4), (c('jup', .05), 'hum', 2.8, 70), (c('jup', .85), 'pop', 320), (c('jup', 1.5), 'ding', 1568), (c('closed', .0), 'rattle', .15), (c('closed', .14), 'knock', 1.3), (c('closed', .24), 'pop', 200), (c('titan', .0), 'whoosh', .4)] + [(c('titan', .4 + .33 * i), 'pop', (300, 260, 340, 220)[i % 4]) for i in range(7)] + [(c('nocust', .4), 'pop', 460), (c('nocust', .98), 'pop', 320), (c('nocust', .1), 'crickets', 1.0)]
HITS += [(c('nep', .0), 'wind', 3.3), (c('nep', .05), 'whoosh', .5), (c('nep', 1.0), 'ding', 1318), (c('nep', 1.4), 'rattle', 1.7), (c('gone', .0), 'wind', 1.6), (c('gone', .12), 'whoosh', .6), (c('gone', 1.15), 'pop', 140), (c('home', .05), 'bell'), (c('home', .8), 'pop', 400), (c('home', 1.95), 'ding', 1568), (c('home', 2.0), 'bell')]
HITS += [(c('breeze', .05), 'wind', 1.0), (c('breeze', 1.1), 'pop', 360), (c('breeze', 1.12), 'ding', 1760), (c('breeze', 1.6), 'pop', 420), (c('breeze', 1.9), 'pop', 460), (c('please', .15), 'pop', 520), (c('please', .3), 'ding', 2093), (c('cta', .1), 'click'), (c('cta', .12), 'ding', 1568), (c('cta', 2.4), 'ding', 2349), (c('cta', 2.45), 'pop', 380), (c('cta', 3.3), 'whoosh', .2)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; W = dict(mday='MERCURY', mnight='MERCURY', boil='MERCURY', freeze='MERCURY', venus='VENUS', sign='VENUS', mars='MARS', storm='MARS', jup='JUPITER', closed='JUPITER', titan='TITAN', nocust='TITAN', nep='NEPTUNE', gone='NEPTUNE', home='EARTH', breeze='EARTH', please='EARTH')
    if n in ('blow', 'worst'): return ('CUPS SOLD', '0', 'NEPTUNE')
    if n == 'maple': return ('CUPS SOLD', '0', 'MAPLE STREET')
    if n in W: return ('CUPS SOLD', '1' if n == 'please' and u > .3 else '0', W[n])
    return None
