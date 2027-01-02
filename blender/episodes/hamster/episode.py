"""She Powered Her House With Hamsters. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('full', 3.292), ('out', 2.417), ('bill', 2.333), ('biscuit', 1.792), ('night', 1.667), ('wire', 3.042), ('tiny', 2.417), ('working', 1.042), ('math', 1.625), ('need', 2.75), ('once', 3.583), ('gets', 0.917), ('shelves', 1.167), ('switch', 1.292), ('lights', 0.583), ('fridge', 0.708), ('music', 0.958), ('glory', 1.833), ('snack', 2.042), ('alldo', 1.167), ('day', 4.167), ('fifty', 3.708), ('pays', 1.458), ('cta', 3.292)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
D = dict(SHOTS)
TEMPO = 1.0
STARTS = [0.05, 5.81, 8.16, 14.63, 18.11, 26.07, 31.68, 33.51, 40.89, 44.62, 46.05]
BPM = 120
CHORDS = [(48, 55, 60, 64), (53, 60, 65, 69), (45, 52, 57, 60), (43, 50, 55, 59)]
QUIET = [(C['out'], C['bill'], .15), (C['night'], C['wire'], .35), (C['snack'], C['alldo'], .2), (C['pays'], C['cta'], .3)]
TAG = (C['cta'] + .1, C['cta'] + 3.0, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
sq = lambda n, a, b, s=.16: [(c(n, a + s * i), 'pop', (900, 1020)[i % 2]) for i in range(int((b - a) / s))]
HITS = [(.0, 'rattle', 3.1), (.1, 'hum', 3.0, 90), (.5, 'pop', 420), (c('out', .28), 'zap', .25), (c('out', .42), 'knock', 1.0), (c('out', .5), 'boom', .5), (c('out', .9), 'click'), (c('out', 1.3), 'crickets', 1.3)]
HITS += [(c('bill', .05), 'rattle', .2), (c('bill', .92), 'pop', 170), (c('bill', 1.3), 'bell'), (c('biscuit', .05), 'pop', 620), (c('biscuit', .3), 'rattle', .8), (c('biscuit', 1.3), 'bell')] + sq('night', .1, 2.2) + [(c('night', .0), 'crickets', 2.2), (c('wire', .4), 'pop', 360), (c('wire', 1.5), 'click'), (c('wire', 1.52), 'zap', .15)]
HITS += sq('tiny', .0, 2.2) + [(c('tiny', .45), 'hum', 1.8, 120), (c('tiny', .5), 'ding', 2093), (c('working', .05), 'ding', 1568), (c('working', .12), 'ding', 2093), (c('working', .3), 'bell')] + [(c('math', .05 + .28 * i), 'knock', .4) for i in range(4)] + [(c('math', 1.25), 'pop', 200)]
HITS += [(c('need', .25 + .18 * i), 'pop', 300 + 60 * i) for i in range(10)] + [(c('need', .3), 'rattle', 3.0), (c('once', .0), 'rattle', 2.9), (c('once', .0), 'whoosh', 2.2), (c('once', 2.4), 'ding', 1568), (c('gets', .0), 'bell')] + [(c('gets', .15 + .1 * i), 'pop', 500 + 70 * i) for i in range(7)]
HITS += [(c('shelves', .0), 'rattle', 1.3), (c('shelves', .0), 'whoosh', .8), (c('switch', .46), 'clang'), (c('switch', .47), 'zap', .3), (c('lights', .0), 'ding', 1568), (c('lights', .02), 'click'), (c('fridge', .0), 'whoosh', .2), (c('fridge', .05), 'ding', 1760), (c('music', .0), 'boom', .5), (c('music', .05), 'ding', 2093), (c('music', .45), 'boom', .5)]
HITS += [(c('glory', .24 * i), 'boom' if i % 2 == 0 else 'knock', .35) for i in range(8)] + [(c('glory', .1 + .48 * i), 'ding', (1046, 1318, 1568, 2093)[i % 4]) for i in range(4)] + [(c('snack', .35), 'whoosh', .3), (c('snack', .65), 'pop', 220), (c('snack', .75), 'rattle', 1.0), (c('alldo', .0), 'rattle', 1.5), (c('alldo', .1), 'whoosh', .6), (c('alldo', .6), 'boom', .5)]
HITS += sq('day', .0, .3, .1) + [(c('day', .32), 'pop', 200), (c('day', .5), 'purr', 2.8)] + [(c('day', .27 * i), 'click') for i in range(12)] + [(c('fifty', .05), 'rattle', 3.4), (c('fifty', .1), 'boom', .8)] + [(c('fifty', .2 + .16 * i), 'pop', 360 + 50 * (i % 7)) for i in range(12)] + [(c('pays', .1), 'rattle', .7), (c('pays', .95), 'knock', .5), (c('pays', 1.05), 'pop', 300)]
HITS += [(c('cta', .1), 'ding', 1568), (c('cta', .15), 'bell'), (c('cta', 1.9), 'purr', 1.0), (c('cta', 2.2), 'pop', 640)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; L = 'HAMSTERS'; F = '2,464'
    if n in ('full', 'out'): return (L, F, 'POWER: OFF' if n == 'out' and u > .42 else 'POWER: ON')
    if n in ('biscuit', 'night', 'wire'): return (L, '1', '')
    if n in ('tiny', 'working'): return (L, '1', 'HALF A WATT')
    if n == 'need': return (L, f'{int(1 + 2463 * ease((u - .2) / 2.6)):,}', '')
    if n in ('once', 'shelves', 'switch', 'lights', 'fridge', 'music'): return (L, F, '')
    if n == 'glory': m = min(9, 9 * u / (D['glory'] - .3)); return ('POWER ON FOR', f'{int(m)}:{int(m % 1 * 60):02d}', '')
    if n == 'snack': return ('STILL RUNNING', F if u < .5 else '2,463', '')
    if n == 'alldo': return ('STILL RUNNING', f'{int(2463 * (1 - min(1, u / 1.2)) ** 2):,}', '')
    if n == 'fifty': return ('HAMSTERS NEEDED', f'{int(2464 + (49000 - 2464) * ease(u / 2.2)):,}', '')
    return None
