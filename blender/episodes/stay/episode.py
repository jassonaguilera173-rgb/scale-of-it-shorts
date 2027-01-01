SHOTS = [('city', 6.15), ('word', 2.0), ('ship', 4.15), ('years', 2.85), ('tele', 3.0), ('dog1', 2.0), ('fly', 2.65), ('dog2', 1.9), ('moon', 3.05), ('dog3', 2.0), ('grow', 3.55), ('girl', 4.8), ('kind', 3.1), ('up', 1.7), ('walk', 2.2), ('outro', 4.8)]
C, _t = {}, 0
for _n, _d in SHOTS: C[_n] = _t; _t += _d
TEMPO = 1.0
STARTS = [0.05, 6.2, 8.16, 12.31, 15.14, 20.18, 24.7, 29.73, 33.3, 38.11, 41.23, 42.87, 45.08]
BPM = 84
CHORDS = [(53, 57, 60, 64), (55, 59, 62, 67), (57, 60, 64, 69), (48, 55, 60, 64)]
QUIET = [(C['word'], C['ship'] + 2, .5), (C['kind'] - .6, C['up'] + .35, .3)]
TAG = (C['outro'] + 1.0, C['outro'] + 4.7, 'FOLLOW + SUBSCRIBE')
c = lambda n, x: C[n] + x
HITS = [(0, 'boom', .6), (.9, 'whoosh', .7), (C['word'], 'rewind', .5), (c('ship', 2.3), 'bell', .5), (C['years'], 'whoosh', .5), (c('years', .9), 'whoosh', .4), (c('years', 1.8), 'whoosh', .4), (c('years', 1.9), 'bell', .5)]
HITS += [(C['tele'], 'bell', .5), (c('tele', .1), 'crickets', 2.7), (C['fly'], 'whoosh', .7), (c('fly', .55), 'whoosh', .9), (c('fly', .1), 'rattle', 2.0), (C['moon'], 'bell', .6), (c('moon', .2), 'crickets', 2.6), (c('dog3', .6), 'whoosh', .4)]
HITS += [(c('dog1', .1), 'pop', 360), (c('dog2', .1), 'pop', 420), (c('dog2', .5), 'pop', 520), (C['grow'], 'whoosh', .5)] + [(c('grow', .1 + .12 * i), 'pop', 220 + 20 * i) for i in range(6)] + [(c('grow', 1.5 + .25 * i), 'boom', .45) for i in range(5)]
HITS += [(C['girl'], 'bell', .5), (c('girl', 3.0), 'pop', 380), (c('kind', .7), 'bell', .5), (c('up', .35), 'pop', 300), (c('up', .5), 'whoosh', .6), (c('up', .9), 'rattle', .5), (C['walk'], 'bell', .7), (c('outro', .1), 'bell', .5)] + [(c('outro', 1.9 + .4 * i), 'bell', .35) for i in range(6)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; Y = lambda y: ('YEAR', str(round(y)), None); go = lambda a, b, d: Y(a + (b - a) * min(1, max(0, u / d)) ** 1.0)
    if n == 'city': return ('YEAR', '2026', None)
    if n == 'word': return go(2026, 1026, .55)
    if n == 'ship': return Y(1026)
    if n == 'years': return go(1026, 1608, 2.8)
    if n in ('tele', 'dog1'): return Y(1608)
    if n == 'fly': return go(1608, 1903, .5)
    if n == 'dog2': return Y(1903)
    if n == 'moon': return go(1903, 1969, .5)
    if n == 'dog3': return Y(1969)
    if n == 'grow': return go(1969, 2026, 3.3)
    if n in ('girl', 'kind', 'up', 'walk'): return Y(2026)
    return None
