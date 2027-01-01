"""He Tried to Hibernate With a Bear. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('read', 3.2), ('months', 2.5), ('plan', 2.55), ('winter', 1.1), ('ask', 3.85), ('eat', 2.15), ('great', 2.15), ('rules', 3.85), ('hand', 1.35), ('asleep', 1.2), ('heart', 2.3), ('weight', 1.85), ('muscle', 2.6), ('eleven', 2.7), ('day', 2.15), ('tells', 2.5), ('snow', .7), ('math', 1.25), ('spring', 2.8), ('again', 2.3), ('cta', 4.55)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 5.75, 8.35, 13.30, 17.60, 24.00, 30.80, 33.50, 40.00, 42.85, 45.15]
BPM = 106
CHORDS = [(48, 55, 60, 64), (43, 50, 55, 59), (45, 52, 57, 60), (41, 48, 53, 57)]
QUIET = [(C['asleep'], C['weight'], .3), (C['eleven'] + .1, C['eleven'] + 1.1, .2), (C['spring'] + 1.3, C['again'], .3)]
TAG = (C['cta'] + .1, C['cta'] + 4.35, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.02, 'bell'), (.1, 'rattle', .2), (.4, 'hum', 1.0, 62), (2.0, 'hum', 1.0, 58), (1.7, 'rattle', .25)] + [(c('months', .12 + .06 * i), 'click') for i in range(0, 25, 2)] + [(c('months', 1.7), 'ding', 1568)]
HITS += [(c('plan', .25), 'pop', 320), (c('plan', .9), 'pop', 360), (c('plan', 1.35), 'whoosh', .4), (c('plan', 1.95), 'ding', 1760), (c('winter', .0), 'wind', 1.05), (c('winter', .1), 'rattle', .8), (c('ask', .05), 'crickets', .8), (c('ask', 1.0), 'whoosh', .2), (c('ask', 1.2), 'pop', 300), (c('ask', 2.0), 'pop', 200), (c('ask', 2.8), 'pop', 160), (c('ask', 3.15), 'pop', 180)]
HITS += [(c('eat', .0), 'pop', 380)] + [(c('eat', .2 + .23 * i), 'pop', 200 + 60 * (i % 4)) for i in range(8)] + [(c('great', .35 + .22 * i), 'ding', (1568, 1760, 2093)[i]) for i in range(3)] + [(c('great', 1.3), 'pop', 150)]
HITS += [(c('rules', .2), 'pop', 260)] + [(c('rules', x + .1), 'knock', 1.0) for x in (.86, 1.38, 2.16)] + [(c('rules', x - .25), 'pop', 340) for x in (.86, 1.38, 2.16)] + [(c('hand', .1), 'whoosh', .2), (c('hand', .3), 'pop', 420), (c('asleep', .05), 'hum', 1.1, 60)]
HITS += [(c('heart', x), 'boom', .9) for x in (.2, 1.75)] + [(c('heart', x), 'boom', .5) for x in (.4, 1.95)] + [(c('weight', .2), 'whoosh', 1.2), (c('weight', 1.45), 'ding', 1318)] + [(c('muscle', .25 + 1.05 * i), 'whoosh', .3) for i in range(3)] + [(c('muscle', .9), 'clang'), (c('muscle', 1.95), 'clang')]
HITS += [(c('eleven', .05 + .25 * i), 'click') for i in range(4)] + [(c('eleven', 1.05), 'ding', 2093), (c('eleven', 1.15), 'whoosh', .2), (c('eleven', 1.4), 'pop', 240), (c('eleven', 2.1), 'pop', 170)] + [(c('day', .1 + .23 * i), 'knock', .3) for i in range(9)] + [(c('day', .0), 'wind', 2.0)]
HITS += [(c('tells', .3 + .5 * i), 'pop', (300, 380, 260, 340)[i]) for i in range(4)] + [(c('snow', .05), 'pop', 420), (c('math', .05), 'pop', 300), (c('math', .6), 'pop', 130), (c('spring', .05), 'bell'), (c('spring', .3), 'whoosh', .6), (c('spring', 1.2), 'pop', 480), (c('spring', 1.5), 'pop', 200), (c('spring', 1.75), 'ding', 1568)]
HITS += [(c('again', .85), 'knock', 1.0), (c('again', .92), 'knock', .8), (c('again', 1.0), 'knock', .7), (c('again', 1.4), 'pop', 130), (c('cta', .1), 'rattle', .25), (c('cta', .5), 'click'), (c('cta', .52), 'ding', 1568), (c('cta', 2.2), 'pop', 260), (c('cta', 3.0), 'bell'), (c('cta', 3.5), 'rattle', .25)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; D = lambda d: ('DAYS ASLEEP', str(int(round(d))), None); H = lambda h: ('HEARTBEATS A MINUTE', str(int(round(h))), None)
    if n == 'read': return D(150)
    if n == 'months': return D(150)
    if n == 'rules': return H(50)
    if n == 'asleep': return H(50 - 30 * ease(u / 1.2))
    if n == 'heart': return H(20 - 12 * ease(u / .9))
    if n in ('weight', 'muscle'): return H(8)
    if n == 'day': return D(1 + 30 * u / 2.15)
    if n == 'tells': return D(31 + 60 * u / 2.5)
    if n == 'snow': return D(92)
    if n == 'math': return D(118)
    if n == 'spring': return D(150)
    return None
