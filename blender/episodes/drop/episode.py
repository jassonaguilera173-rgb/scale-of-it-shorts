"""This Drop of Water Is Older Than the Sun (job interview). Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 3.0), ('sunq', 2.85), ('self', 1.95), ('well', 1.55), ('older', 1.95), ('file', 1.55), ('three', 1.6), ('ocean', 3.0), ('salty', 3.05), ('nine', 2.9), ('cloud', 1.95), ('gap', 2.6), ('froz', 2.6), ('anim', 2.0), ('dino', 2.1), ('talk', 3.05), ('close', 2.05), ('over', 1.85), ('glass', 3.55), ('start', 1.25), ('gulp', .7), ('cta', 2.85)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 5.95, 7.91, 11.43, 20.65, 25.46, 30.68, 37.81, 45.29, 46.55, 47.21]
BPM = 116
CHORDS = [(53, 60, 65, 69), (50, 57, 62, 65), (58, 62, 65, 70), (48, 55, 60, 64)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('talk', .1), c('close'), .35), (c('over'), c('glass', .6), .5)]
TAG = (c('cta', .1), c('cta', 2.7), 'FOLLOW + SUBSCRIBE')
HITS = [(.1, 'pop', 620), (1.65, 'pop', 480), (c('sunq', .1), 'whoosh', .5)] + [(c('sunq', .2 + .09 * i), 'click') for i in range(14)] + [(c('sunq', 1.7), 'ding', 1568), (c('self', .1), 'pop', 520), (c('well', .1), 'pop', 700), (c('older'), 'hum', 1.8), (c('older', .6), 'boom', .5), (c('older', .65), 'ding', 1318)]
HITS += [(c('file', .05), 'knock', .3), (c('three', .05), 'whoosh', .3), (c('three', .3), 'zap', .15), (c('ocean'), 'waves', 2.9), (c('ocean', .3), 'hum', 2.5)] + [(c('ocean', .4 + .5 * i), 'pop', 420 + 60 * (i % 3)) for i in range(5)] + [(c('salty'), 'waves', 2.9)] + [(c('salty', .2 + .28 * i), 'rattle', .15) for i in range(9)]
HITS += [(c('nine', .1), 'whoosh', .3), (c('nine', .5), 'pop', 360), (c('nine', 1.5), 'pop', 260), (c('cloud', .05), 'wind', 1.8), (c('cloud', .5), 'whoosh', .9), (c('gap', .05), 'whoosh', .3), (c('gap', .4), 'zap', .15), (c('gap', 1.3), 'crickets', 1.1), (c('froz'), 'wind', 2.5), (c('froz', .15), 'ding', 2093), (c('froz', 1.0), 'rattle', .4)]
HITS += [(c('anim', .25), 'pop', 560), (c('dino', .1), 'boom', .5), (c('dino', .5), 'boom', .4), (c('dino', 1.05), 'splash', .4), (c('dino', 1.5), 'splash', .3), (c('talk', .6), 'crickets', 1.5), (c('talk', 2.28), 'knock', .4), (c('close', .7), 'boom', .5), (c('close', .7), 'knock', .7), (c('over', .5), 'pop', 240)]
HITS += [(c('glass', .05), 'whoosh', .4), (c('glass', .4), 'ding', 1568), (c('glass', 1.3), 'pop', 560), (c('start', .12), 'pop', 760), (c('start', .2), 'ding', 1568), (c('start', .32), 'ding', 2093), (c('gulp', .05), 'pop', 220), (c('gulp', .25), 'pop', 190), (c('gulp', .45), 'pop', 170), (c('cta', .1), 'pop', 560), (c('cta', 1.2), 'ding', 1568), (c('cta', 1.4), 'ding', 2093)]
def counter(t):
    """Years of experience; then how long the drop stayed in each place."""
    def L(a, n, u): return (a, f'{n:,.0f}', u)
    if t < c('self'): return L('EXPERIENCE', 4.6e9 * ease((t + .1) / 1.0), 'years')
    if c('ocean') <= t < c('nine'): return L('TIME IN THE OCEAN', 3000 * ease((t - c('ocean')) / 3.0), 'years')
    if c('cloud') <= t < c('gap'): return L('TIME IN THE CLOUD', 9 * min(1, (t - c('cloud')) / .5), 'days')
    if c('froz') <= t < c('anim'): return L('TIME IN THE ICE', 100000 * ease((t - c('froz')) / 1.5), 'years')
    return None
