"""A Mermaid Moved to the Dead Sea. Big Mistake. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('stuck', 3.5), ('cant', 2.208), ('ad', 2.375), ('tired', 2.083), ('sharks', 0.833), ('noise', 0.833), ('sees', 1.167), ('poster', 2.167), ('why', 1.875), ('dead', 1.083), ('dive', 1.042), ('bloop', 2.083), ('salt', 2.833), ('dense', 4.167), ('splash', 1.917), ('rock', 2.5), ('nofish', 1.625), ('fishno', 2.25), ('tourist', 2.875), ('first', 1.083), ('lies', 1.083), ('sky', 2.708), ('page', 2.25), ('cta', 3.292)]
STARTS = [0.05, 5.81, 8.19, 17.14, 21.35, 28.34, 32.75, 36.64, 40.61, 44.37, 46.65]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
D = dict(SHOTS)
TEMPO = 1.0
BPM = 104
CHORDS = [(53, 60, 65, 69), (48, 55, 60, 64), (50, 57, 62, 65), (46, 53, 58, 62)]
QUIET = [(C['ad'], C['tired'], .3), (C['nofish'], C['tourist'], .35), (C['lies'], C['page'], .6)]
TAG = (C['cta'] + .1, C['cta'] + 3.0, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
bloop = lambda n, x: [(c(n, x), 'pop', 180), (c(n, x + .07), 'pop', 320), (c(n, x + .05), 'splash', .8)]
HITS = [(.0, 'splash', .9), (1.6, 'splash', .9), (.0, 'waves', 5.6)] + bloop('stuck', .85) + bloop('stuck', 2.45) + [(c('cant', .2 + .75 * i), 'splash', .4) for i in range(3)] + [(c('cant', .42 + .75 * i), 'pop', 240 + 30 * i) for i in range(3)] + [(c('ad', .1), 'waves', 2.0), (c('ad', .7), 'pop', 170)]
HITS += [(c('tired', .0), 'hum', 1.7, 70)] + [(c('tired', .2 + .3 * i), 'pop', 620 + 70 * (i % 3)) for i in range(6)] + [(c('sharks', .05), 'boom', .8), (c('noise', .0), 'rattle', .8)] + [(c('noise', .11 * i), 'knock', .9) for i in range(7)] + [(c('sees', .5), 'ding', 1568), (c('sees', .62), 'ding', 2093), (c('poster', .0), 'whoosh', .4), (c('poster', .15), 'bell'), (c('poster', .95), 'pop', 420), (c('why', .1), 'whoosh', .9), (c('why', .5), 'pop', 500)]
HITS += [(c('dead', .0), 'waves', 2.6), (c('dead', .1), 'ding', 1046), (c('dive', .2), 'whoosh', .5), (c('dive', .80), 'splash', 1.0)] + bloop('bloop', .30) + [(c('bloop', 1.1), 'pop', 200)] + [(c('salt', .1), 'knock', .6)] + [(c('salt', .55 + .15 * i), 'pop', 300 * 2 ** (i / 8)) for i in range(9)] + [(c('salt', 1.95), 'ding', 1568), (c('dense', .25), 'splash', .5), (c('dense', .5), 'hum', 1.0, 60), (c('dense', 1.3), 'splash', .5), (c('dense', 1.5), 'pop', 240), (c('dense', 1.8), 'ding', 1318)]
HITS += [(c('splash', .2), 'whoosh', .8), (c('splash', .99), 'splash', 1.5), (c('splash', 1.0), 'boom', .8)] + bloop('splash', 1.42) + [(c('rock', .15), 'knock', .7), (c('rock', .62), 'splash', .8)] + [(c('rock', .9 + .12 * i), 'pop', 400 + 50 * i) for i in range(4)] + bloop('rock', 1.45)
HITS += [(c('nofish', .0), 'wind', 1.8), (c('nofish', .5), 'pop', 360), (c('nofish', .8), 'pop', 420)] + [(c('fishno', .3 + .2 * i), 'pop', (520, 460)[i % 2]) for i in range(6)] + [(c('tourist', .0), 'waves', 3.5), (c('tourist', .2), 'rattle', .3), (c('first', .05), 'pop', 300), (c('lies', .0), 'waves', 4.0), (c('lies', .85), 'ding', 1046), (c('sky', .2), 'ding', 1318), (c('sky', .9), 'ding', 1568), (c('page', .1), 'pop', 560), (c('page', 1.2), 'rattle', .3), (c('cta', .0), 'rattle', .25), (c('cta', .3), 'ding', 1046), (c('cta', .45), 'ding', 1318), (c('cta', .6), 'ding', 1568), (c('cta', 1.7), 'pop', 640), (c('cta', .0), 'waves', 3.2)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; L = 'SALTIER THAN THE OCEAN'
    if n in ('stuck', 'cant'): return ('TIME STUCK', f'{3 + 0}:{int(4 + t):02d}:{int(t * 20) % 60:02d}', '')
    if n == 'salt': return (L, f'{max(1, min(9, int(1 + (u - .55) / .15)))}x', '')
    if n in ('dense', 'nofish', 'fishno'): return (L, '9x', '')
    if n in ('splash', 'rock'): return ('BLOOPS', str({'splash': 1, 'rock': 2}[n] + (u > {'splash': 1.42, 'rock': 1.45}[n])), '')
    return None
